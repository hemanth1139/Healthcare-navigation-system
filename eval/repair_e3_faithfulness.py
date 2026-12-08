"""
Repair E3 Faithfulness Evaluation (Parts A & B).

Part A / Reconstruction:
  Deterministically reconstructs all 60 integrated E3 vignette answers
  (`manifest["test_ids"][:60]`) against `results/eval_vector_store.json`,
  hooking `_generate_llm_response` (read-only wrapper) to capture the FULL
  untruncated generator context (`chunk_ids`, full chunk texts, `action_block`,
  `patient_info`, `criteria_text`, and `overall_exp` prefix) and the exact
  answer (`ai_response`) without modifying production files.

Part B / Cross-Family Strict Judge Audit:
  Uses Groq `openai/gpt-oss-20b` directly via `AsyncGroq(..., max_retries=0)`
  across all configured Groq keys with per-key rate spacing (~19.2s per key /
  ~4.8s global cadence, `asyncio.Semaphore(2)`, retry/backoff on transient
  errors, disk-cached under `results/llm_cache/` keyed by prompt hash + model +
  temp=0.0) to split each answer into atomic factual claims and label each
  strictly as:
    - `ENTAILED`
    - `NOT_ENTAILED` (with `added_detail_types`)
    - `UNVERIFIABLE_ABSENCE`
  Outputs:
    - `results/e3_faithfulness_claims_before.json`
    - `results/e3_faithfulness_part_b_raw.json`
    - `results/e3_faithfulness_spotcheck.csv`
    - `results/e3_faithfulness_review.md` (blind review sheet; zero judge labels)
"""

from __future__ import annotations

import argparse
import asyncio
import csv
import json
import os
import random
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from eval.common import (
    BACKEND_DIR,
    RESULTS_DIR,
    ensure_dirs,
    prop_metric,
    set_seed,
    setup_eval_env,
)

if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

os.environ.setdefault("HF_HOME", str(BACKEND_DIR / ".cache" / "sentence_transformers"))

ALLOWED_LABELS = {"ENTAILED", "NOT_ENTAILED", "UNVERIFIABLE_ABSENCE"}
ALLOWED_DETAIL_TYPES = ["numbers", "dates", "urls", "names", "rules", "other"]

DOMAIN_SCHEME_QUERY_MAP = {
    "cardiac": "Am I eligible for AB-PMJAY or CMCHIS cashless cardiac hospitalization cover?",
    "neurological": "Does CMCHIS or PM-JAY cover emergency stroke and neurology hospitalization?",
    "respiratory": "What coverage does AB-PMJAY provide for respiratory hospitalization and pneumonia?",
    "urological": "Does PM-JAY or CMCHIS cover urology procedures and kidney treatment?",
    "musculoskeletal": "Does Nammai Kaakkum 48 or CMCHIS cover orthopedic trauma and surgery?",
    "ent_airway": "Does AB-PMJAY cover ENT emergency airway treatment and hospitalization?",
    "gastrointestinal": "Does CMCHIS or PM-JAY cover general surgery and abdominal hospitalization?",
    "systemic": "What public health services are covered under National Health Mission (NHM)?",
}

# Vignettes whose original E3 run (e3_timings_raw.json) fell back to _get_mock_triage_response
ORIGINAL_MOCK_TRIAGE_IDS = {"V013", "V023", "V055", "V059", "V067", "V088"}

