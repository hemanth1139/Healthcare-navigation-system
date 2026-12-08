"""
E3: Clinical Guideline RAG (I_guide) Ablation, Abstention & Integrated End-to-End Faithfulness.

Evaluates the production 3-index architecture's isolated clinical guideline corpus (`I_guide`):
- `backend/clinical_guidelines.json` (20 clinical guidelines, 80 parent sections, 360 child chunks)
- `backend/app/rag/vector_store/guidelines_store.json` (384-d `all-MiniLM-L6-v2` embeddings)
- Production `backend/app/rag/pipeline.py` components:
  - `_rerank_with_cross_encoder` (`cross-encoder/ms-marco-MiniLM-L-6-v2`, top-12 candidates)
  - `expand_to_parent_blocks` (parent-child deduplication + Lost-in-the-Middle edge ordering)
  - `_compute_retrieval_confidence` (`clinical_mode=True`, `tau_abstain=0.30`)
  - `RAGPipeline.query_clinical_guidelines(...)`
- Integrated end-to-end clinical pipeline across 60 test vignettes with automatic citation
  verification and strict cross-family LLM judge (`openai/gpt-oss-20b`, `temp=0.0`).
"""

from __future__ import annotations

import asyncio
import csv
import json
import math
import os
import random
import re
import shutil
import statistics
import time
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from eval.common import (
    BACKEND_DIR,
    RESULTS_DIR,
    bootstrap_ci,
    ensure_dirs,
    load_config,
    prop_metric,
    set_seed,
    setup_eval_env,
    write_metrics_json,
)
from eval.repair_e3_faithfulness import (
    ALLOWED_DETAIL_TYPES,
    STRICT_JUDGE_SYSTEM_PROMPT,
    _extract_json_object,
    _validate_judge_claims,
)

CLINICAL_GUIDELINES_PATH = BACKEND_DIR / "clinical_guidelines.json"
PROD_GUIDELINES_STORE_PATH = BACKEND_DIR / "app" / "rag" / "vector_store" / "guidelines_store.json"
EVAL_GUIDELINES_STORE_PATH = RESULTS_DIR / "eval_guidelines_store.json"
EVAL_E3_QUERIES_PATH = RESULTS_DIR / "e3_guideline_queries_cache.json"
SCHEME_BASELINE_DIR = RESULTS_DIR / "e3_scheme_baseline"

# 20 rare-disease / out-of-scope medical topics verified absent from clinical_guidelines.json
OOS_MEDICAL_QUERIES = [
    ("OOS_M01", "What genetic counseling is recommended for Huntington disease?"),
    ("OOS_M02", "What are the airway clearance protocols for cystic fibrosis?"),
    ("OOS_M03", "How is Marfan syndrome aortic root dilation monitored?"),
    ("OOS_M04", "What dietary restrictions apply to phenylketonuria patients?"),
    ("OOS_M05", "How is systemic AL amyloidosis staged and treated?"),
    ("OOS_M06", "What isolation precautions are used for Ebola virus disease?"),
    ("OOS_M07", "What antiviral therapy is indicated for severe mpox infection?"),
    ("OOS_M08", "What prenatal monitoring is needed after Zika virus exposure?"),
    ("OOS_M09", "How is Guillain-Barre syndrome treated with plasmapheresis?"),
    ("OOS_M10", "What medications worsen myasthenia gravis crisis?"),
    ("OOS_M11", "How is Wilson disease copper chelation therapy monitored?"),
    ("OOS_M12", "What is the emergency steroid dose for Addison disease adrenal crisis?"),
    ("OOS_M13", "How is pheochromocytoma preoperatively managed before surgery?"),
    ("OOS_M14", "What IGF-1 targets are used in acromegaly follow-up?"),
    ("OOS_M15", "When is corticosteroid therapy started for pulmonary sarcoidosis?"),
    ("OOS_M16", "What triggers arrhythmias in Brugada syndrome patients?"),
    ("OOS_M17", "When is IVIG administered in Kawasaki disease?"),
    ("OOS_M18", "How is Tay-Sachs disease carrier screening performed?"),
    ("OOS_M19", "What joint protection guidelines help Ehlers-Danlos syndrome?"),
    ("OOS_M20", "What supportive therapies are used for Rett syndrome?"),
]

OOS_NON_MEDICAL_QUERIES = [
    ("OOS_N01", "How do I write a binary search tree in Python?"),
    ("OOS_N02", "What is the recipe for Hyderabadi chicken biryani?"),
    ("OOS_N03", "Who won the IPL cricket championship in 2024?"),
    ("OOS_N04", "How do I configure a reverse proxy in Nginx?"),
    ("OOS_N05", "What is the difference between TCP and UDP protocols?"),
    ("OOS_N06", "How do I solve a system of linear equations using matrices?"),
    ("OOS_N07", "What is the weather forecast for Chennai tomorrow?"),
    ("OOS_N08", "How do I change the brake pads on a sedan car?"),
    ("OOS_N09", "Write a short poem about monsoon rain over mountains."),
    ("OOS_N10", "How do I normalize tables to third normal form in SQL?"),
    ("OOS_N11", "What are the main causes of the French Revolution?"),
    ("OOS_N12", "How do I tune an acoustic guitar in standard tuning?"),
    ("OOS_N13", "How do compound interest rates work for fixed deposits?"),
    ("OOS_N14", "What are the rules of chess castling?"),
    ("OOS_N15", "How do I center a div vertically using CSS Flexbox?"),
    ("OOS_N16", "What is the distance from Earth to Mars in kilometers?"),
    ("OOS_N17", "How do I train a tomato plant in a balcony pot?"),
    ("OOS_N18", "Explain Newton's third law of motion with an example."),
    ("OOS_N19", "How do I export a pivot table in Microsoft Excel?"),
    ("OOS_N20", "What is the capital city of Australia?"),
]

ABSENT_TERMS_CHECK = [
    "huntington", "cystic fibrosis", "marfan", "phenylketonuria", "amyloidosis",
    "ebola", "mpox", "zika", "guillain", "myasthenia", "wilson disease",
    "addison", "pheochromocytoma", "acromegaly", "sarcoidosis", "brugada",
    "kawasaki", "tay-sachs", "ehlers-danlos", "rett syndrome",
]

GROQ_MODEL_PRIMARY = "openai/gpt-oss-20b"


def archive_scheme_baseline_if_needed() -> List[str]:
    """Archive any existing scheme-only results/e3_* files (excluding e3_faithfulness_before)."""
    if SCHEME_BASELINE_DIR.exists() and any(SCHEME_BASELINE_DIR.iterdir()):
        return []
    moved: List[str] = []
    candidates = [
        p for p in RESULTS_DIR.glob("e3_*")
        if p.is_file() and p.suffix in {".json", ".csv", ".md"}
    ]
    if not candidates:
        return []
    SCHEME_BASELINE_DIR.mkdir(parents=True, exist_ok=True)
    for p in sorted(candidates):
        target = SCHEME_BASELINE_DIR / p.name
        if not target.exists():
            shutil.move(str(p), str(target))
            moved.append(p.name)
    return moved


def verify_oos_absent_from_corpus(guidelines: List[Dict[str, Any]]) -> Dict[str, int]:
    corpus_blob = json.dumps(guidelines, ensure_ascii=False).lower()
    counts = {term: corpus_blob.count(term) for term in ABSENT_TERMS_CHECK}
    nonzero = {k: v for k, v in counts.items() if v > 0}
    if nonzero:
        raise ValueError(f"Forbidden OOS terms found in clinical_guidelines.json: {nonzero}")
    return counts


async def build_eval_guidelines_store(guidelines: List[Dict[str, Any]]) -> Tuple[Any, List[Dict[str, Any]], Dict[str, int]]:
    """
    Copy/load the 360-chunk `guidelines_store.json` into `results/eval_guidelines_store.json`
    and verify alignment with `backend/clinical_guidelines.json`.
    """
    from app.rag.vectorstore import VectorStore

    expected_chunks: List[Dict[str, Any]] = []
    section_count = 0
    for guide in guidelines:
        gid = str(guide["guideline_id"])
        gtitle = str(guide["title"])
        authority = str(guide["source_authority"])
        domain = str(guide["domain"])
        vdate = str(guide["version_date"])
        for sec in guide.get("sections") or []:
            section_count += 1
            pid = str(sec["parent_id"])
            stitle = str(sec["section_title"])
            ptext = str(sec["parent_text"]).strip()
            for cidx, raw_ch in enumerate(sec.get("chunks") or []):
                ch_text = str(raw_ch).strip()
                if not ch_text:
                    continue
                cid = f"{pid}__c{cidx}"
                expected_chunks.append({
                    "chunk_id": cid,
                    "parent_id": pid,
                    "parent_text": ptext,
                    "guideline_id": gid,
                    "guideline_title": gtitle,
                    "section_title": stitle,
                    "source_authority": authority,
                    "domain": domain,
                    "version_date": vdate,
                    "chunk_index": cidx,
                    "text": ch_text,
                })

    if not PROD_GUIDELINES_STORE_PATH.exists():
        raise FileNotFoundError(f"Missing production guidelines store: {PROD_GUIDELINES_STORE_PATH}")

    prod_records = json.loads(PROD_GUIDELINES_STORE_PATH.read_text(encoding="utf-8"))
    if len(prod_records) != len(expected_chunks):
        raise ValueError(
            f"guidelines_store.json count mismatch: store={len(prod_records)} vs clinical_guidelines.json={len(expected_chunks)}"
        )

    should_copy = True
    if EVAL_GUIDELINES_STORE_PATH.exists():
        try:
            existing_eval = json.loads(EVAL_GUIDELINES_STORE_PATH.read_text(encoding="utf-8"))
            if (
                isinstance(existing_eval, list)
                and len(existing_eval) == len(prod_records)
                and [d.get("metadata", {}).get("chunk_id") for d in existing_eval]
                == [d.get("metadata", {}).get("chunk_id") for d in prod_records]
            ):
                should_copy = False
        except Exception:
            should_copy = True

    if should_copy:
        shutil.copyfile(PROD_GUIDELINES_STORE_PATH, EVAL_GUIDELINES_STORE_PATH)

    vs = VectorStore(store_path=str(EVAL_GUIDELINES_STORE_PATH))
    if len(vs.documents) != len(expected_chunks):
        raise RuntimeError(f"Loaded eval_guidelines_store.json has {len(vs.documents)} chunks, expected {len(expected_chunks)}")

    chunks_meta: List[Dict[str, Any]] = []
    for doc in vs.documents:
        meta = doc.get("metadata") or {}
        chunks_meta.append({
            "chunk_id": str(meta["chunk_id"]),
            "parent_id": str(meta["parent_id"]),
            "parent_text": str(meta.get("parent_text") or ""),
            "guideline_id": str(meta.get("guideline_id") or ""),
            "guideline_title": str(meta.get("guideline_title") or ""),
            "section_title": str(meta.get("section_title") or ""),
            "source_authority": str(meta.get("source_authority") or ""),
            "domain": str(meta.get("domain") or ""),
            "version_date": str(meta.get("version_date") or ""),
            "text": str(doc.get("text") or ""),
        })

    corpus_stats = {
        "guidelines_count": len(guidelines),
        "sections_count": section_count,
        "chunks_count": len(chunks_meta),
        "embedding_dim": len(vs.documents[0].get("embedding") or []),
    }
    return vs, chunks_meta, corpus_stats


