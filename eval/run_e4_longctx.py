"""
E4 long-context baseline: same 800 boundary profiles (seed=123) as e4_after,
but the LLM receives ALL policy chunks for the scheme (no retrieval top-k).

Complements the RAG-policy arm (top-5 retrieved chunks, gemini-3.1-flash-lite)
by testing whether retrieval truncation, rather than policy ambiguity, bounds
LLM eligibility accuracy.
"""

from __future__ import annotations

import asyncio
import csv
import json
import os
import re
from pathlib import Path
from typing import Any, Dict, List

from eval.common import (
    RESULTS_DIR,
    ensure_dirs,
    load_config,
    prop_metric,
    setup_eval_env,
    write_metrics_json,
)
from eval.run_e4 import VALID_STATUSES, generate_boundary_profiles
from eval.scheme_oracle import evaluate_profile_oracle, load_schemes_raw

REPO_ROOT = Path(__file__).resolve().parent.parent
VECTOR_STORE = REPO_ROOT / "backend" / "app" / "rag" / "vector_store" / "vector_store.json"
OUT_SUBDIR = "e4_longctx"


def load_scheme_policy_texts() -> Dict[str, str]:
    chunks = json.loads(VECTOR_STORE.read_text(encoding="utf-8"))
    by_scheme: Dict[str, List[tuple[int, str]]] = {}
    for e in chunks:
        meta = e.get("metadata") or {}
        sid = meta.get("scheme_id") if isinstance(meta, dict) else None
        if not sid:
            m = re.search(r"scheme_[A-Z0-9]+", str(e.get("text", ""))[:200])
            sid = m.group(0) if m else None
        if not sid:
            continue
        idx = int(meta.get("chunk_index", 0)) if isinstance(meta, dict) else 0
        by_scheme.setdefault(sid, []).append((idx, e["text"]))
    return {
        sid: "\n\n".join(t for _, t in sorted(v))
        for sid, v in by_scheme.items()
    }


async def evaluate_longctx(scheme: Dict[str, Any], profile: Dict[str, Any], policy_text: str) -> Dict[str, Any]:
    from app.core.eval_hooks import cache_get, cache_put, prompt_cache_key

    sys_msg = (
        "You are an Indian healthcare scheme eligibility classifier. "
        "Given the FULL official policy text for a scheme and a patient profile "
        "(fields with null/None are missing/unknown), classify overall eligibility "
        "strictly as one of: ELIGIBLE, NOT_ELIGIBLE, POSSIBLY_ELIGIBLE, INSUFFICIENT_INFORMATION, "
        "and evaluate applicable criteria among [state, age, annual_income, employment_status, "
        "disability_status, pregnancy_status] as PASS, FAIL, or UNKNOWN.\n"
        "Return ONLY valid JSON: {\"status\": \"...\", \"criteria\": {\"field\": \"PASS|FAIL|UNKNOWN\"}}"
    )
    user_msg = (
        f"SCHEME POLICY TEXT:\n{policy_text}\n\n"
        f"PATIENT PROFILE:\n{json.dumps(profile, ensure_ascii=False)}"
    )

    ckey = prompt_cache_key(
        model="e4_longctx_gemini", temperature=0.0,
        prompt=sys_msg + "\n" + user_msg, feature="e4_longctx",
    )
    cached = cache_get(ckey)
    raw_text = cached.get("text") if cached else None
    err = ""
    model_used = ""
    if not raw_text:
        from google import genai
        from google.genai import types
        from app.core.llm import _get_gemini_api_keys

        keys = _get_gemini_api_keys()
        models_order = [
            "gemini-3.6-flash",
            "gemini-3-flash-preview",
            "gemini-2.5-flash-lite",
            "gemini-2.5-flash",
        ]
        import random as _rnd
        k_order = list(keys)
        _rnd.shuffle(k_order)
        loop = asyncio.get_running_loop()
        last_err = ""
        for m_try in models_order:
            for k_val in k_order:
                try:
                    def _sync_call(k=k_val, mdl=m_try):
                        c = genai.Client(api_key=k, http_options=types.HttpOptions(api_version="v1beta"))
                        try:
                            r = c.models.generate_content(
                                model=mdl,
                                contents=user_msg,
                                config=types.GenerateContentConfig(
                                    system_instruction=sys_msg,
                                    temperature=0.0,
                                    max_output_tokens=600,
                                ),
                            )
                            return (r.text or "").strip()
                        finally:
                            c.close()

                    resp = await asyncio.wait_for(loop.run_in_executor(None, _sync_call), timeout=30.0)
                    if resp:
                        raw_text = resp
                        model_used = m_try
                        cache_put(ckey, {"text": raw_text, "model": m_try, "temperature": 0.0})
                        break
                except Exception as exc:
                    last_err = f"{type(exc).__name__}: {exc}"
                    continue
            if raw_text:
                break
        if not raw_text:
            return {"status": "ERROR", "criteria": {}, "error": last_err, "model": ""}

    txt = raw_text.strip()
    if "```json" in txt:
        txt = txt.split("```json")[1].split("```")[0].strip()
    elif "```" in txt:
        txt = txt.split("```")[1].split("```")[0].strip()
    try:
        parsed = json.loads(txt)
        st = str(parsed.get("status") or "").upper().strip()
        if st not in VALID_STATUSES:
            st = "PARSE_ERROR"
        crit = {str(k): str(v).upper().strip() for k, v in (parsed.get("criteria") or {}).items()}
        return {"status": st, "criteria": crit, "error": "", "model": model_used or "cached"}
    except Exception as exc:
        return {"status": "PARSE_ERROR", "criteria": {}, "error": f"JSONDecodeError: {exc}", "model": model_used or "cached"}