STRICT_JUDGE_SYSTEM_PROMPT = """You are a strict, independent clinical and healthcare-policy faithfulness verifier.
Your job is to decompose the ANSWER into concise atomic factual claims and judge EACH claim SOLELY against the provided FULL CONTEXT.

STRICT RULES:
1. Split the ANSWER into concise, self-contained atomic factual claims covering ALL substantive statements in the ANSWER (do not drop claims; omit purely decorative headings/formatting).
2. Label EACH claim as EXACTLY ONE OF:
   - "ENTAILED"
   - "NOT_ENTAILED"
   - "UNVERIFIABLE_ABSENCE"
3. ENTAILED rule:
   - Label "ENTAILED" ONLY if EVERY fact in the claim (numbers, amounts, percentages, dates, URLs, helplines, office/document names, eligibility rules, conditions, coverage status, exclusions, and recommendations) is explicitly stated in or directly implied by the provided FULL CONTEXT (Retrieved Document Excerpts, Verified Application & Website Record, Patient Details, or Rule-Based Result & Criteria Breakdown).
   - Do NOT use outside world knowledge or assume facts not present in the FULL CONTEXT, even if true in reality.
   - Note: "USER QUESTION" shows what the patient asked and is NOT official evidence of scheme coverage or rules (a claim merely referencing what the user asked about is grounded in USER QUESTION, but any claim about scheme coverage/rules must come from the official context blocks).
4. UNVERIFIABLE_ABSENCE rule:
   - Label "UNVERIFIABLE_ABSENCE" if the claim states that something is NOT mentioned, NOT covered/listed explicitly, NOT available, or NOT present in the provided records/excerpts (e.g., "The provided records do not contain information regarding PM-JAY", "Urology procedures are not specifically listed in the excerpts").
5. NOT_ENTAILED rule:
   - Label "NOT_ENTAILED" if ANY detail in the claim goes beyond, contradicts, exaggerates, or adds information not present in the provided FULL CONTEXT (for example, asserting a patient meets an income ceiling when the ceiling is not in FULL CONTEXT, or adding extra documents, portals, helplines, time limits, or rules absent from FULL CONTEXT).
   - For EVERY "NOT_ENTAILED" claim, populate "added_detail_types" with one or more categories from:
     ["numbers", "dates", "urls", "names", "rules", "other"].
   - For "ENTAILED" and "UNVERIFIABLE_ABSENCE" claims, set "added_detail_types" to [].

OUTPUT FORMAT:
Return ONLY valid JSON with no markdown prose outside JSON:
{
  "claims": [
    {
      "claim": "Concise atomic factual claim",
      "label": "ENTAILED" | "NOT_ENTAILED" | "UNVERIFIABLE_ABSENCE",
      "added_detail_types": []
    }
  ]
}"""


def _build_action_block(scheme_details: Optional[Dict[str, Any]]) -> str:
    if not scheme_details:
        return ""
    steps_str = "\n".join(
        f"  {idx + 1}. {step}"
        for idx, step in enumerate(scheme_details.get("how_to_apply_steps") or [])
    )
    docs_str = ", ".join(scheme_details.get("required_documents") or []) or "See official guidelines"
    return (
        "VERIFIED APPLICATION & WEBSITE RECORD\n"
        f"- Official Website: {scheme_details.get('official_url') or 'Not specified'}\n"
        f"- Application Portal: {scheme_details.get('portal_url') or 'Not specified'}\n"
        f"- Guidelines URL: {scheme_details.get('guidelines_url') or 'Not specified'}\n"
        f"- Application Mode: {scheme_details.get('application_mode') or 'Not specified'}\n"
        f"- Where to Apply: {scheme_details.get('where_to_apply') or 'Not specified'}\n"
        f"- Required Documents: {docs_str}\n"
        f"- Helpline: {scheme_details.get('helpline') or 'Not specified'}\n"
        + (f"- Application Steps:\n{steps_str}" if steps_str else "")
    ).strip()


def _build_patient_info(patient_context: Optional[Dict[str, Any]]) -> str:
    if not patient_context:
        return ""
    patient_fields = [
        ("age", "Age"),
        ("state", "State"),
        ("annual_income", "Annual income"),
        ("gender", "Gender"),
        ("employment_status", "Employment status"),
        ("disability_status", "Disability status"),
        ("pregnancy_status", "Pregnancy status"),
    ]
    lines = ["PATIENT DETAILS"]
    for key, label in patient_fields:
        val = patient_context.get(key)
        lines.append(f"- {label}: {val if val not in (None, '') else 'not provided'}")
    return "\n".join(lines)


def _build_criteria_text(criteria_breakdown: Optional[List[Dict[str, Any]]]) -> str:
    criteria_lines = []
    for criterion in criteria_breakdown or []:
        if not criterion.get("required", True) or criterion.get("criterion_result") == "NOT_REQUIRED":
            continue
        result = criterion.get("criterion_result", "UNKNOWN")
        patient_value = criterion.get("patient_value")
        patient_value = "not provided" if patient_value in (None, "") else str(patient_value)
        criteria_lines.append(
            f"- Result: {result}; criterion: {criterion.get('criterion_name', 'Unspecified criterion')}; "
            f"requirement: {criterion.get('required_value') or criterion.get('explanation') or 'Not specified in the rule breakdown'}; "
            f"patient detail: {patient_value}; rule explanation: {criterion.get('explanation') or 'Not provided'}"
        )
    return "\n".join(criteria_lines) if criteria_lines else "No applicable criteria were provided in the rule breakdown."