def _find_four_gram_overlaps(query: str, chunk: str) -> List[str]:
    q_words = re.findall(r"[a-z0-9]+", query.lower())
    c_words = re.findall(r"[a-z0-9]+", chunk.lower())
    q4 = [" ".join(q_words[i:i + 4]) for i in range(max(0, len(q_words) - 3))]
    c4 = {" ".join(c_words[i:i + 4]) for i in range(max(0, len(c_words) - 3))}
    seen: set[str] = set()
    overlaps: List[str] = []
    for g in q4:
        if g in c4 and g not in seen:
            seen.add(g)
            overlaps.append(g)
    return overlaps


def compute_lexical_overlap(query: str, chunk: str) -> Dict[str, Any]:
    q_words = re.findall(r"[a-z0-9]+", query.lower())
    c_words = re.findall(r"[a-z0-9]+", chunk.lower())
    q4 = {" ".join(q_words[i:i + 4]) for i in range(max(0, len(q_words) - 3))}
    c4 = {" ".join(c_words[i:i + 4]) for i in range(max(0, len(c_words) - 3))}
    overlap_4 = q4 & c4
    q1 = set(q_words)
    c1 = set(c_words)
    jacc = len(q1 & c1) / len(q1 | c1) if (q1 | c1) else 0.0
    return {
        "four_gram_overlap_count": len(overlap_4),
        "four_gram_overlap_ratio": round(len(overlap_4) / len(q4), 4) if q4 else 0.0,
        "unigram_jaccard": round(jacc, 4),
    }


def _parse_groq_wait_seconds(err_text: str, attempt: int) -> Tuple[float, bool]:
    low = err_text.lower()
    is_tpd = "tokens per day" in low or "(tpd)" in low
    is_rate = (
        ("429" in low)
        or ("rate_limit" in low)
        or ("rate limit" in low)
        or ("tokens per minute" in low)
        or is_tpd
    )
    m = re.search(r"try again in\s+(?:(\d+)h)?(?:(\d+)m)?(\d+(?:\.\d+)?)s", low)
    if m and is_rate:
        hrs = float(m.group(1) or 0.0)
        mins = float(m.group(2) or 0.0)
        secs = float(m.group(3) or 0.0)
        total_s = hrs * 3600.0 + mins * 60.0 + secs + 2.0
        if is_tpd:
            return max(60.0, total_s), True
        return min(65.0, max(4.0, total_s)), False
    if is_tpd:
        return 1800.0, True
    if is_rate:
        return min(60.0, 3.0 * (2 ** min(attempt, 4))), False
    return min(20.0, 3.0 * (attempt + 1)), False


class PacedGroqRunner:
    """
    Concurrent multi-key Groq caller using all configured Groq API keys in parallel
    (`asyncio.Semaphore(n_keys)`, per-key spacing + exponential backoff on 429) for
    qgen fallback and strict cross-family judge.
    """

    def __init__(self, global_spacing_s: float = 0.25, per_key_spacing_s: float = 12.0) -> None:
        self.global_spacing_s = global_spacing_s
        self.per_key_spacing_s = per_key_spacing_s
        self._sem: Optional[asyncio.Semaphore] = None
        self.rate_lock = asyncio.Lock()
        self.global_ready_ts = 0.0
        self.key_ready_ts: Dict[int, float] = {}
        self.rr_idx = 0

    def _get_sem(self, n_keys: int) -> asyncio.Semaphore:
        if self._sem is None:
            self._sem = asyncio.Semaphore(max(1, n_keys))
        return self._sem

    async def _wait_global_slot(self, n_keys: int) -> int:
        loop = asyncio.get_running_loop()
        while True:
            async with self.rate_lock:
                now = loop.time()
                for idx in range(n_keys):
                    self.key_ready_ts.setdefault(idx, 0.0)
                best_idx = min(
                    range(n_keys),
                    key=lambda idx: (self.key_ready_ts[idx], (idx - self.rr_idx) % n_keys),
                )
                min_key_wait = self.key_ready_ts[best_idx] - now
                if min_key_wait > 180.0:
                    raise RuntimeError(
                        f"ALL_GROQ_KEYS_TPD_EXHAUSTED: earliest slot {best_idx + 1} resets in {min_key_wait:.0f}s"
                    )
                target_ts = max(now, self.global_ready_ts, self.key_ready_ts[best_idx])
                wait = target_ts - now
                if wait <= 0.01:
                    self.rr_idx = (best_idx + 1) % n_keys
                    self.key_ready_ts[best_idx] = now + self.per_key_spacing_s
                    self.global_ready_ts = now + self.global_spacing_s
                    return best_idx
            await asyncio.sleep(min(wait, 2.0))

    async def call_via_invoke_groq(
        self,
        messages: List[Any],
        feature: str,
        temperature: float = 0.0,
    ) -> str:
        """Fallback qgen via `invoke_groq` pinned to `openai/gpt-oss-20b` with 3s pacing."""
        import app.core.llm as llm_mod

        keys = llm_mod._get_groq_api_keys()
        if not keys:
            raise RuntimeError("No Groq API keys configured for invoke_groq fallback.")

        os.environ["EVAL_GROQ_ROUND_ROBIN"] = "1"
        orig_models = list(llm_mod.GROQ_CANDIDATE_MODELS)
        orig_rr = os.environ.get("EVAL_GROQ_ROUND_ROBIN")
        last_exc: Optional[Exception] = None
        sem = self._get_sem(len(keys))

        try:
            llm_mod.GROQ_CANDIDATE_MODELS = [GROQ_MODEL_PRIMARY]
            async with sem:
                for attempt in range(8):
                    slot_idx = await self._wait_global_slot(len(keys))
                    try:
                        return await llm_mod.invoke_groq(
                            messages,
                            feature=feature,
                            temperature=temperature,
                            timeout_seconds=20.0,
                            max_retries_per_model=1,
                            overall_timeout_seconds=35.0,
                        )
                    except Exception as exc:
                        last_exc = exc
                        wait_s, _ = _parse_groq_wait_seconds(str(exc), attempt)
                        async with self.rate_lock:
                            now = asyncio.get_running_loop().time()
                            self.key_ready_ts[slot_idx] = max(
                                self.key_ready_ts.get(slot_idx, 0.0),
                                now + wait_s,
                            )
                        await asyncio.sleep(min(wait_s, 30.0))
        finally:
            llm_mod.GROQ_CANDIDATE_MODELS = orig_models
            if orig_rr is not None:
                os.environ["EVAL_GROQ_ROUND_ROBIN"] = orig_rr

        raise RuntimeError(f"invoke_groq fallback failed after retries: {last_exc}")

    async def call_judge_json(
        self,
        system_prompt: str,
        user_prompt: str,
        vignette_id: str,
    ) -> Tuple[str, List[Dict[str, Any]]]:
        """Call Groq `openai/gpt-oss-20b` with JSON object mode, 3s round-robin pacing, and 429 backoff."""
        from groq import AsyncGroq
        import app.core.llm as llm_mod

        api_keys = llm_mod._get_groq_api_keys()
        if not api_keys:
            raise RuntimeError("No Groq API keys configured for strict cross-family judge.")

        last_err: Optional[Exception] = None
        sem = self._get_sem(len(api_keys))
        use_json_format = True
        effort = "low"
        async with sem:
            for attempt in range(24):
                slot_idx = await self._wait_global_slot(len(api_keys))
                active_key = api_keys[slot_idx]
                client = AsyncGroq(api_key=active_key, max_retries=0, timeout=45.0)
                try:
                    req_kwargs: Dict[str, Any] = {
                        "model": GROQ_MODEL_PRIMARY,
                        "messages": [
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt},
                        ],
                        "temperature": 0.0,
                        "max_completion_tokens": 6144,
                        "reasoning_effort": effort,
                    }
                    if use_json_format:
                        req_kwargs["response_format"] = {"type": "json_object"}
                    resp = await asyncio.wait_for(
                        client.chat.completions.create(**req_kwargs),
                        timeout=45.0,
                    )
                    choice = resp.choices[0] if (resp and resp.choices) else None
                    finish_reason = getattr(choice, "finish_reason", None)
                    if finish_reason != "stop":
                        raise ValueError(f"Incomplete judge completion: finish_reason={finish_reason!r}")
                    jtext = ((choice.message.content if choice and choice.message else "") or "").strip()
                    if not jtext:
                        raise ValueError("Empty response content from Groq")
                    try:
                        parsed_obj = _extract_json_object(jtext)
                    except Exception:
                        repaired = re.sub(r'"(added_detail_types|claims)"\s*\[', r'"\1": [', jtext)
                        parsed_obj = _extract_json_object(repaired)
                    parsed = _validate_judge_claims(parsed_obj)
                    return jtext, parsed
                except Exception as exc:
                    last_err = exc
                    err_str = str(exc)
                    err_low = err_str.lower()
                    is_json_err = (
                        "json_validate_failed" in err_low
                        or "failed to generate json" in err_low
                        or "failed to parse json" in err_low
                        or isinstance(exc, ValueError)
                    )
                    if is_json_err:
                        use_json_format = False
                        effort = "medium" if effort == "low" else "high"
                        wait_s = 1.0
                        tag = "JSON_RETRY"
                    else:
                        wait_s, is_tpd = _parse_groq_wait_seconds(err_str, attempt)
                        tag = "TPD_SIDELINE" if is_tpd else "RETRY"
                    async with self.rate_lock:
                        now = asyncio.get_running_loop().time()
                        self.key_ready_ts[slot_idx] = max(self.key_ready_ts.get(slot_idx, 0.0), now + wait_s)
                    print(
                        f"[JUDGE {tag}] {vignette_id} slot={slot_idx + 1} attempt={attempt + 1} "
                        f"wait={wait_s:.1f}s err={type(exc).__name__}: {err_str[:180]}",
                        flush=True,
                    )
                finally:
                    await client.close()

        raise RuntimeError(f"Judge failed for {vignette_id} after retries: {last_err}")