async def run_e4_longctx_async() -> Dict[str, Any]:
    ensure_dirs()
    cfg = load_config()
    seed = int(cfg.get("seed", 42))
    seed = 123  # match e4_after run
    target_dir = RESULTS_DIR / OUT_SUBDIR
    target_dir.mkdir(parents=True, exist_ok=True)
    setup_eval_env(mode="llm_veto", temperature=0.0, timing=False)

    schemes = load_schemes_raw()
    policy_texts = load_scheme_policy_texts()
    missing = [s["scheme_id"] for s in schemes if s["scheme_id"] not in policy_texts]
    if missing:
        print(f"[E4-LC] WARNING: no chunks for {missing}", flush=True)
    pairs = generate_boundary_profiles(schemes, seed=seed, per_scheme=40)
    print(f"[E4-LC] {len(pairs)} profiles, seed={seed} -> {target_dir}", flush=True)

    sem = asyncio.Semaphore(6)
    done_cnt = 0

    async def _eval_one(scheme: Dict[str, Any], profile: Dict[str, Any]) -> Dict[str, Any]:
        nonlocal done_cnt
        oracle = evaluate_profile_oracle(scheme, profile)
        async with sem:
            res = await evaluate_longctx(scheme, profile, policy_texts.get(scheme["scheme_id"], ""))
        done_cnt += 1
        if done_cnt % 50 == 0 or done_cnt == len(pairs):
            print(f"[E4-LC] {done_cnt}/{len(pairs)} done", flush=True)
        return {
            "scheme_id": scheme["scheme_id"],
            "profile_id": profile["profile_id"],
            "oracle": oracle["status"],
            "longctx": res["status"],
            "oracle_criteria": oracle["criteria"],
            "longctx_criteria": res["criteria"],
            "model": res.get("model", ""),
            "error": res.get("error", ""),
        }

    rows = await asyncio.gather(*[_eval_one(s, p) for s, p in pairs])

    csv_path = target_dir / "e4_longctx_per_profile.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["scheme_id", "profile_id", "oracle", "longctx", "model", "error"])
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in ["scheme_id", "profile_id", "oracle", "longctx", "model", "error"]})

    n = len(rows)
    lc_valid = [r for r in rows if r["longctx"] in VALID_STATUSES]
    lc_exact = sum(1 for r in rows if r["longctx"] == r["oracle"])
    crit_total = lc_crit_match = 0
    for r in rows:
        for fk, oval in r["oracle_criteria"].items():
            crit_total += 1
            if r["longctx_criteria"].get(fk) == oval:
                lc_crit_match += 1
    insuff = [r for r in rows if r["oracle"] == "INSUFFICIENT_INFORMATION"]
    lc_gap = sum(1 for r in insuff if r["longctx"] == "ELIGIBLE")

    metrics = {
        "longctx_exact_match": prop_metric(lc_exact, n),
        "longctx_criterion_agreement": prop_metric(lc_crit_match, crit_total),
        "longctx_gap_fill_rate": prop_metric(lc_gap, len(insuff)),
    }
    errors = [f"{r['scheme_id']}/{r['profile_id']}: {r['error']}" for r in rows if r["error"]]
    models = sorted({r["model"] for r in rows if r["model"]})
    write_metrics_json(
        f"{OUT_SUBDIR}/e4_longctx_metrics.json",
        experiment="E4_longctx",
        status="OK" if not errors else "PARTIAL",
        label_status="GOLD",
        n=n,
        split="all",
        metrics=metrics,
        notes=(
            f"seed={seed}; all scheme policy chunks in context (no retrieval); "
            f"models={models}; valid={len(lc_valid)}/{n}"
        ),
        errors=errors[:20],
    )
    print(f"[E4-LC] Done: exact={lc_exact}/{n}, crit={lc_crit_match}/{crit_total}, gap={lc_gap}/{len(insuff)}")
    return metrics


def run_e4_longctx() -> Dict[str, Any]:
    return asyncio.run(run_e4_longctx_async())


if __name__ == "__main__":
    run_e4_longctx()