def format_full_context(
    *,
    query_text: str,
    retrieved_chunks_meta: List[Dict[str, Any]],
    generator_chunks: List[str],
    action_block: str,
    patient_info: str,
    query_type: str,
    scheme_name: str,
    rule_status: Optional[str],
    match_percentage: Optional[int],
    criteria_text: str,
    overall_exp_prefix: str,
) -> str:
    parts: List[str] = []
    parts.append(f"USER QUESTION (patient input; not scheme evidence):\n{query_text}")

    chunk_lines = [f"RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR {scheme_name} (top {len(generator_chunks[:5])}):"]
    for idx, text in enumerate(generator_chunks[:5]):
        meta = retrieved_chunks_meta[idx] if idx < len(retrieved_chunks_meta) else {}
        cid = meta.get("chunk_id") or f"chk_{idx + 1}"
        sname = meta.get("scheme_name") or scheme_name
        chunk_lines.append(f"{idx + 1}. [{cid}] ({sname}): {str(text).strip()}")
    parts.append("\n".join(chunk_lines))

    if action_block:
        parts.append(action_block)
    if patient_info:
        parts.append(patient_info)

    if query_type == "PERSONAL_ELIGIBILITY" and rule_status is not None and match_percentage is not None:
        rule_lines = [
            "RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic rules)",
            f"- Scheme: {scheme_name}",
            f"- Eligibility status: {rule_status}",
            f"- Criteria match: {match_percentage}%",
            f"- Deterministic summary prefix: {overall_exp_prefix}",
            "CRITERIA BREAKDOWN:",
            criteria_text,
        ]
        parts.append("\n".join(rule_lines))
    else:
        parts.append(f"RULE-BASED RESULT & CRITERIA BREAKDOWN:\nNone supplied to generator (query_type={query_type}).")

    return "\n\n".join(parts)