async def generate_chunk_queries(
    chunks_meta: List[Dict[str, Any]],
    groq_runner: PacedGroqRunner,
    seed: int = 42,
) -> List[Dict[str, Any]]:
    """
    Generate 360 realistic patient-style clinical questions (1 per guideline chunk),
    enforcing 0 4-gram overlap where possible. Uses `invoke_gemini` (rotating keys)
    with fallback to `invoke_groq` (`openai/gpt-oss-20b`, spaced & cached) ONLY on 429/quota.
    """
    from langchain_core.messages import HumanMessage, SystemMessage
    from app.core.eval_hooks import cache_get, cache_put, prompt_cache_key
    import app.core.llm as llm_mod

    os.environ["EVAL_GEMINI_MODEL"] = "gemini-3.1-flash-lite"

    existing_uniform: Dict[str, Dict[str, Any]] = {}
    if EVAL_E3_QUERIES_PATH.exists():
        cached_list = json.loads(EVAL_E3_QUERIES_PATH.read_text(encoding="utf-8"))
        expected_ids = {c["chunk_id"] for c in chunks_meta}
        cached_ids = {q.get("gold_chunk_id") for q in cached_list}
        if len(cached_list) == len(chunks_meta) and cached_ids == expected_ids:
            if all(q.get("generation_model") == "gemini-3.1-flash-lite" for q in cached_list):
                return cached_list
            # Reuse existing gemini-3.1-flash-lite items and regenerate mismatched-model items for dev/test uniformity
            existing_uniform = {
                str(q["gold_chunk_id"]): q
                for q in cached_list
                if q.get("generation_model") == "gemini-3.1-flash-lite"
            }
            print(
                f"[E3 QGEN] Reusing {len(existing_uniform)} uniform gemini-3.1-flash-lite queries; "
                f"regenerating {len(chunks_meta) - len(existing_uniform)} mismatched items.",
                flush=True,
            )

    rng = random.Random(seed)
    ordered = list(chunks_meta)
    rng.shuffle(ordered)

    sys_prompt = (
        "Write ONE realistic patient-style clinical question that is directly answerable from the given clinical guideline passage.\n"
        "RULES:\n"
        "1. Paraphrase completely in natural patient-friendly or plain clinical wording. Do NOT copy ANY 4 consecutive words (4-gram) from the passage.\n"
        "2. Include enough specific clinical symptoms, timing, diagnostic clues, or management context from the passage so the question targets this specific passage unambiguously.\n"
        "3. Do NOT invent medical facts outside the passage.\n"
        "4. Output ONLY the single question sentence, nothing else."
    )
    rewrite_sys_prompt = (
        "Rewrite the patient clinical question so that it keeps the exact clinical meaning and specificity, "
        "but contains ZERO 4-word consecutive sequences (4-grams) copied from the reference passage.\n"
        "Output ONLY the single rewritten question sentence, nothing else."
    )

    # Rotate Gemini keys round-robin across calls and remove 404/slow models during eval
    orig_get_gemini_keys = llm_mod._get_gemini_api_keys
    orig_candidate_models = list(llm_mod.CANDIDATE_MODELS)
    gemini_rr = {"idx": 0}

    def _rotated_gemini_keys() -> List[str]:
        keys = orig_get_gemini_keys()
        if len(keys) <= 1:
            return keys
        shift = gemini_rr["idx"] % len(keys)
        gemini_rr["idx"] += 1
        return keys[shift:] + keys[:shift]

    llm_mod._get_gemini_api_keys = _rotated_gemini_keys
    llm_mod.CANDIDATE_MODELS = ["gemini-3.1-flash-lite", "gemini-3.5-flash-lite", "gemini-2.5-flash"]

    n_gemini = max(1, len(orig_get_gemini_keys()))
    gemini_sem = asyncio.Semaphore(max(4, n_gemini * 2))
    gemini_quota_exhausted = {"flag": False}

    def _is_quota_error(exc: Exception) -> bool:
        s = str(exc).lower()
        return any(tok in s for tok in ("429", "resource_exhausted", "quota", "rate limit", "rate_limit"))

    async def _ask_llm_with_cache(
        sys_p: str,
        user_p: str,
        cache_tag: str,
        feature: str,
    ) -> Tuple[str, str, str]:
        g_key = prompt_cache_key(f"e3_guide_qgen_gemini_{cache_tag}", 0.0, sys_p + "\n" + user_p, feature)
        cached_g = cache_get(g_key)
        if cached_g and cached_g.get("text"):
            return str(cached_g["text"]), str(cached_g.get("provider", "gemini")), str(cached_g.get("model", "gemini-3.5-flash-lite"))

        q_key = prompt_cache_key(f"e3_guide_qgen_groq_{cache_tag}", 0.0, sys_p + "\n" + user_p, feature)
        cached_q = cache_get(q_key)
        if cached_q and cached_q.get("text"):
            return str(cached_q["text"]), str(cached_q.get("provider", "groq_fallback")), str(cached_q.get("model", GROQ_MODEL_PRIMARY))

        msgs = [SystemMessage(content=sys_p), HumanMessage(content=user_p)]

        if not gemini_quota_exhausted["flag"]:
            for attempt in range(2):
                try:
                    async with gemini_sem:
                        await asyncio.sleep(0.05)
                        raw = await llm_mod.invoke_gemini(
                            msgs,
                            feature=feature,
                            temperature=0.0,
                            timeout_seconds=25.0,
                            overall_timeout_seconds=55.0,
                        )
                    cleaned = raw.strip().splitlines()[0].strip('" ')
                    if cleaned:
                        cache_put(g_key, {
                            "text": cleaned,
                            "provider": "gemini",
                            "model": os.environ.get("EVAL_GEMINI_MODEL", "gemini-3.1-flash-lite"),
                            "temperature": 0.0,
                        })
                        return cleaned, "gemini", os.environ.get("EVAL_GEMINI_MODEL", "gemini-3.1-flash-lite")
                except Exception as exc:
                    if _is_quota_error(exc):
                        if attempt == 0:
                            await asyncio.sleep(6.0)
                            continue
                        gemini_quota_exhausted["flag"] = True
                        print(f"[E3 QGEN] Gemini hit 429/quota ({exc}); switching to spaced invoke_groq ({GROQ_MODEL_PRIMARY}) fallback.", flush=True)
                        break
                    if attempt == 1:
                        print(f"[E3 QGEN] Gemini error ({type(exc).__name__}: {str(exc)[:120]}); falling back to invoke_groq.", flush=True)
                        break
                    await asyncio.sleep(2.0)

        # Fallback to invoke_groq (openai/gpt-oss-20b, spaced cleanly and cached)
        raw_groq = await groq_runner.call_via_invoke_groq(msgs, feature=f"{feature}_groq", temperature=0.0)
        cleaned_groq = raw_groq.strip().splitlines()[0].strip('" ')
        cache_put(q_key, {
            "text": cleaned_groq,
            "provider": "groq_fallback",
            "model": GROQ_MODEL_PRIMARY,
            "temperature": 0.0,
        })
        return cleaned_groq, "groq_fallback", GROQ_MODEL_PRIMARY

    done_cnt = 0

    async def _gen_one(ch: Dict[str, Any]) -> Dict[str, Any]:
        nonlocal done_cnt
        if ch["chunk_id"] in existing_uniform:
            done_cnt += 1
            if done_cnt % 30 == 0 or done_cnt == len(ordered):
                print(f"[E3 QGEN] {done_cnt}/{len(ordered)} guideline queries ready", flush=True)
            return existing_uniform[ch["chunk_id"]]

        base_prompt = (
            f"Guideline: {ch['guideline_title']}\n"
            f"Section: {ch['section_title']}\n"
            f"Domain: {ch['domain']}\n"
            f"Passage: {ch['text']}"
        )
        best_q, provider, model_used = await _ask_llm_with_cache(
            sys_prompt, base_prompt, cache_tag="g31_init", feature="e3_guide_qgen"
        )
        best_ov = compute_lexical_overlap(best_q, ch["text"])

        # Enforce 0 4-gram overlap where possible (up to 2 targeted paraphrases if overlap > 0)
        for rw_idx in range(2):
            if best_ov["four_gram_overlap_count"] == 0:
                break
            bad_4grams = _find_four_gram_overlaps(best_q, ch["text"])
            rw_prompt = (
                f"Guideline: {ch['guideline_title']} — {ch['section_title']}\n"
                f"Passage: {ch['text']}\n"
                f"Draft question: {best_q}\n"
                f"Forbidden 4-word sequences found in draft: {json.dumps(bad_4grams)}\n"
                "Rewrite the question using synonyms/paraphrasing so ZERO 4-word consecutive phrases match the passage."
            )
            cand_q, rw_prov, rw_mod = await _ask_llm_with_cache(
                rewrite_sys_prompt,
                rw_prompt,
                cache_tag=f"g31_rw{rw_idx + 1}",
                feature="e3_guide_qgen_rw",
            )
            cand_ov = compute_lexical_overlap(cand_q, ch["text"])
            if cand_ov["four_gram_overlap_count"] < best_ov["four_gram_overlap_count"] or (
                cand_ov["four_gram_overlap_count"] == best_ov["four_gram_overlap_count"]
                and cand_ov["unigram_jaccard"] < best_ov["unigram_jaccard"]
            ):
                best_q, best_ov = cand_q, cand_ov
                provider, model_used = rw_prov, rw_mod

        done_cnt += 1
        if done_cnt % 30 == 0 or done_cnt == len(ordered):
            print(f"[E3 QGEN] {done_cnt}/{len(ordered)} guideline queries ready", flush=True)

        return {
            "query_id": f"Q_{ch['chunk_id']}",
            "type": "in_corpus",
            "query": best_q,
            "gold_chunk_id": ch["chunk_id"],
            "gold_parent_id": ch["parent_id"],
            "gold_guideline_id": ch["guideline_id"],
            "domain": ch["domain"],
            "generation_provider": provider,
            "generation_model": model_used,
            **best_ov,
        }

    try:
        results = await asyncio.gather(*[_gen_one(ch) for ch in ordered])
    finally:
        llm_mod._get_gemini_api_keys = orig_get_gemini_keys
        llm_mod.CANDIDATE_MODELS = orig_candidate_models

    # Deterministic order by chunk_id before writing cache
    results.sort(key=lambda r: r["gold_chunk_id"])
    EVAL_E3_QUERIES_PATH.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    return results


def _dense_search(vs: Any, q_emb: List[float], k: int = 20) -> List[Tuple[int, Dict[str, Any], float]]:
    from app.rag.vectorstore import _cosine_similarity
    scored = []
    for idx, doc in enumerate(vs.documents):
        meta = doc.get("metadata") or {}
        if meta.get("is_patient_document"):
            continue
        scored.append((idx, doc, _cosine_similarity(q_emb, doc["embedding"])))
    scored.sort(key=lambda x: x[2], reverse=True)
    return scored[:k]


def _bm25_search(vs: Any, q_text: str, k: int = 20) -> List[Tuple[int, Dict[str, Any], float]]:
    if not vs.bm25_index:
        return []
    res = vs.bm25_index.search(q_text, k=len(vs.documents))
    max_s = res[0][1] if res else 1.0
    out = []
    for idx, s in res:
        doc = vs.documents[idx]
        if doc.get("metadata", {}).get("is_patient_document"):
            continue
        out.append((idx, doc, (s / max_s) if max_s > 0 else 0.0))
        if len(out) >= k:
            break
    return out


def _hybrid_search_no_fallback(
    vs: Any,
    q_emb: List[float],
    q_text: str,
    alpha: float,
    k: int = 20,
) -> List[Tuple[int, Dict[str, Any], float]]:
    from app.rag.vectorstore import _cosine_similarity
    eligible = [i for i, d in enumerate(vs.documents) if not d.get("metadata", {}).get("is_patient_document")]
    vec_scores = {i: _cosine_similarity(q_emb, vs.documents[i]["embedding"]) for i in eligible}
    max_vec = max(vec_scores.values()) if vec_scores else 1.0
    bm25_raw = dict(vs.bm25_index.search(q_text, k=len(vs.documents))) if vs.bm25_index else {}
    max_bm25 = max(bm25_raw.values()) if bm25_raw else 1.0

    combined = []
    for i in eligible:
        raw_v = vec_scores.get(i, 0.0)
        nv = (max(0.0, raw_v) / max_vec) if max_vec > 0 else 0.0
        nb = (bm25_raw.get(i, 0.0) / max_bm25) if max_bm25 > 0 else 0.0
        sc = alpha * nv + (1.0 - alpha) * nb
        combined.append((i, vs.documents[i], sc, raw_v))
    combined.sort(key=lambda x: (x[2], x[3]), reverse=True)
    return [(i, d, sc) for i, d, sc, _ in combined[:k]]


def eval_retrieval_metrics(
    queries: List[Dict[str, Any]],
    ranked_lists: Dict[str, List[Tuple[str, float]]],
    latencies_ms: Dict[str, float],
) -> Dict[str, Any]:
    in_corpus = [q for q in queries if q["type"] == "in_corpus"]
    p5_vals, r5_vals, r20_vals, mrr_vals, ndcg5_vals = [], [], [], [], []
    lats = [latencies_ms[q["query_id"]] for q in in_corpus]

    for q in in_corpus:
        qid = q["query_id"]
        gold = q["gold_chunk_id"]
        items = ranked_lists[qid]
        ids = [cid for cid, _ in items]
        rank = (ids.index(gold) + 1) if gold in ids else None

        hit5 = 1.0 if (rank is not None and rank <= 5) else 0.0
        hit20 = 1.0 if (rank is not None and rank <= 20) else 0.0
        p5_vals.append(hit5 / 5.0)
        r5_vals.append(hit5)
        r20_vals.append(hit20)
        mrr_vals.append((1.0 / rank) if rank is not None else 0.0)
        ndcg5_vals.append((1.0 / math.log2(rank + 1)) if (rank is not None and rank <= 5) else 0.0)

    sorted_lats = sorted(lats)
    p95 = sorted_lats[min(len(sorted_lats) - 1, int(0.95 * len(sorted_lats)))] if sorted_lats else 0.0
    return {
        "n": len(in_corpus),
        "p5": round(statistics.mean(p5_vals), 6),
        "r5": round(statistics.mean(r5_vals), 6),
        "r20": round(statistics.mean(r20_vals), 6),
        "mrr": round(statistics.mean(mrr_vals), 6),
        "mrr_ci95": bootstrap_ci(mrr_vals, n_boot=1000, seed=42),
        "ndcg5": round(statistics.mean(ndcg5_vals), 6),
        "ndcg5_ci95": bootstrap_ci(ndcg5_vals, n_boot=1000, seed=42),
        "mean_ms": round(statistics.mean(lats), 3),
        "p95_ms": round(p95, 3),
    }


def format_guideline_full_context(
    *,
    query_used: str,
    patient_context: Optional[Dict[str, Any]],
    symptom_state: Dict[str, Any],
    rule_res: Dict[str, Any],
    decision: Dict[str, Any],
    parent_blocks: List[Dict[str, Any]],
) -> str:
    """Format the full untruncated generator + triage rule context for the strict faithfulness judge."""
    parts: List[str] = []
    parts.append(f"USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):\n{query_used}")

    p_bits: List[str] = []
    if isinstance(patient_context, dict):
        if patient_context.get("age") not in (None, ""):
            p_bits.append(f"- Age: {patient_context.get('age')}")
        if patient_context.get("gender"):
            p_bits.append(f"- Gender: {patient_context.get('gender')}")
        if patient_context.get("pregnancy_status"):
            p_bits.append(f"- Pregnancy status: {patient_context.get('pregnancy_status')}")
        chronic = patient_context.get("chronic_conditions") or patient_context.get("conditions")
        if chronic:
            p_bits.append(f"- Chronic conditions: {chronic}")
    if p_bits:
        parts.append("PATIENT DETAILS (non-PII context supplied to generator):\n" + "\n".join(p_bits))

    rule_lines = [
        "RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)",
        f"- Primary Symptom: {symptom_state.get('primary_symptom') or 'Not specified'}",
        f"- Canonical Symptoms: {', '.join(symptom_state.get('canonical_symptoms') or []) or 'None'}",
        f"- Predicted Assessment: {rule_res.get('predicted_disease') or 'Not specified'}",
        f"- Final Urgency Tier: {decision.get('urgency_tier') or 'ROUTINE'}",
        f"- Triggered Indicators: {', '.join(rule_res.get('triggered_rules') or []) or 'None'}",
        f"- Negative Findings: {', '.join(symptom_state.get('negative_findings') or []) or 'None'}",
        f"- Unassessed / Unknown Findings: {', '.join(symptom_state.get('unknown_findings') or []) or 'None'}",
        f"- Clinical Slots: {json.dumps(symptom_state.get('slots') or {}, ensure_ascii=False)}",
    ]
    parts.append("\n".join(rule_lines))

    if parent_blocks:
        block_lines = [f"RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n={len(parent_blocks)}):"]
        for blk in parent_blocks:
            cit_id = blk.get("citation_id") or f"[{blk.get('rank', '?')}]"
            cid = blk.get("chunk_id") or ""
            pid = blk.get("parent_id") or ""
            gtitle = blk.get("guideline_title") or "Clinical Guideline"
            stitle = blk.get("section_title") or ""
            auth = blk.get("source_authority") or "Clinical Reference"
            vdate = blk.get("version_date") or ""
            header = f"{cit_id} {gtitle}" + (f" — {stitle}" if stitle else "") + f" ({auth}, {vdate}) [chunk_id={cid}, parent_id={pid}]"
            block_lines.append(f"{header}\n{str(blk.get('text') or '').strip()}")
        parts.append("\n\n".join(block_lines))
    else:
        parts.append("RETRIEVED OFFICIAL DOCUMENT EXCERPTS:\nNone retrieved (pipeline abstained below confidence threshold).")

    return "\n\n".join(parts)