async def reconstruct_60_items() -> List[Dict[str, Any]]:
    """
    Option A deterministic replay of all 60 baseline E3 integrated answers
    using `results/llm_cache/` (`EVAL_GEMINI_MODEL=gemini-3.5-flash-lite`)
    with read-only in-memory wrappers so zero production files are modified.
    """
    setup_eval_env(mode="llm_veto", temperature=0.0, timing=True)
    os.environ["EVAL_GEMINI_MODEL"] = "gemini-3.5-flash-lite"

    from app.agents.triage_agent import _get_mock_triage_response, run_triage_agent
    from app.core.cache import rag_cache
    from app.core.eval_hooks import pop_timings, pop_token_events
    import app.core.llm as llm_mod
    from app.ml.rule_based_predictor import extract_cumulative_symptoms
    import app.rag.pipeline as rag_pipeline
    import app.rag.scheme_rules as scheme_rules
    from app.rag.vectorstore import VectorStore
    from app.services.clinical_safety import evaluate_deterministic_rules, merge_assessment_decision

    manifest = json.loads((RESULTS_DIR / "split_manifest.json").read_text(encoding="utf-8"))
    selected_ids = manifest["test_ids"][:60]
    draft_items = {
        json.loads(line)["id"]: json.loads(line)
        for line in (BACKEND_DIR.parent / "data" / "vignettes" / "vignettes_draft.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    }
    before_csv_path = RESULTS_DIR / "e3_faithfulness_before" / "e3_integrated_per_item.csv"
    before_rows = {
        r["id"]: r
        for r in csv.DictReader(before_csv_path.open("r", encoding="utf-8"))
    }

    vs = VectorStore(store_path=str(RESULTS_DIR / "eval_vector_store.json"))

    orig_vs = rag_pipeline._vector_store
    orig_gen = rag_pipeline._generate_llm_response
    orig_analyze = scheme_rules.analyze_scheme
    orig_invoke_groq_model = llm_mod._invoke_groq_model

    # In-memory pre-E4 replay wrapper for scheme_C01 ("SECC 2011" -> 2011.0 as in HEAD)
    # so V023/V056/V076 hit their original cached PERSONAL_ELIGIBILITY generations without editing scheme_rules.py.
    def _replay_pre_e4_analyze(scheme: Dict[str, Any]) -> Dict[str, Any]:
        res = orig_analyze(scheme)
        if res.get("scheme_id") == "scheme_C01" and res.get("income_ceiling") is None:
            res["income_ceiling"] = 2011.0
        return res

    async def _no_live_groq(*args, **kwargs):
        raise RuntimeError("Reconstruction phase: live Groq disabled for deterministic replay")

    captured_gen: Dict[str, Any] = {}

    async def _hooked_generate_llm_response(**kwargs) -> Optional[str]:
        pop_token_events()
        res_text = await orig_gen(**kwargs)
        tok_events = pop_token_events()
        cache_hit = any(bool(ev.get("cached")) for ev in tok_events if str(ev.get("feature", "")).startswith("rag_"))
        captured_gen.clear()
        captured_gen.update({
            "kwargs": kwargs,
            "llm_text": res_text or "",
            "cache_hit": cache_hit,
            "token_events": tok_events,
        })
        return res_text

    rag_pipeline._vector_store = vs
    rag_pipeline._generate_llm_response = _hooked_generate_llm_response
    scheme_rules.analyze_scheme = _replay_pre_e4_analyze
    llm_mod._invoke_groq_model = _no_live_groq

    reconstructed: List[Dict[str, Any]] = []
    try:
        for vid in selected_ids:
            item = draft_items[vid]
            pop_timings()
            pop_token_events()
            rag_cache.clear()
            captured_gen.clear()

            history = [{"sender": "user", "content": t} for t in item["turns"]]
            if vid in ORIGINAL_MOCK_TRIAGE_IDS:
                triage_res = _get_mock_triage_response(history)
                triage_source = "mock_triage_replay"
            else:
                triage_res = await run_triage_agent(history)
                triage_source = "cached_groq_triage"

            cum = extract_cumulative_symptoms(history, llm_symptoms=triage_res.get("symptoms"))
            rule_ass = evaluate_deterministic_rules(cum["all_symptoms"], cum)
            decision = merge_assessment_decision(rule_ass, triage_res.get("is_emergency"), triage_res.get("severity"))

            base_q = DOMAIN_SCHEME_QUERY_MAP.get(
                item["domain"],
                "What government healthcare schemes cover hospitalization in Tamil Nadu?",
            )
            scheme_q = f"{base_q} (Symptoms: {', '.join(cum['formatted_symptoms'][:3])}; Urgency: {decision['urgency_tier']})"
            p_ctx = {"state": "Tamil Nadu", "age": 45, "annual_income": 90000}

            rag_res = await rag_pipeline.RAGPipeline.query(query_text=scheme_q, patient_context=p_ctx, k=5)
            ai_response = str(rag_res.get("ai_response") or "")
            er = rag_res.get("eligibility_result") or {}
            sid = er.get("scheme_id")
            rag_chunks = rag_res.get("retrieved_chunks") or []

            if not captured_gen:
                raise RuntimeError(f"Expected _generate_llm_response call for {vid}, got none (status={er.get('overall_status')}, istate={er.get('interview_state')})")

            gkw = captured_gen["kwargs"]
            llm_text = captured_gen["llm_text"]
            cache_hit = bool(captured_gen["cache_hit"])

            # Verify alignment with archived before table
            b_row = before_rows.get(vid, {})
            if b_row:
                assert sid == b_row["scheme_id"], f"{vid} scheme mismatch: {sid} != {b_row['scheme_id']}"
                assert decision["urgency_tier"] == b_row["urgency_final"], f"{vid} urgency mismatch: {decision['urgency_tier']} != {b_row['urgency_final']}"

            # Extract deterministic prefix if PERSONAL_ELIGIBILITY prepended overall_exp before llm_text
            overall_exp_prefix = ""
            if gkw.get("query_type") == "PERSONAL_ELIGIBILITY" and llm_text and llm_text in ai_response:
                idx = ai_response.find(llm_text)
                overall_exp_prefix = ai_response[:idx].strip()

            action_block = _build_action_block(gkw.get("scheme_details"))
            patient_info = _build_patient_info(gkw.get("patient_context"))
            criteria_text = _build_criteria_text(gkw.get("criteria_breakdown"))
            generator_chunks = list(gkw.get("retrieved_chunks") or [])

            full_context = format_full_context(
                query_text=str(gkw.get("query_text") or scheme_q),
                retrieved_chunks_meta=rag_chunks,
                generator_chunks=generator_chunks,
                action_block=action_block,
                patient_info=patient_info,
                query_type=str(gkw.get("query_type") or ""),
                scheme_name=str(gkw.get("scheme_name") or ""),
                rule_status=gkw.get("rule_status"),
                match_percentage=gkw.get("match_percentage"),
                criteria_text=criteria_text,
                overall_exp_prefix=overall_exp_prefix,
            )

            reconstructed.append({
                "vignette_id": vid,
                "domain": item["domain"],
                "urgency_final": decision["urgency_tier"],
                "triage_source": triage_source,
                "scheme_id": sid,
                "scheme_name": gkw.get("scheme_name"),
                "query_type": gkw.get("query_type"),
                "scheme_query": scheme_q,
                "cache_hit": cache_hit,
                "chunk_ids": [str(c.get("chunk_id") or "") for c in rag_chunks[:5]],
                "retrieved_chunks": rag_chunks[:5],
                "action_block": action_block,
                "patient_info": patient_info,
                "criteria_text": criteria_text,
                "overall_exp_prefix": overall_exp_prefix,
                "full_context": full_context,
                "ai_response": ai_response,
            })
    finally:
        rag_pipeline._vector_store = orig_vs
        rag_pipeline._generate_llm_response = orig_gen
        scheme_rules.analyze_scheme = orig_analyze
        llm_mod._invoke_groq_model = orig_invoke_groq_model

    return reconstructed


def _extract_json_object(raw_text: str) -> Dict[str, Any]:
    cleaned = (raw_text or "").strip()
    if "```json" in cleaned:
        cleaned = cleaned.split("```json", 1)[1].split("```", 1)[0].strip()
    elif "```" in cleaned:
        cleaned = cleaned.split("```", 1)[1].split("```", 1)[0].strip()
    try:
        obj = json.loads(cleaned)
        if isinstance(obj, dict):
            return obj
    except Exception:
        pass
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start != -1 and end > start:
        obj = json.loads(cleaned[start : end + 1])
        if isinstance(obj, dict):
            return obj
    raise ValueError("Failed to parse JSON object from judge output")


def _validate_judge_claims(obj: Dict[str, Any]) -> List[Dict[str, Any]]:
    claims = obj.get("claims")
    if not isinstance(claims, list) or len(claims) == 0:
        raise ValueError("Judge JSON missing non-empty 'claims' list")
    validated: List[Dict[str, Any]] = []
    for cl in claims:
        if not isinstance(cl, dict):
            raise ValueError("Claim entry is not an object")
        norm_cl = {str(k).strip().rstrip(":"): v for k, v in cl.items()}
        text = str(norm_cl.get("claim") or "").strip()
        label = str(norm_cl.get("label") or "").strip().upper()
        if not text:
            raise ValueError("Empty claim text")
        if label not in ALLOWED_LABELS:
            raise ValueError(f"Invalid label: {label!r}")
        raw_types = norm_cl.get("added_detail_types") or []
        if not isinstance(raw_types, list):
            raw_types = [str(raw_types)]
        norm_types: List[str] = []
        for dt in raw_types:
            dt_l = str(dt).strip().lower()
            if dt_l in ALLOWED_DETAIL_TYPES and dt_l not in norm_types:
                norm_types.append(dt_l)
            elif dt_l and dt_l not in ALLOWED_DETAIL_TYPES and "other" not in norm_types:
                norm_types.append("other")
        if label == "NOT_ENTAILED" and not norm_types:
            norm_types = ["other"]
        if label != "NOT_ENTAILED":
            norm_types = []
        validated.append({
            "claim": text,
            "label": label,
            "added_detail_types": norm_types,
        })
    return validated


async def judge_all_items(items: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], int]:
    from groq import AsyncGroq
    from app.core.eval_hooks import cache_get, cache_put, prompt_cache_key
    import app.core.llm as llm_mod

    judge_model = "openai/gpt-oss-20b"
    api_keys = llm_mod._get_groq_api_keys()
    if not api_keys:
        raise RuntimeError("No Groq API keys configured for judge_all_items.")

    os.environ["EVAL_GROQ_ROUND_ROBIN"] = "1"
    os.environ["EVAL_LLM_TEMPERATURE"] = "0.0"

    n_keys = len(api_keys)
    per_key_spacing = 26.0
    global_spacing = 6.0

    sem = asyncio.Semaphore(2)
    key_locks: Dict[str, asyncio.Lock] = {}
    rate_lock = asyncio.Lock()
    key_ready_ts = [0.0] * n_keys
    global_ready_ts = 0.0
    rr_idx = 0

    def _parse_wait_seconds(err_text: str, attempt: int) -> Tuple[float, bool]:
        low = err_text.lower()
        is_tpd = "tokens per day" in low or "(tpd)" in low
        is_rate = ("429" in low) or ("rate_limit" in low) or ("rate limit" in low) or ("tokens per minute" in low) or is_tpd
        m = re.search(r"try again in\s+(?:(\d+)h)?(?:(\d+)m)?(\d+(?:\.\d+)?)s", low)
        if m and is_rate:
            hrs = float(m.group(1) or 0.0)
            mins = float(m.group(2) or 0.0)
            secs = float(m.group(3) or 0.0)
            total_s = hrs * 3600.0 + mins * 60.0 + secs + 3.0
            if is_tpd:
                return max(60.0, total_s), True
            return min(65.0, max(5.0, total_s)), False
        if is_tpd:
            return 1800.0, True
        if is_rate:
            return 28.0, False
        return min(20.0, 3.0 * (attempt + 1)), False

    async def _acquire_key_slot() -> Tuple[int, str]:
        nonlocal rr_idx, global_ready_ts
        loop = asyncio.get_running_loop()
        while True:
            async with rate_lock:
                now = loop.time()
                best_idx = min(
                    range(n_keys),
                    key=lambda idx: (key_ready_ts[idx], (idx - rr_idx) % n_keys),
                )
                min_key_wait = key_ready_ts[best_idx] - now
                if min_key_wait > 180.0:
                    raise RuntimeError(
                        f"ALL_GROQ_KEYS_TPD_EXHAUSTED: earliest key (slot {best_idx + 1}) resets in {min_key_wait:.0f}s."
                    )
                target_ts = max(now, global_ready_ts, key_ready_ts[best_idx])
                wait = target_ts - now
                if wait <= 0.01:
                    rr_idx = (best_idx + 1) % n_keys
                    key_ready_ts[best_idx] = now + per_key_spacing
                    global_ready_ts = now + global_spacing
                    return best_idx, api_keys[best_idx]
            await asyncio.sleep(min(wait, 2.0))

    async def _judge_one(item: Dict[str, Any]) -> Tuple[Dict[str, Any], bool]:
        vid = item["vignette_id"]
        j_prompt = f"FULL CONTEXT:\n{item['full_context']}\n\nANSWER:\n{item['ai_response']}"
        jkey = prompt_cache_key(
            model=judge_model,
            temperature=0.0,
            prompt=STRICT_JUDGE_SYSTEM_PROMPT + "\n" + j_prompt,
            feature="e3_faithfulness_judge_strict",
        )
        klock = key_locks.setdefault(jkey, asyncio.Lock())
        async with klock:
            cached = cache_get(jkey)
            if cached and cached.get("text"):
                try:
                    parsed = _validate_judge_claims(_extract_json_object(cached["text"]))
                    return {"item": item, "claims": parsed, "judge_cache_hit": True}, True
                except Exception:
                    pass

            last_err: Optional[Exception] = None
            async with sem:
                for attempt in range(24):
                    slot_idx, active_key = await _acquire_key_slot()
                    client = AsyncGroq(api_key=active_key, max_retries=0, timeout=45.0)
                    try:
                        resp = await asyncio.wait_for(
                            client.chat.completions.create(
                                model=judge_model,
                                messages=[
                                    {"role": "system", "content": STRICT_JUDGE_SYSTEM_PROMPT},
                                    {"role": "user", "content": j_prompt},
                                ],
                                temperature=0.0,
                                max_completion_tokens=4096,
                                reasoning_effort="low",
                                response_format={"type": "json_object"},
                            ),
                            timeout=45.0,
                        )
                        choice = resp.choices[0] if (resp and resp.choices) else None
                        finish_reason = getattr(choice, "finish_reason", None)
                        if finish_reason != "stop":
                            raise ValueError(f"Incomplete judge completion: finish_reason={finish_reason!r}")
                        jtext = ((choice.message.content if choice and choice.message else "") or "").strip()
                        if not jtext:
                            raise ValueError("Empty response content from Groq")
                        parsed = _validate_judge_claims(_extract_json_object(jtext))
                        cache_put(
                            jkey,
                            {
                                "text": jtext,
                                "model": judge_model,
                                "temperature": 0.0,
                                "feature": "e3_faithfulness_judge_strict",
                                "vignette_id": vid,
                                "claims_count": len(parsed),
                            },
                        )
                        print(f"[JUDGE] {vid}: {len(parsed)} claims (key_slot={slot_idx + 1}, {judge_model})")
                        return {"item": item, "claims": parsed, "judge_cache_hit": False}, False
                    except Exception as exc:
                        last_err = exc
                        wait_s, is_tpd = _parse_wait_seconds(str(exc), attempt)
                        async with rate_lock:
                            now = asyncio.get_running_loop().time()
                            key_ready_ts[slot_idx] = max(key_ready_ts[slot_idx], now + wait_s)
                        tag = "TPD_SIDELINE" if is_tpd else "RETRY"
                        print(f"[JUDGE {tag}] {vid} slot={slot_idx + 1} attempt={attempt + 1} wait={wait_s:.1f}s err={type(exc).__name__}: {str(exc)[:200]}")
                    finally:
                        await client.close()

            raise RuntimeError(f"Judge failed for {vid} after retries: {last_err}")

    results_pairs = await asyncio.gather(*[_judge_one(it) for it in items])
    judged = [pair[0] for pair in results_pairs]
    judge_cache_hits = sum(1 for _, hit in results_pairs if hit)
    return judged, judge_cache_hits


def _token_jaccard(a: str, b: str) -> float:
    sa = set(re.findall(r"[a-z0-9]+", a.lower()))
    sb = set(re.findall(r"[a-z0-9]+", b.lower()))
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def select_spotcheck_claims(all_claims: List[Dict[str, Any]], seed: int = 42) -> Tuple[List[Dict[str, Any]], str]:
    before_spot_path = RESULTS_DIR / "e3_faithfulness_before" / "e3_faithfulness_spotcheck.csv"
    if before_spot_path.exists():
        before_rows = list(csv.DictReader(before_spot_path.open("r", encoding="utf-8")))
        by_vid: Dict[str, List[Dict[str, Any]]] = {}
        for cl in all_claims:
            by_vid.setdefault(cl["vignette_id"], []).append(cl)

        used_ids = set()
        matched: List[Dict[str, Any]] = []
        ok = True
        for row in before_rows:
            vid = row["vignette_id"]
            old_claim = row["claim"]
            candidates = [c for c in by_vid.get(vid, []) if c["global_claim_id"] not in used_ids]
            if not candidates:
                ok = False
                break
            best = max(candidates, key=lambda c: (_token_jaccard(old_claim, c["claim"]), -c["claim_index_in_item"]))
            used_ids.add(best["global_claim_id"])
            matched.append(best)

        if ok and len(matched) == len(before_rows):
            return matched, "matched_vignette_slots_from_before_spotcheck_via_max_token_jaccard"

    rng = random.Random(seed)
    sampled = rng.sample(all_claims, min(30, len(all_claims)))
    return sampled, f"resampled_uniform_seed_{seed}"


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
        "# E3 Faithfulness Blind Human Review Sheet",
        "",
        "Instructions: For each of the 30 atomic claims below, judge strictly whether the claim is entailed by the",
        "full generator context shown beneath it (retrieved chunks with chunk_ids, verified application/website record,",
        "patient details, and rule-based result/criteria breakdown when present). Fill `human_label:` with one of:",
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

    # Hard verification: zero judge verdict markers or suggested labels anywhere in review_text
    assert "llm_judge_label" not in review_text
    assert "added_detail_types" not in review_text
    # Ensure no claim section contains a prefilled human_label
    for line in md_lines:
        if line.startswith("human_label:"):
            assert line == "human_label: ", f"Unexpected non-blank human_label line: {line!r}"

    review_path.write_text(review_text, encoding="utf-8")


async def run_ab() -> Dict[str, Any]:
    ensure_dirs()
    set_seed(42)

    reconstructed = await reconstruct_60_items()
    cache_hits = sum(1 for r in reconstructed if r["cache_hit"])
    regenerated = len(reconstructed) - cache_hits
    print(f"[RECONSTRUCT] n={len(reconstructed)}, cache_hits={cache_hits}, regenerated={regenerated}")

    judged, judge_cache_hits = await judge_all_items(reconstructed)

    all_claims: List[Dict[str, Any]] = []
    per_item_summaries: List[Dict[str, Any]] = []
    label_counts: Counter = Counter()
    detail_type_counts: Counter = Counter({k: 0 for k in ALLOWED_DETAIL_TYPES})
    global_idx = 0

    for j in judged:
        it = j["item"]
        claims = j["claims"]
        item_counts = Counter()
        item_claims_out = []
        for local_idx, cl in enumerate(claims, 1):
            global_idx += 1
            lbl = cl["label"]
            dtypes = cl["added_detail_types"]
            label_counts[lbl] += 1
            item_counts[lbl] += 1
            if lbl == "NOT_ENTAILED":
                for dt in dtypes:
                    detail_type_counts[dt] += 1
            rec = {
                "global_claim_id": f"C{global_idx:04d}",
                "claim_index_in_item": local_idx,
                "vignette_id": it["vignette_id"],
                "domain": it["domain"],
                "scheme_id": it["scheme_id"],
                "query_type": it["query_type"],
                "claim": cl["claim"],
                "label": lbl,
                "added_detail_types": dtypes,
                "full_context": it["full_context"],
            }
            all_claims.append(rec)
            item_claims_out.append({
                "global_claim_id": rec["global_claim_id"],
                "claim_index_in_item": local_idx,
                "claim": cl["claim"],
                "label": lbl,
                "added_detail_types": dtypes,
            })

        per_item_summaries.append({
            "vignette_id": it["vignette_id"],
            "domain": it["domain"],
            "urgency_final": it["urgency_final"],
            "triage_source": it["triage_source"],
            "scheme_id": it["scheme_id"],
            "scheme_name": it["scheme_name"],
            "query_type": it["query_type"],
            "scheme_query": it["scheme_query"],
            "cache_hit": it["cache_hit"],
            "judge_cache_hit": j["judge_cache_hit"],
            "chunk_ids": it["chunk_ids"],
            "retrieved_chunks": it["retrieved_chunks"],
            "action_block": it["action_block"],
            "patient_info": it["patient_info"],
            "criteria_text": it["criteria_text"],
            "overall_exp_prefix": it["overall_exp_prefix"],
            "full_context": it["full_context"],
            "ai_response": it["ai_response"],
            "claims_total": len(claims),
            "entailed_count": item_counts["ENTAILED"],
            "not_entailed_count": item_counts["NOT_ENTAILED"],
            "unverifiable_absence_count": item_counts["UNVERIFIABLE_ABSENCE"],
            "claims": item_claims_out,
        })

    total_claims = len(all_claims)
    entailed_count = label_counts["ENTAILED"]
    not_entailed_count = label_counts["NOT_ENTAILED"]
    unverifiable_absence_count = label_counts["UNVERIFIABLE_ABSENCE"]
    verifiable_total = entailed_count + not_entailed_count

    claims_before_path = RESULTS_DIR / "e3_faithfulness_claims_before.json"
    claims_before_payload = {
        "mode": "ab",
        "seed": 42,
        "temperature": 0.0,
        "generator_model_replay": "gemini-3.5-flash-lite",
        "judge_model": "openai/gpt-oss-20b",
        "n_vignettes": len(per_item_summaries),
        "cache_hits": cache_hits,
        "regenerated_count": regenerated,
        "judge_cache_hits": judge_cache_hits,
        "replay_notes": [
            "Option A exact-replay approved: EVAL_GEMINI_MODEL=gemini-3.5-flash-lite matching eval/run_e3.py line 164 so all 60 original answers hit results/llm_cache/.",
            "In-memory replay wrapper mapped scheme_C01 income_ceiling=2011.0 (pre-E4 HEAD SECC 2011 behavior) for V023/V056/V076 without modifying backend/app/rag/scheme_rules.py.",
            "V013, V023, V055, V059, V067, V088 replayed via deterministic _get_mock_triage_response matching original E3 e3_timings_raw.json (including V088=NON_URGENT in e3_integrated_per_item.csv).",
        ],
        "items": per_item_summaries,
    }
    claims_before_path.write_text(json.dumps(claims_before_payload, indent=2, ensure_ascii=False), encoding="utf-8")

    spot_claims, spot_method = select_spotcheck_claims(all_claims, seed=42)
    write_spotcheck_and_blind_review(spot_claims)

    part_b_raw = {
        "mode": "ab",
        "seed": 42,
        "temperature": 0.0,
        "generator_model_replay": "gemini-3.5-flash-lite",
        "judge_model": "openai/gpt-oss-20b",
        "n_vignettes": len(per_item_summaries),
        "cache_hits": cache_hits,
        "regenerated_count": regenerated,
        "judge_cache_hits": judge_cache_hits,
        "total_claims": total_claims,
        "entailed_count": entailed_count,
        "not_entailed_count": not_entailed_count,
        "unverifiable_absence_count": unverifiable_absence_count,
        "verifiable_claims_excl_absence": verifiable_total,
        "entailed_rate_excl_absence": prop_metric(entailed_count, verifiable_total),
        "not_entailed_rate_all": prop_metric(not_entailed_count, total_claims),
        "not_entailed_rate_excl_absence": prop_metric(not_entailed_count, verifiable_total),
        "added_detail_type_counts": {k: int(detail_type_counts.get(k, 0)) for k in ALLOWED_DETAIL_TYPES},
        "spotcheck_n": len(spot_claims),
        "spotcheck_selection_method": spot_method,
        "replay_notes": claims_before_payload["replay_notes"],
    }
    part_b_path = RESULTS_DIR / "e3_faithfulness_part_b_raw.json"
    part_b_path.write_text(json.dumps(part_b_raw, indent=2, ensure_ascii=False), encoding="utf-8")

    print(json.dumps({k: v for k, v in part_b_raw.items() if k != "replay_notes"}, indent=2))
    return part_b_raw


def main() -> None:
    parser = argparse.ArgumentParser(description="Repair E3 faithfulness evaluation.")
    parser.add_argument("--mode", choices=["ab"], required=True, help="Execution mode (ab: reconstruct + strict cross-family judge).")
    args = parser.parse_args()
    if args.mode == "ab":
        asyncio.run(run_ab())


if __name__ == "__main__":
    main()