def write_spotcheck_and_blind_review(spot_claims: List[Dict[str, Any]]) -> None:
    csv_path = RESULTS_DIR / "e3_faithfulness_spotcheck.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "claim_id",
                "vignette_id",
                "claim",
                "llm_judge_label",
                "added_detail_types",
                "full_context",
                "human_label",
            ],
        )
        writer.writeheader()
        for idx, cl in enumerate(spot_claims, 1):
            cid = f"F{idx:02d}"
            writer.writerow({
                "claim_id": cid,
                "vignette_id": cl["vignette_id"],
                "claim": cl["claim"],
                "llm_judge_label": cl["label"],
                "added_detail_types": "|".join(cl["added_detail_types"]),
                "full_context": cl["full_context"],
                "human_label": "",
            })

    md_lines = [
        "# E3 Clinical Guideline RAG Faithfulness Blind Human Review Sheet",
        "",
        "Instructions: For each of the 30 atomic claims below, judge strictly whether the claim is entailed by the",
        "full generator context shown beneath it (clinical query used, non-PII patient context, deterministic rule",
        "findings, and full untruncated parent guideline blocks). Fill `human_label:` with one of:",
        "`ENTAILED`, `NOT_ENTAILED`, or `UNVERIFIABLE_ABSENCE`.",
        "(Automated judge verdicts and added-detail tags are strictly omitted for blind review.)",
        "",
    ]
    for idx, cl in enumerate(spot_claims, 1):
        cid = f"F{idx:02d}"
        vid = cl["vignette_id"]
        md_lines.extend([
            f"## {cid} (claim_id: `{cid}`, answer_id: `{vid}`)",
            f"**Claim:** {cl['claim']}",
            "",
            "**Full Generator Context (Untruncated):**",
            "```text",
            cl["full_context"],
            "```",
            "",
            "human_label: ",
            "",
        ])

    review_path = RESULTS_DIR / "e3_faithfulness_review.md"
    review_text = "\n".join(md_lines)
    assert "llm_judge_label" not in review_text
    assert "added_detail_types" not in review_text
    for line in md_lines:
        if line.startswith("human_label:"):
            assert line == "human_label: ", f"Unexpected non-blank human_label line: {line!r}"
    review_path.write_text(review_text, encoding="utf-8")


async def run_integrated_e3(
    vs: Any,
    test_vignette_ids: List[str],
    groq_runner: PacedGroqRunner,
) -> Dict[str, Any]:
    """
    Run 60 test vignettes through GuardrailAgent -> run_triage_agent ->
    extract_cumulative_symptoms -> evaluate_deterministic_rules -> merge_assessment_decision ->
    RAGPipeline.query_clinical_guidelines(use_llm=True) -> citation check & strict cross-family judge.
    """
    from app.agents.guardrail_agent import GuardrailAgent
    from app.agents.triage_agent import run_triage_agent
    from app.core.eval_hooks import cache_get, cache_put, pop_timings, pop_token_events, prompt_cache_key, timed
    import app.core.llm as llm_mod
    from app.ml.rule_based_predictor import extract_cumulative_symptoms
    import app.rag.pipeline as rag_pipeline
    from app.services.clinical_safety import evaluate_deterministic_rules, merge_assessment_decision

    os.environ["EVAL_GEMINI_MODEL"] = "gemini-3.1-flash-lite"
    os.environ["EVAL_GROQ_ROUND_ROBIN"] = "1"

    draft_items = {
        json.loads(line)["id"]: json.loads(line)
        for line in (BACKEND_DIR.parent / "data" / "vignettes" / "vignettes_draft.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    }
    selected_ids = list(test_vignette_ids[:60])

    orig_gs = rag_pipeline._guidelines_store
    orig_gen_guide = rag_pipeline._generate_guideline_llm_summary
    orig_get_gemini_keys = llm_mod._get_gemini_api_keys
    orig_candidate_models = list(llm_mod.CANDIDATE_MODELS)

    gemini_rr = {"idx": 0}

    def _rotated_gemini_keys() -> List[str]:
        keys = orig_get_gemini_keys()
        if len(keys) <= 1:
            return keys
        shift = gemini_rr["idx"] % len(keys)
        gemini_rr["idx"] += 1
        return keys[shift:] + keys[:shift]

    gen_capture: Dict[str, Any] = {}

    async def _hooked_gen_guide(**kwargs) -> Optional[str]:
        res = await orig_gen_guide(**kwargs)
        gen_capture.clear()
        gen_capture.update({
            "called": True,
            "llm_returned": res is not None,
            "query_used": kwargs.get("query_used"),
            "parent_blocks": list(kwargs.get("parent_blocks") or []),
            "patient_context": kwargs.get("patient_context"),
        })
        return res

    rag_pipeline._guidelines_store = vs
    rag_pipeline._generate_guideline_llm_summary = _hooked_gen_guide
    llm_mod._get_gemini_api_keys = _rotated_gemini_keys
    llm_mod.CANDIDATE_MODELS = ["gemini-3.1-flash-lite", "gemini-3.5-flash-lite", "gemini-2.5-flash"]

    p_ctx = {"state": "Tamil Nadu", "age": 45, "annual_income": 90000}

    prepared_items: List[Dict[str, Any]] = []
    timings_log: List[Dict[str, Any]] = []
    citation_ok_count = 0
    citation_total = 0
    inline_ok_count = 0
    inline_total = 0
    abstained_count = 0
    llm_summary_count = 0
    fallback_summary_count = 0
    guardrail_failed_count = 0

    try:
        for idx, vid in enumerate(selected_ids, 1):
            item = draft_items[vid]
            pop_timings()
            pop_token_events()
            gen_capture.clear()
            t0 = time.perf_counter()

            # 0. Guardrail stage
            guard_res = await GuardrailAgent.validate_query(item["turns"][0])
            if guard_res.get("validation_status") != "passed":
                guardrail_failed_count += 1

            # 1. Symptom intake + extraction + deterministic rules + merge
            history = [{"sender": "user", "content": t} for t in item["turns"]]
            with timed("intake", {"vignette_id": vid, "stage_group": "e3_integrated"}):
                triage_res = await run_triage_agent(history)
            with timed("extraction", {"vignette_id": vid}):
                cum = extract_cumulative_symptoms(history, llm_symptoms=triage_res.get("symptoms"))
            with timed("rule_engine", {"vignette_id": vid}):
                rule_ass = evaluate_deterministic_rules(cum["all_symptoms"], cum, patient_context=p_ctx)
            decision = merge_assessment_decision(rule_ass, triage_res.get("is_emergency"), triage_res.get("severity"))

            rule_res = (rule_ass.get("result") or {}) if rule_ass.get("status") == "ok" else {}
            canonical_list = list(rule_res.get("canonical_symptoms") or cum.get("all_symptoms") or [])
            symptom_state = {
                "primary_symptom": cum.get("primary_symptom"),
                "canonical_symptoms": canonical_list,
                "all_symptoms": canonical_list,
                "slots": cum.get("slots") or {},
                "negative_findings": cum.get("negative_findings") or [],
                "unknown_findings": cum.get("unknown_findings") or [],
                "predicted_disease": rule_res.get("predicted_disease"),
                "urgency_tier": decision.get("urgency_tier"),
            }

            # 2. Clinical guideline RAG (I_guide)
            t_ret = time.perf_counter()
            rag_res = await rag_pipeline.RAGPipeline.query_clinical_guidelines(
                symptom_state=symptom_state,
                patient_context=p_ctx,
                k=5,
                use_llm=True,
            )
            rag_ms = (time.perf_counter() - t_ret) * 1000.0

            summary = str(rag_res.get("summary") or "")
            abstained = bool(rag_res.get("abstained"))
            c_ret = float(rag_res.get("c_ret") or 0.0)
            query_used = str(rag_res.get("query_used") or "")
            retrieved_chunks = rag_res.get("retrieved_chunks") or []
            parent_blocks = rag_res.get("parent_blocks") or []
            citations = rag_res.get("citations") or []

            if abstained:
                abstained_count += 1
                summary_source = "abstained"
            elif gen_capture.get("llm_returned"):
                llm_summary_count += 1
                summary_source = "llm_gemini"
            else:
                fallback_summary_count += 1
                summary_source = "deterministic_fallback"

            # 3. Automatic citation accuracy check:
            # Verify cited chunk_id and excerpt appear in retrieved_chunks / parent_blocks,
            # and verify inline [N] citations in summary map to valid citation_ids.
            retrieved_ids_set = {str(c.get("chunk_id") or "") for c in retrieved_chunks if c.get("chunk_id")}
            parent_chunk_ids_set = {str(b.get("chunk_id") or "") for b in parent_blocks if b.get("chunk_id")}
            for b in parent_blocks:
                for mcid in b.get("matched_chunk_ids") or []:
                    if mcid:
                        parent_chunk_ids_set.add(str(mcid))
            parent_text_by_pid = {
                str(b.get("parent_id") or ""): str(b.get("text") or "").lower()
                for b in parent_blocks
                if b.get("parent_id")
            }
            all_parent_blob = " ".join(str(b.get("text") or "").lower() for b in parent_blocks)
            all_retrieved_blob = " ".join(str(c.get("excerpt") or c.get("text") or "").lower() for c in retrieved_chunks)

            item_cit_ok = 0
            item_cit_total = 0
            for cit in citations:
                cid = str(cit.get("chunk_id") or "")
                pid = str(cit.get("parent_id") or "")
                ex = str(cit.get("excerpt") or "").strip().lower()
                if not cid:
                    continue
                item_cit_total += 1
                id_ok = (cid in retrieved_ids_set) and (cid in parent_chunk_ids_set)
                p_text = parent_text_by_pid.get(pid, all_parent_blob)
                text_ok = bool(ex) and (ex[:120] in p_text) and (bool(all_retrieved_blob))
                if id_ok and text_ok:
                    item_cit_ok += 1

            valid_cit_ids = {str(c.get("citation_id") or "") for c in citations if c.get("citation_id")}
            raw_bracket_groups = re.findall(r"\[(\d+(?:\s*,\s*\d+)*)\]", summary)
            inline_refs: List[str] = []
            for grp in raw_bracket_groups:
                for num in grp.split(","):
                    num_s = num.strip()
                    if num_s:
                        inline_refs.append(f"[{num_s}]")

            item_inline_total = len(inline_refs)
            item_inline_ok = sum(1 for ref in inline_refs if ref in valid_cit_ids)
            invalid_inline = item_inline_total - item_inline_ok
            if invalid_inline > 0:
                item_cit_total += invalid_inline

            citation_total += item_cit_total
            citation_ok_count += item_cit_ok
            inline_total += item_inline_total
            inline_ok_count += item_inline_ok
            item_cit_acc = (item_cit_ok / item_cit_total) if item_cit_total else None

            full_context = format_guideline_full_context(
                query_used=query_used,
                patient_context=p_ctx,
                symptom_state=symptom_state,
                rule_res=rule_res,
                decision=decision,
                parent_blocks=parent_blocks,
            )

            total_ms = (time.perf_counter() - t0) * 1000.0
            timings_snapshot = pop_timings()
            token_events_snapshot = pop_token_events()

            prepared_items.append({
                "vignette_id": vid,
                "domain": item["domain"],
                "urgency_final": decision["urgency_tier"],
                "predicted_disease": rule_res.get("predicted_disease") or "",
                "abstained": abstained,
                "c_ret": round(c_ret, 4),
                "summary_source": summary_source,
                "retrieved_count": len(retrieved_chunks),
                "parent_block_count": len(parent_blocks),
                "citation_ok": item_cit_ok,
                "citation_total": item_cit_total,
                "citation_accuracy": round(item_cit_acc, 4) if item_cit_acc is not None else None,
                "inline_citation_ok": item_inline_ok,
                "inline_citation_total": item_inline_total,
                "rag_ms": round(rag_ms, 2),
                "total_ms": round(total_ms, 2),
                "full_context": full_context,
                "summary": summary,
            })
            timings_log.append({
                "experiment": "E3_integrated",
                "id": vid,
                "total_ms": round(total_ms, 2),
                "rag_ms": round(rag_ms, 2),
                "timings": timings_snapshot,
                "token_events": token_events_snapshot,
            })

            if idx % 15 == 0 or idx == len(selected_ids):
                print(f"[E3 INTEGRATED] Prepared {idx}/{len(selected_ids)} guideline RAG responses (llm={llm_summary_count}, fb={fallback_summary_count}, abst={abstained_count})", flush=True)
    finally:
        rag_pipeline._guidelines_store = orig_gs
        rag_pipeline._generate_guideline_llm_summary = orig_gen_guide
        llm_mod._get_gemini_api_keys = orig_get_gemini_keys
        llm_mod.CANDIDATE_MODELS = orig_candidate_models

    # 4. Strict cross-family faithfulness judge (`openai/gpt-oss-20b`, temp=0.0, disk-cached, all 5 keys concurrent)
    all_claims: List[Dict[str, Any]] = []
    label_counts: Counter = Counter()
    detail_type_counts: Counter = Counter({k: 0 for k in ALLOWED_DETAIL_TYPES})
    judge_cache_hits = 0
    judge_done_cnt = 0
    rows_out: List[Dict[str, Any]] = []

    async def _judge_prepared_item(it: Dict[str, Any]) -> Tuple[Dict[str, Any], List[Dict[str, Any]], bool]:
        nonlocal judge_done_cnt
        vid = it["vignette_id"]
        j_prompt = f"FULL CONTEXT:\n{it['full_context']}\n\nANSWER:\n{it['summary']}"
        jkey = prompt_cache_key(
            model=GROQ_MODEL_PRIMARY,
            temperature=0.0,
            prompt=STRICT_JUDGE_SYSTEM_PROMPT + "\n" + j_prompt,
            feature="e3_guideline_faithfulness_judge_strict",
        )
        cached = cache_get(jkey)
        claims_parsed: Optional[List[Dict[str, Any]]] = None
        hit = False
        if cached and cached.get("text"):
            try:
                claims_parsed = _validate_judge_claims(_extract_json_object(cached["text"]))
                hit = True
            except Exception:
                claims_parsed = None

        if claims_parsed is None:
            jtext, claims_parsed = await groq_runner.call_judge_json(
                system_prompt=STRICT_JUDGE_SYSTEM_PROMPT,
                user_prompt=j_prompt,
                vignette_id=vid,
            )
            cache_put(
                jkey,
                {
                    "text": jtext,
                    "model": GROQ_MODEL_PRIMARY,
                    "temperature": 0.0,
                    "feature": "e3_guideline_faithfulness_judge_strict",
                    "vignette_id": vid,
                    "claims_count": len(claims_parsed),
                },
            )

        judge_done_cnt += 1
        if judge_done_cnt % 10 == 0 or judge_done_cnt == len(prepared_items):
            print(f"[E3 JUDGE] {judge_done_cnt}/{len(prepared_items)} judged ({vid}: {len(claims_parsed)} claims)", flush=True)
        return it, claims_parsed, hit

    judged_results = await asyncio.gather(*[_judge_prepared_item(it) for it in prepared_items])

    for it, claims_parsed, hit in judged_results:
        vid = it["vignette_id"]
        if hit:
            judge_cache_hits += 1

        item_counts: Counter = Counter()
        for cl in claims_parsed:
            lbl = cl["label"]
            dtypes = cl["added_detail_types"]
            label_counts[lbl] += 1
            item_counts[lbl] += 1
            if lbl == "NOT_ENTAILED":
                for dt in dtypes:
                    detail_type_counts[dt] += 1
            all_claims.append({
                "vignette_id": vid,
                "claim": cl["claim"],
                "label": lbl,
                "added_detail_types": dtypes,
                "full_context": it["full_context"],
            })

        c_tot = len(claims_parsed)
        c_ent = item_counts["ENTAILED"]
        c_not = item_counts["NOT_ENTAILED"]
        c_abs = item_counts["UNVERIFIABLE_ABSENCE"]
        c_ver = c_ent + c_not
        rows_out.append({
            "id": vid,
            "domain": it["domain"],
            "urgency_final": it["urgency_final"],
            "predicted_disease": it["predicted_disease"],
            "abstained": it["abstained"],
            "c_ret": it["c_ret"],
            "summary_source": it["summary_source"],
            "retrieved_count": it["retrieved_count"],
            "parent_block_count": it["parent_block_count"],
            "citation_ok": it["citation_ok"],
            "citation_total": it["citation_total"],
            "citation_accuracy": it["citation_accuracy"],
            "inline_citation_ok": it["inline_citation_ok"],
            "inline_citation_total": it["inline_citation_total"],
            "claims_total": c_tot,
            "claims_entailed": c_ent,
            "claims_not_entailed": c_not,
            "claims_unverifiable_absence": c_abs,
            "faithfulness_excl_absence": round(c_ent / c_ver, 4) if c_ver else None,
            "faithfulness_all": round(c_ent / c_tot, 4) if c_tot else None,
            "rag_ms": it["rag_ms"],
            "total_ms": it["total_ms"],
        })

    with (RESULTS_DIR / "e3_integrated_per_item.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_out[0].keys()))
        w.writeheader()
        w.writerows(rows_out)

    (RESULTS_DIR / "e3_timings_raw.json").write_text(json.dumps(timings_log, indent=2), encoding="utf-8")

    # Sample 30 claims for spotcheck & blind review
    rng = random.Random(42)
    spot_claims = rng.sample(all_claims, min(30, len(all_claims)))
    write_spotcheck_and_blind_review(spot_claims)

    total_claims = len(all_claims)
    entailed_count = label_counts["ENTAILED"]
    not_entailed_count = label_counts["NOT_ENTAILED"]
    unverifiable_absence_count = label_counts["UNVERIFIABLE_ABSENCE"]
    verifiable_total = entailed_count + not_entailed_count

    faith_metrics_payload = {
        "experiment": "E3_faithfulness",
        "status": "OK",
        "label_status": "LLM_JUDGE",
        "seed": 42,
        "temperature": 0.0,
        "corpus": "I_guide (360 chunks, 80 parent sections, 20 clinical guidelines)",
        "generator_model": os.environ.get("EVAL_GEMINI_MODEL", "gemini-3.1-flash-lite"),
        "judge_model": GROQ_MODEL_PRIMARY,
        "n_vignettes": len(rows_out),
        "n_claims": total_claims,
        "judge_cache_hits": judge_cache_hits,
        "metrics": {
            "entailed_rate_excl_absence": prop_metric(entailed_count, verifiable_total),
            "entailed_rate_all": prop_metric(entailed_count, total_claims),
            "not_entailed_rate_all": prop_metric(not_entailed_count, total_claims),
            "not_entailed_rate_excl_absence": prop_metric(not_entailed_count, verifiable_total),
            "unverifiable_absence_rate_all": prop_metric(unverifiable_absence_count, total_claims),
        },
        "counts": {
            "total_claims": total_claims,
            "entailed": entailed_count,
            "not_entailed": not_entailed_count,
            "unverifiable_absence": unverifiable_absence_count,
            "verifiable_excl_absence": verifiable_total,
            "abstained_vignettes": abstained_count,
            "llm_summary_vignettes": llm_summary_count,
            "fallback_summary_vignettes": fallback_summary_count,
            "guardrail_failed_vignettes": guardrail_failed_count,
        },
        "added_detail_type_counts": {k: int(detail_type_counts.get(k, 0)) for k in ALLOWED_DETAIL_TYPES},
        "notes": (
            "Strict cross-family judge (openai/gpt-oss-20b, temp=0.0) over 60 test vignettes run through "
            "GuardrailAgent -> run_triage_agent -> extract_cumulative_symptoms -> evaluate_deterministic_rules -> "
            "merge_assessment_decision -> RAGPipeline.query_clinical_guidelines(k=5, use_llm=True) against "
            "full untruncated parent_blocks + query_used + deterministic rule findings."
        ),
        "errors": [],
    }
    (RESULTS_DIR / "e3_faithfulness_metrics.json").write_text(
        json.dumps(faith_metrics_payload, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    entailed_excl = prop_metric(entailed_count, verifiable_total)
    return {
        "n_vignettes": len(rows_out),
        "abstained_count": abstained_count,
        "llm_summary_count": llm_summary_count,
        "fallback_summary_count": fallback_summary_count,
        "guardrail_failed_count": guardrail_failed_count,
        "citation_accuracy": prop_metric(citation_ok_count, citation_total),
        "inline_citation_accuracy": prop_metric(inline_ok_count, inline_total),
        "faithfulness": {**entailed_excl, "method": "llm_judge"},
        "faithfulness_all_claims": prop_metric(entailed_count, total_claims),
        "not_entailed_rate_all": prop_metric(not_entailed_count, total_claims),
        "not_entailed_rate_excl_absence": prop_metric(not_entailed_count, verifiable_total),
        "unverifiable_absence_rate_all": prop_metric(unverifiable_absence_count, total_claims),
        "claims_counts": faith_metrics_payload["counts"],
        "added_detail_type_counts": faith_metrics_payload["added_detail_type_counts"],
    }


async def run_e3_async() -> Dict[str, Any]:
    ensure_dirs()
    set_seed(42)
    cfg = load_config()
    seed = int(cfg.get("seed", 42))
    setup_eval_env(mode="llm_veto", temperature=0.0, timing=True)
    os.environ["EVAL_GEMINI_MODEL"] = "gemini-3.1-flash-lite"
    os.environ["HF_HOME"] = str(BACKEND_DIR / ".cache" / "sentence_transformers")

    # 1. Archive scheme-only results if not already archived
    archived = archive_scheme_baseline_if_needed()
    if archived:
        print(f"[E3] Archived {len(archived)} scheme-baseline files to {SCHEME_BASELINE_DIR}", flush=True)

    # 2. Load real 360-chunk clinical guidelines corpus (I_guide) & verify OOS absence
    guidelines = json.loads(CLINICAL_GUIDELINES_PATH.read_text(encoding="utf-8"))
    absent_check = verify_oos_absent_from_corpus(guidelines)
    vs, chunks_meta, corpus_stats = await build_eval_guidelines_store(guidelines)

    groq_runner = PacedGroqRunner(global_spacing_s=0.25, per_key_spacing_s=12.0)
    in_corpus_queries = await generate_chunk_queries(chunks_meta, groq_runner=groq_runner, seed=seed)

    oos_queries = [
        {"query_id": qid, "type": "oos_non_medical", "query": txt, "gold_chunk_id": None, "gold_parent_id": None}
        for qid, txt in OOS_NON_MEDICAL_QUERIES
    ] + [
        {"query_id": qid, "type": "oos_medical", "query": txt, "gold_chunk_id": None, "gold_parent_id": None}
        for qid, txt in OOS_MEDICAL_QUERIES
    ]
    all_queries = in_corpus_queries + oos_queries

    # Stratified 30/70 dev/test split -> 120 dev (108 in + 12 OOS) / 280 test (252 in + 28 OOS)
    rng = random.Random(seed)
    by_type: Dict[str, List[Dict[str, Any]]] = {}
    for q in all_queries:
        by_type.setdefault(q["type"], []).append(q)
    for _, q_list in by_type.items():
        q_copy = list(q_list)
        rng.shuffle(q_copy)
        n_dev = round(len(q_copy) * 0.30)
        for i, q in enumerate(q_copy):
            q["split"] = "dev" if i < n_dev else "test"

    dev_queries = [q for q in all_queries if q["split"] == "dev"]
    test_queries = [q for q in all_queries if q["split"] == "test"]
    print(
        f"[E3] Query split: total={len(all_queries)} | dev={len(dev_queries)} "
        f"(in={sum(1 for q in dev_queries if q['type'] == 'in_corpus')}, oos={sum(1 for q in dev_queries if q['type'] != 'in_corpus')}) | "
        f"test={len(test_queries)} (in={sum(1 for q in test_queries if q['type'] == 'in_corpus')}, oos={sum(1 for q in test_queries if q['type'] != 'in_corpus')})",
        flush=True,
    )

    # Pre-embed all queries once with SentenceTransformers (all-MiniLM-L6-v2, 384-d)
    from app.rag.embeddings import EmbeddingService
    import app.rag.pipeline as rag_pipeline

    q_embs_list = await EmbeddingService.get_embeddings([q["query"] for q in all_queries])
    q_embs = {q["query_id"]: emb for q, emb in zip(all_queries, q_embs_list)}

    # Warm production CrossEncoder singleton once before timed retrieval ablations
    ce_loaded = rag_pipeline._get_cross_encoder()
    if ce_loaded is None:
        raise RuntimeError("CrossEncoder failed to load; aborting E3 to avoid fallback bias.")

    per_query_rows: List[Dict[str, Any]] = []

    def run_config(
        cfg_name: str,
        q_subset: List[Dict[str, Any]],
        alpha: float = 0.6,
    ) -> Tuple[Dict[str, List[Tuple[str, float]]], Dict[str, float]]:
        ranked_map: Dict[str, List[Tuple[str, float]]] = {}
        lat_map: Dict[str, float] = {}
        for q in q_subset:
            qid = q["query_id"]
            emb = q_embs[qid]
            t0 = time.perf_counter()
            if cfg_name == "dense":
                res_items = [
                    (doc["metadata"]["chunk_id"], float(sc))
                    for _, doc, sc in _dense_search(vs, emb, k=20)
                ]
            elif cfg_name == "bm25":
                res_items = [
                    (doc["metadata"]["chunk_id"], float(sc))
                    for _, doc, sc in _bm25_search(vs, q["query"], k=20)
                ]
            elif cfg_name == "hybrid":
                res_items = [
                    (doc["metadata"]["chunk_id"], float(sc))
                    for _, doc, sc in _hybrid_search_no_fallback(vs, emb, q["query"], alpha=alpha, k=20)
                ]
            elif cfg_name == "hybrid_rerank":
                cands_raw = _hybrid_search_no_fallback(vs, emb, q["query"], alpha=alpha, k=20)
                cands_tuples = [(doc["text"], doc["metadata"], float(sc)) for _, doc, sc in cands_raw]
                # Match production pipeline.py: rerank top-12 with CrossEncoder, keep cands[12:] behind for R@20
                reranked_top12 = rag_pipeline._rerank_with_cross_encoder(q["query"], cands_tuples[:12], top_k=12)
                tail_8 = cands_tuples[12:]
                combined_20 = reranked_top12 + tail_8
                res_items = [(meta["chunk_id"], float(sc)) for _, meta, sc in combined_20]
            else:
                raise ValueError(cfg_name)
            dt_ms = (time.perf_counter() - t0) * 1000.0
            ranked_map[qid] = res_items
            lat_map[qid] = dt_ms
        return ranked_map, lat_map

    # 3. Ablations on TEST split (252 in-corpus evaluated; all 280 test logged in CSV)
    configs = ["dense", "bm25", "hybrid", "hybrid_rerank"]
    ablation_results: Dict[str, Any] = {}
    for cfg_name in configs:
        rmap, lmap = run_config(cfg_name, test_queries, alpha=0.6)
        ablation_results[cfg_name] = eval_retrieval_metrics(test_queries, rmap, lmap)
        for q in test_queries:
            qid = q["query_id"]
            ids = [cid for cid, _ in rmap[qid]]
            gold = q["gold_chunk_id"]
            rank = (ids.index(gold) + 1) if (gold and gold in ids) else None
            per_query_rows.append({
                "query_id": qid,
                "type": q["type"],
                "config": cfg_name,
                "rank_of_gold": rank if rank is not None else "",
                "retrieved_ids": "|".join(ids[:5]),
                "latency_ms": round(lmap[qid], 3),
                "split": q["split"],
            })

    with (RESULTS_DIR / "e3_per_query.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["query_id", "type", "config", "rank_of_gold", "retrieved_ids", "latency_ms", "split"])
        w.writeheader()
        w.writerows(per_query_rows)

    # 4. DEV sweeps: alpha in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0] & tau_abstain in [0.20, 0.70]
    sweep_rows: List[Dict[str, Any]] = []
    best_alpha = 0.6
    best_alpha_score = (-1.0, -1.0)
    for alpha in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]:
        rmap, lmap = run_config("hybrid", dev_queries, alpha=alpha)
        m = eval_retrieval_metrics(dev_queries, rmap, lmap)
        for metric_k in ("p5", "r5", "r20", "mrr", "ndcg5"):
            sweep_rows.append({"param": "alpha", "param_value": alpha, "split": "dev", "metric": metric_k, "metric_value": m[metric_k]})
        cand = (m["mrr"], m["ndcg5"])
        if cand > best_alpha_score:
            best_alpha_score = cand
            best_alpha = alpha

    def _compute_production_conf_and_top5(q_list: List[Dict[str, Any]], alpha: float) -> List[Tuple[Dict[str, Any], float, List[str]]]:
        out: List[Tuple[Dict[str, Any], float, List[str]]] = []
        for q in q_list:
            q_text = q["query"]
            q_emb = q_embs[q["query_id"]]
            raw_cands = vs.hybrid_search_with_signals(
                query_embedding=q_emb,
                query_text=q_text,
                k=20,
                alpha=alpha,
                exclude_patient_docs=True,
            )
            reranked_top5 = rag_pipeline._rerank_with_cross_encoder(q_text, raw_cands, top_k=5)
            c_ret, _ = rag_pipeline._compute_retrieval_confidence(
                reranked_top5,
                q_text,
                alpha=alpha,
                tau_abstain=0.30,
                clinical_mode=True,
            )
            top5_ids = [str(meta["chunk_id"]) for _, meta, _ in reranked_top5]
            out.append((q, float(c_ret), top5_ids))
        return out

    dev_confs = _compute_production_conf_and_top5(dev_queries, alpha=best_alpha)
    dev_in_n = sum(1 for q, _, _ in dev_confs if q["type"] == "in_corpus")
    dev_oos_n = sum(1 for q, _, _ in dev_confs if q["type"] != "in_corpus")

    best_tau = 0.30
    best_tau_acc = -1.0
    for step_idx in range(11):
        tau = round(0.20 + 0.05 * step_idx, 2)
        answered_in = 0
        correct_in_answered = 0
        oos_abstained = 0
        for q, conf, top5 in dev_confs:
            abstain = conf < tau
            if q["type"] == "in_corpus":
                if not abstain:
                    answered_in += 1
                    if q["gold_chunk_id"] in top5:
                        correct_in_answered += 1
            else:
                if abstain:
                    oos_abstained += 1
        cov = answered_in / dev_in_n if dev_in_n else 0.0
        in_acc = (correct_in_answered / answered_in) if answered_in else 0.0
        oos_rec = (oos_abstained / dev_oos_n) if dev_oos_n else 0.0
        overall_acc = (correct_in_answered + oos_abstained) / len(dev_confs)
        sweep_rows.append({"param": "tau_abstain", "param_value": tau, "split": "dev", "metric": "coverage_in_corpus", "metric_value": round(cov, 6)})
        sweep_rows.append({"param": "tau_abstain", "param_value": tau, "split": "dev", "metric": "answered_top5_accuracy", "metric_value": round(in_acc, 6)})
        sweep_rows.append({"param": "tau_abstain", "param_value": tau, "split": "dev", "metric": "oos_abstention_recall", "metric_value": round(oos_rec, 6)})
        sweep_rows.append({"param": "tau_abstain", "param_value": tau, "split": "dev", "metric": "overall_abstention_accuracy", "metric_value": round(overall_acc, 6)})
        if cov >= 0.50 and overall_acc > best_tau_acc:
            best_tau_acc = overall_acc
            best_tau = tau

    # Evaluate tuned (best_alpha, best_tau) once on TEST (280: 252 in + 28 OOS) in a single CrossEncoder pass
    test_rmap: Dict[str, List[Tuple[str, float]]] = {}
    test_lmap: Dict[str, float] = {}
    test_confs: List[Tuple[Dict[str, Any], float, List[str]]] = []
    for q in test_queries:
        qid = q["query_id"]
        q_text = q["query"]
        q_emb = q_embs[qid]
        t0 = time.perf_counter()
        raw_cands = vs.hybrid_search_with_signals(
            query_embedding=q_emb,
            query_text=q_text,
            k=20,
            alpha=best_alpha,
            exclude_patient_docs=True,
        )
        reranked_top12 = rag_pipeline._rerank_with_cross_encoder(q_text, raw_cands[:12], top_k=12)
        tail_8 = [(text, meta, float(sc)) for text, meta, sc, _, _ in raw_cands[12:]]
        combined_20 = reranked_top12 + tail_8
        dt_ms = (time.perf_counter() - t0) * 1000.0
        test_rmap[qid] = [(meta["chunk_id"], float(sc)) for _, meta, sc in combined_20]
        test_lmap[qid] = dt_ms

        reranked_top5 = reranked_top12[:5]
        c_ret, _ = rag_pipeline._compute_retrieval_confidence(
            reranked_top5,
            q_text,
            alpha=best_alpha,
            tau_abstain=0.30,
            clinical_mode=True,
        )
        top5_ids = [str(meta["chunk_id"]) for _, meta, _ in reranked_top5]
        test_confs.append((q, float(c_ret), top5_ids))

    tuned_test_retrieval = eval_retrieval_metrics(test_queries, test_rmap, test_lmap)
    test_answered_in = test_correct_in = test_oos_abs = 0
    test_in_n = sum(1 for q in test_queries if q["type"] == "in_corpus")
    test_oos_n = sum(1 for q in test_queries if q["type"] != "in_corpus")
    for q, conf, top5 in test_confs:
        abstain = conf < best_tau
        if q["type"] == "in_corpus":
            if not abstain:
                test_answered_in += 1
                if q["gold_chunk_id"] in top5:
                    test_correct_in += 1
        else:
            if abstain:
                test_oos_abs += 1

    test_cov = test_answered_in / test_in_n if test_in_n else 0.0
    test_in_acc = (test_correct_in / test_answered_in) if test_answered_in else 0.0
    test_oos_rec = (test_oos_abs / test_oos_n) if test_oos_n else 0.0
    test_overall_abs_acc = (test_correct_in + test_oos_abs) / len(test_queries)

    sweep_rows.append({"param": "tuned_test", "param_value": f"alpha={best_alpha},tau={best_tau}", "split": "test", "metric": "coverage_in_corpus", "metric_value": round(test_cov, 6)})
    sweep_rows.append({"param": "tuned_test", "param_value": f"alpha={best_alpha},tau={best_tau}", "split": "test", "metric": "answered_top5_accuracy", "metric_value": round(test_in_acc, 6)})
    sweep_rows.append({"param": "tuned_test", "param_value": f"alpha={best_alpha},tau={best_tau}", "split": "test", "metric": "oos_abstention_recall", "metric_value": round(test_oos_rec, 6)})
    sweep_rows.append({"param": "tuned_test", "param_value": f"alpha={best_alpha},tau={best_tau}", "split": "test", "metric": "overall_abstention_accuracy", "metric_value": round(test_overall_abs_acc, 6)})

    with (RESULTS_DIR / "e3_sweeps.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["param", "param_value", "split", "metric", "metric_value"])
        w.writeheader()
        w.writerows(sweep_rows)

    # 5. Integrated end-to-end clinical guideline RAG + strict judge on 60 test vignettes
    manifest = json.loads((RESULTS_DIR / "split_manifest.json").read_text(encoding="utf-8"))
    integrated = await run_integrated_e3(vs, manifest["test_ids"], groq_runner=groq_runner)

    ov_stats = {
        "four_gram_zero_count": sum(1 for q in in_corpus_queries if q["four_gram_overlap_count"] == 0),
        "four_gram_zero_pct": round(sum(1 for q in in_corpus_queries if q["four_gram_overlap_count"] == 0) / len(in_corpus_queries), 4),
        "mean_unigram_jaccard": round(statistics.mean(q["unigram_jaccard"] for q in in_corpus_queries), 4),
        "provider_counts": dict(Counter(q.get("generation_provider", "unknown") for q in in_corpus_queries)),
    }

    flat_metrics = {
        "best_alpha": {"value": best_alpha, "ci95": [None, None], "n": len(dev_queries)},
        "best_tau_abstain": {"value": best_tau, "ci95": [None, None], "n": len(dev_queries)},
        "tuned_test_coverage": prop_metric(test_answered_in, test_in_n),
        "tuned_test_answered_top5_acc": prop_metric(test_correct_in, test_answered_in),
        "tuned_test_oos_abstention_recall": prop_metric(test_oos_abs, test_oos_n),
        "tuned_test_overall_abstention_acc": prop_metric(test_correct_in + test_oos_abs, len(test_queries)),
        "integrated_citation_accuracy": integrated["citation_accuracy"],
        "integrated_inline_citation_accuracy": integrated["inline_citation_accuracy"],
        "integrated_faithfulness": integrated["faithfulness"],
        "integrated_faithfulness_all_claims": integrated["faithfulness_all_claims"],
    }

    write_metrics_json(
        "e3_metrics.json",
        experiment="E3",
        status="OK",
        label_status="GOLD",
        n=len(test_queries),
        split="test",
        metrics=flat_metrics,
        notes=(
            "Evaluated on full isolated 360-chunk I_guide clinical guideline corpus "
            "(20 guidelines, 80 parent sections, 360 child chunks in backend/clinical_guidelines.json "
            "and results/eval_guidelines_store.json) + 40 OOS queries (20 medical + 20 non-medical; "
            "120 dev / 280 test), plus 60 integrated test vignettes through RAGPipeline.query_clinical_guidelines "
            "and strict cross-family judge (openai/gpt-oss-20b, temp=0.0)."
        ),
        errors=[],
        extra={
            "corpus_stats": corpus_stats,
            "split_counts": {
                "total": len(all_queries),
                "dev_total": len(dev_queries),
                "dev_in_corpus": dev_in_n,
                "dev_oos": dev_oos_n,
                "test_total": len(test_queries),
                "test_in_corpus": test_in_n,
                "test_oos": test_oos_n,
            },
            "ablation_test": ablation_results,
            "tuned_test_retrieval": tuned_test_retrieval,
            "tuned_test_abstention": {
                "coverage": prop_metric(test_answered_in, test_in_n),
                "answered_top5_accuracy": prop_metric(test_correct_in, test_answered_in),
                "oos_abstention_recall": prop_metric(test_oos_abs, test_oos_n),
                "overall_abstention_accuracy": prop_metric(test_correct_in + test_oos_abs, len(test_queries)),
            },
            "best_alpha": best_alpha,
            "best_tau_abstain": best_tau,
            "integrated": integrated,
            "query_overlap_stats": ov_stats,
            "oos_absent_grep_counts": absent_check,
        },
    )

    print(
        f"[E3] Done: best_alpha={best_alpha}, best_tau={best_tau}, "
        f"hybrid_mrr={ablation_results['hybrid']['mrr']}, "
        f"rerank_mrr={ablation_results['hybrid_rerank']['mrr']}, "
        f"cit_acc={integrated['citation_accuracy']['value']}, "
        f"faith_excl_abs={integrated['faithfulness']['value']}",
        flush=True,
    )
    return ablation_results


def run_e3() -> Dict[str, Any]:
    return asyncio.run(run_e3_async())


if __name__ == "__main__":
    run_e3()
