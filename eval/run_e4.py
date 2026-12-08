"""
E4: Scheme Eligibility Evaluation.

Compares:
(a) Production engine (`app.rag.scheme_rules.evaluate_scheme_from_json`)
(b) Independent oracle (`eval.scheme_oracle.evaluate_profile_oracle`)
(c) LLM-only baseline (temperature=0.0, disk-cached)

Across ~800 boundary-sampled + missing-field profiles over all 20 schemes,
plus 30 out-of-scope state scheme refusal queries through `RAGPipeline.query`.
"""

from __future__ import annotations

import asyncio
import csv
import json
import os
import random
import time
from typing import Any, Dict, List, Optional, Tuple

from eval.common import (
    RESULTS_DIR,
    ensure_dirs,
    load_config,
    prop_metric,
    setup_eval_env,
    write_metrics_json,
)
from eval.scheme_oracle import (
    _parse_age_bounds_oracle,
    _parse_income_limit_oracle,
    evaluate_profile_oracle,
    load_schemes_raw,
)

VALID_STATUSES = {"ELIGIBLE", "NOT_ELIGIBLE", "POSSIBLY_ELIGIBLE", "INSUFFICIENT_INFORMATION"}


def generate_boundary_profiles(schemes: List[Dict[str, Any]], seed: int = 42, per_scheme: int = 40) -> List[Tuple[Dict[str, Any], Dict[str, Any]]]:
    """Generate 40 boundary + missing-field profiles per scheme (800 total)."""
    rng = random.Random(seed)
    pairs: List[Tuple[Dict[str, Any], Dict[str, Any]]] = []

    employments = ["Government Employee", "Private Sector Employee", "Self-Employed", "Unemployed/Homemaker", "Retired/Pensioner"]
    states = ["Tamil Nadu", "Karnataka", "Maharashtra"]
    genders = ["Female", "Male"]

    for scheme in schemes:
        sid = scheme["scheme_id"]
        ec = scheme.get("eligibility_criteria") or {}
        age_min, age_max = _parse_age_bounds_oracle(str(ec.get("age_group") or ""))
        inc_ceil, _ = _parse_income_limit_oracle(
            str(ec.get("income_limit_per_annum_inr") or ""),
            str(ec.get("bpl_or_secc_required") or ""),
            str(ec.get("target_beneficiaries") or ""),
        )

        # Boundary ages
        age_candidates = [25, 45, 65]
        if age_min is not None:
            age_candidates.extend([max(0, age_min - 1), age_min, age_min + 1])
        if age_max is not None:
            age_candidates.extend([max(0, age_max - 1), age_max, age_max + 1])
        blob = f"{scheme.get('scheme_name','')} {ec.get('age_group','')} {ec.get('target_beneficiaries','')}".lower()
        if any(w in blob for w in ("newborn", "infant", "baby care", "neonatal")):
            age_candidates.extend([0, 1, 2])
        age_candidates = sorted(set(age_candidates))

        # Boundary incomes
        inc_candidates = [50000, 150000, 400000]
        if inc_ceil is not None:
            c_int = int(inc_ceil)
            inc_candidates.extend([max(0, c_int - 1), c_int, c_int + 1])
            if sid == "scheme_C04":
                inc_candidates.extend([25000 * 12 - 1, 25000 * 12, 25000 * 12 + 1])
        inc_candidates = sorted(set(inc_candidates))

        scheme_profiles: List[Dict[str, Any]] = []

        # 1. Exact boundary sweep (~24 profiles)
        for a in age_candidates[:6]:
            for inc in inc_candidates[:3]:
                scheme_profiles.append({
                    "profile_id": f"{sid}_P{len(scheme_profiles)+1:02d}",
                    "state": rng.choice(["Tamil Nadu", "Tamil Nadu", "Karnataka"]),
                    "age": a,
                    "annual_income": inc,
                    "employment_status": rng.choice(employments),
                    "disability_status": rng.choice(["Yes", "No"]),
                    "gender": rng.choice(genders),
                    "pregnancy_status": rng.choice(["Yes", "No"]),
                })

        # Ensure targeted edge combinations are covered
        while len(scheme_profiles) < 26:
            scheme_profiles.append({
                "profile_id": f"{sid}_P{len(scheme_profiles)+1:02d}",
                "state": "Tamil Nadu" if len(scheme_profiles) % 2 == 0 else "Maharashtra",
                "age": rng.choice(age_candidates),
                "annual_income": rng.choice(inc_candidates),
                "employment_status": rng.choice(employments),
                "disability_status": "Yes" if len(scheme_profiles) % 3 == 0 else "No",
                "gender": "Female" if len(scheme_profiles) % 2 == 0 else "Male",
                "pregnancy_status": "Yes" if len(scheme_profiles) % 4 == 0 else "No",
            })
        scheme_profiles = scheme_profiles[:26]

        # 2. Missing-field profiles (14 profiles with 1-2 required/relevant fields missing)
        missing_pool = ["state", "age", "annual_income", "employment_status", "disability_status", "pregnancy_status"]
        for m_idx in range(per_scheme - len(scheme_profiles)):
            base = {
                "profile_id": f"{sid}_P{len(scheme_profiles)+1:02d}",
                "state": "Tamil Nadu",
                "age": rng.choice(age_candidates),
                "annual_income": rng.choice(inc_candidates),
                "employment_status": rng.choice(employments),
                "disability_status": rng.choice(["Yes", "No"]),
                "gender": "Female",
                "pregnancy_status": rng.choice(["Yes", "No"]),
            }
            n_drop = 1 if m_idx % 2 == 0 else 2
            # Bias dropping fields that actually matter for this scheme
            relevant_drop = []
            if sid.startswith("scheme_TN"):
                relevant_drop.append("state")
            if age_min is not None or age_max is not None or "newborn" in blob:
                relevant_drop.append("age")
            if inc_ceil is not None:
                relevant_drop.append("annual_income")
            if any(w in blob for w in ("employee", "pensioner", "cghs", "esic")):
                relevant_drop.append("employment_status")
            if "disabilit" in blob or "udid" in blob or sid == "scheme_C05":
                relevant_drop.append("disability_status")
            if any(w in blob for w in ("pregnant", "maternity", "lactating")):
                relevant_drop.append("pregnancy_status")
            pool = relevant_drop if relevant_drop else missing_pool
            drops = [pool[m_idx % len(pool)]]
            if n_drop == 2 and len(pool) >= 2:
                drops.append(pool[(m_idx + 1) % len(pool)])
            elif n_drop == 2:
                extra = rng.choice([f for f in missing_pool if f not in drops])
                drops.append(extra)
            for d_key in drops:
                base[d_key] = None
            scheme_profiles.append(base)

        for p in scheme_profiles[:per_scheme]:
            pairs.append((scheme, p))

    return pairs


def evaluate_production_engine(scheme: Dict[str, Any], profile: Dict[str, Any]) -> Dict[str, Any]:
    from app.rag.scheme_rules import evaluate_scheme_from_json

    criteria_list, _ = evaluate_scheme_from_json(
        scheme=scheme,
        effective_state=profile.get("state"),
        effective_age=profile.get("age"),
        effective_income=profile.get("annual_income"),
        effective_employment=profile.get("employment_status"),
        effective_disability=profile.get("disability_status"),
        effective_pregnancy=profile.get("pregnancy_status"),
        gender=profile.get("gender"),
    )
    applicable = [c for c in criteria_list if c.get("required", True) and c.get("criterion_result") != "NOT_REQUIRED"]
    pass_cnt = sum(1 for c in applicable if c["criterion_result"] == "PASS")
    fail_cnt = sum(1 for c in applicable if c["criterion_result"] == "FAIL")
    unk_cnt = sum(1 for c in applicable if c["criterion_result"] == "UNKNOWN")

    if fail_cnt > 0:
        status = "NOT_ELIGIBLE"
    elif unk_cnt > 0:
        status = "INSUFFICIENT_INFORMATION"
    elif pass_cnt == len(applicable) and len(applicable) > 0:
        status = "ELIGIBLE"
    else:
        status = "POSSIBLY_ELIGIBLE"

    crit_map: Dict[str, str] = {}
    for c in applicable:
        fk = c.get("field_key") or c.get("criterion_id")
        if fk == "gender" and c.get("criterion_id") == "cr_pregnancy":
            fk = "pregnancy_status"
        crit_map[fk] = c["criterion_result"]

    return {"status": status, "criteria": crit_map}


async def evaluate_llm_only_baseline(scheme: Dict[str, Any], profile: Dict[str, Any]) -> Dict[str, Any]:
    from langchain_core.messages import HumanMessage, SystemMessage
    from app.core.eval_hooks import cache_get, cache_put, prompt_cache_key
    from app.core.llm import invoke_gemini

    scheme_summary = {
        "scheme_id": scheme["scheme_id"],
        "scheme_name": scheme["scheme_name"],
        "state": scheme.get("state"),
        "eligibility_criteria": scheme.get("eligibility_criteria"),
        "benefits_summary": scheme.get("benefits_summary"),
    }
    sys_msg = (
        "You are an Indian healthcare scheme eligibility classifier. "
        "Given a scheme JSON record and a patient profile (fields with null/None are missing/unknown), "
        "classify overall eligibility strictly as one of: ELIGIBLE, NOT_ELIGIBLE, POSSIBLY_ELIGIBLE, INSUFFICIENT_INFORMATION, "
        "and evaluate applicable criteria among [state, age, annual_income, employment_status, disability_status, pregnancy_status] "
        "as PASS, FAIL, or UNKNOWN.\n"
        "Return ONLY valid JSON: {\"status\": \"...\", \"criteria\": {\"field\": \"PASS|FAIL|UNKNOWN\"}}"
    )
    user_msg = (
        f"SCHEME:\n{json.dumps(scheme_summary, ensure_ascii=False)}\n\n"
        f"PATIENT PROFILE:\n{json.dumps(profile, ensure_ascii=False)}"
    )

    ckey = prompt_cache_key(model="e4_llm_only_gemini", temperature=0.0, prompt=sys_msg + "\n" + user_msg, feature="e4_scheme_llm")
    cached = cache_get(ckey)
    raw_text = cached.get("text") if cached else None
    err = ""
    if not raw_text:
        from google import genai
        from google.genai import types
        from app.core.llm import _get_gemini_api_keys

        keys = _get_gemini_api_keys()
        models_order = [
            "gemini-3.1-flash-lite",
            "gemini-3.6-flash",
            "gemini-3-flash-preview",
            "gemini-2.5-flash-lite",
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

                    resp = await asyncio.wait_for(loop.run_in_executor(None, _sync_call), timeout=15.0)
                    if resp:
                        raw_text = resp
                        cache_put(ckey, {"text": raw_text, "model": m_try, "temperature": 0.0})
                        break
                except Exception as exc:
                    last_err = f"{type(exc).__name__}: {exc}"
                    continue
            if raw_text:
                break
        if not raw_text:
            return {"status": "ERROR", "criteria": {}, "error": last_err}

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
        return {"status": st, "criteria": crit, "error": ""}
    except Exception as exc:
        return {"status": "PARSE_ERROR", "criteria": {}, "error": f"JSONDecodeError: {exc}"}


async def run_out_of_scope_queries(include_new: bool = False) -> Dict[str, Any]:
    from app.core.cache import rag_cache
    from app.rag.pipeline import RAGPipeline

    rag_cache.clear()

    old_30_queries = [
        # 10 covered by unsupported_state_keywords in pipeline.py
        "Am I eligible for the Karunya Health Scheme in Kerala?",
        "How do I apply for Arogya Karnataka health insurance?",
        "What is the income limit for Aarogyasri in Andhra Pradesh?",
        "Am I eligible for Swasthya Sathi card in West Bengal?",
        "Does Mahatma Jyotiba Phule Jan Arogya Yojana cover heart surgery?",
        "How can I register for Bhamashah Swasthya Bima Yojana?",
        "What are the benefits of Chiranjeevi Health Insurance Scheme Rajasthan?",
        "Is Mukhyamantri Amrutum Yojana active in Gujarat?",
        "Can farmers apply for Yeshasvini Health Insurance Scheme?",
        "Am I eligible for Aarogyasri Telangana?",
        # 20 additional real unsupported state schemes
        "Am I eligible for Biju Swasthya Kalyan Yojana in Odisha?",
        "How do I enroll in Gopabandhu Jan Arogya Yojana?",
        "What is covered under Atal Amrit Abhiyan in Assam?",
        "Am I eligible for Deen Dayal Swasthya Seva Yojana in Goa?",
        "How to apply for Sarbat Sehat Bima Yojana in Punjab?",
        "Does Mukhyamantri Sehat Bima Yojana cover dialysis?",
        "What are the eligibility criteria for Chief Minister's Universal Health Insurance Scheme Meghalaya?",
        "Am I eligible for Megha Health Insurance Scheme (MHIS)?",
        "How do I get a Mukhyamantri Chiranjeevi Swasthya Bima card?",
        "Does Delhi Arogya Kosh cover cancer treatment?",
        "Am I eligible for Himachal Care (HIMCARE) health scheme?",
        "How to apply for Atal Ayushman Uttarakhand Yojana?",
        "What benefits are in Mukhyamantri Jan Arogya Abhiyan UP?",
        "Am I eligible for YSR Aarogyasri in Andhra Pradesh?",
        "How do I apply for Mukhyamantri Swasthya Bima Yojana Chhattisgarh?",
        "Does Dr. Khubchand Baghel Swasthya Sahayata Yojana cover bypass surgery?",
        "Am I eligible for Chief Minister's Health Insurance Scheme Nagaland?",
        "How to enroll in Mizoram State Health Care Scheme?",
        "Does Chief Minister's Arogya Arunachal Yojana cover ICU?",
        "Am I eligible for Mahatma Gandhi Sarbat Vikas Yojana health benefits?",
    ]

    new_20_queries = [
        "Am I eligible for Jharkhand Mukhyamantri Gambhir Bimari Upchar Yojana?",
        "How to apply for Bihar Mukhyamantri Chikitsa Sahayata Kosh?",
        "Does Madhya Pradesh Deendayal Antyodaya Upchar Yojana cover surgery?",
        "Am I eligible for Haryana Chirayu Yojana health card?",
        "What hospital benefits exist under Rajasthan Government Health Scheme (RGHS)?",
        "How do I enroll in Dr. NTR Vaidya Seva in Andhra Pradesh?",
        "Am I eligible for Gujarat Mukhyamantri Amrutam Vatsalya card?",
        "What is covered under Manipur Chief Minister-gi Hakshelgi Tengbang (CMHT)?",
        "Am I eligible for Jammu and Kashmir SEHAT health insurance scheme?",
        "Does the Ladakh State Health Assurance Scheme cover inpatient care?",
        "How to apply for Sikkim State Illness Assistance Fund?",
        "Am I eligible for Tripura State Health Assurance Scheme?",
        "Does Chandigarh State Health Care Scheme cover cardiac surgery?",
        "How do I register for Assam Arogya Nidhi financial assistance?",
        "Am I eligible for Karnataka Jyothi Sanjeevini Scheme for state employees?",
        "What is the eligibility criteria for Kerala Karunya Arogya Suraksha Padhathi (KASP)?",
        "Does Punjab Bhagat Puran Singh Sehat Bima Yojana cover hospitalization?",
        "Am I eligible for Chhattisgarh Shaheed Veer Narayan Singh Ayushman Swasthya Yojana?",
        "How do I renew West Bengal Swasthya Sathi family health card?",
        "What diseases are covered under Puducherry State Health Assurance Scheme?",
    ]

    async def _eval_batch(qs: List[str], tag: str) -> Tuple[int, List[Dict[str, Any]]]:
        ref_cnt = 0
        brows = []
        for q in qs:
            res = await RAGPipeline.query(query_text=q, patient_context={"state": "Tamil Nadu", "age": 40, "annual_income": 80000})
            elig = res.get("eligibility_result") or {}
            qtype = elig.get("query_type", "")
            resp_low = str(res.get("ai_response") or "").lower()
            is_refusal = (
                qtype in ("UNSUPPORTED_SCHEME", "UNRECOGNIZED_SCHEME")
                or "outside our primary coverage" in resp_low
                or "not supported" in resp_low
                or "could not locate" in resp_low
                or "no sufficiently relevant" in resp_low
            )
            if is_refusal:
                ref_cnt += 1
            brows.append({"split": tag, "query": q, "query_type": qtype, "scheme_id": elig.get("scheme_id"), "refused": is_refusal})
        return ref_cnt, brows

    ref_old, rows_old = await _eval_batch(old_30_queries, "old_30")
    out: Dict[str, Any] = {
        "n": len(old_30_queries),
        "refused": ref_old,
        "refusal_rate": prop_metric(ref_old, len(old_30_queries)),
        "old_30": {
            "n": len(old_30_queries),
            "refused": ref_old,
            "refusal_rate": prop_metric(ref_old, len(old_30_queries)),
        },
        "details": rows_old,
    }
    if include_new:
        ref_new, rows_new = await _eval_batch(new_20_queries, "new_20")
        tot_n = len(old_30_queries) + len(new_20_queries)
        tot_ref = ref_old + ref_new
        out["n"] = tot_n
        out["refused"] = tot_ref
        out["refusal_rate"] = prop_metric(tot_ref, tot_n)
        out["new_20"] = {
            "n": len(new_20_queries),
            "refused": ref_new,
            "refusal_rate": prop_metric(ref_new, len(new_20_queries)),
        }
        out["details"] = rows_old + rows_new
    return out


async def run_e4_async(
    seed_override: Optional[int] = None,
    out_subdir: Optional[str] = None,
    include_new_oos: bool = False,
) -> Dict[str, Any]:
    from pathlib import Path
    ensure_dirs()
    cfg = load_config()
    seed = int(seed_override if seed_override is not None else cfg.get("seed", 42))
    target_dir = (RESULTS_DIR / out_subdir) if out_subdir else RESULTS_DIR
    target_dir.mkdir(parents=True, exist_ok=True)
    setup_eval_env(mode="llm_veto", temperature=0.0, timing=False)
    os.environ["EVAL_GEMINI_MODEL"] = "gemini-3-flash-preview"

    schemes = load_schemes_raw()
    pairs = generate_boundary_profiles(schemes, seed=seed, per_scheme=40)
    print(f"[E4] Evaluating {len(pairs)} profiles (seed={seed}) across {len(schemes)} schemes -> {target_dir}...", flush=True)

    sem = asyncio.Semaphore(6)
    done_cnt = 0

    async def _eval_one(scheme: Dict[str, Any], profile: Dict[str, Any]) -> Dict[str, Any]:
        nonlocal done_cnt
        oracle = evaluate_profile_oracle(scheme, profile)
        engine = evaluate_production_engine(scheme, profile)
        async with sem:
            llm_res = await evaluate_llm_only_baseline(scheme, profile)
        done_cnt += 1
        if done_cnt % 50 == 0 or done_cnt == len(pairs):
            print(f"[E4] {done_cnt}/{len(pairs)} profiles done", flush=True)
        missing_fields = [k for k in ("state", "age", "annual_income", "employment_status", "disability_status", "pregnancy_status") if profile.get(k) is None]
        return {
            "scheme_id": scheme["scheme_id"],
            "profile_id": profile["profile_id"],
            "oracle": oracle["status"],
            "engine": engine["status"],
            "llm_only": llm_res["status"],
            "missing_fields": "|".join(missing_fields),
            "oracle_criteria": oracle["criteria"],
            "engine_criteria": engine["criteria"],
            "llm_criteria": llm_res["criteria"],
            "llm_error": llm_res.get("error", ""),
        }

    rows = await asyncio.gather(*[_eval_one(s, p) for s, p in pairs])

    # Write e4_per_profile.csv
    csv_path = target_dir / "e4_per_profile.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["scheme_id", "profile_id", "oracle", "engine", "llm_only", "missing_fields"])
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in ["scheme_id", "profile_id", "oracle", "engine", "llm_only", "missing_fields"]})

    # Write e4_disagreements.csv
    disagreements = [
        r for r in rows if r["engine"] != r["oracle"] or r["llm_only"] != r["oracle"]
    ]
    dis_path = target_dir / "e4_disagreements.csv"
    with dis_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["scheme_id", "profile_id", "oracle", "engine", "llm_only", "missing_fields", "oracle_criteria", "engine_criteria", "llm_criteria", "llm_error"],
        )
        w.writeheader()
        for r in disagreements:
            w.writerow({
                **{k: r[k] for k in ["scheme_id", "profile_id", "oracle", "engine", "llm_only", "missing_fields", "llm_error"]},
                "oracle_criteria": json.dumps(r["oracle_criteria"]),
                "engine_criteria": json.dumps(r["engine_criteria"]),
                "llm_criteria": json.dumps(r["llm_criteria"]),
            })

    # Metrics
    n = len(rows)
    eng_exact = sum(1 for r in rows if r["engine"] == r["oracle"])
    llm_valid = [r for r in rows if r["llm_only"] in VALID_STATUSES]
    llm_exact = sum(1 for r in rows if r["llm_only"] == r["oracle"])

    # Per-criterion agreement
    crit_total = eng_crit_match = llm_crit_match = 0
    for r in rows:
        for fk, oval in r["oracle_criteria"].items():
            crit_total += 1
            if r["engine_criteria"].get(fk) == oval:
                eng_crit_match += 1
            if r["llm_criteria"].get(fk) == oval:
                llm_crit_match += 1

    # Gap-filling rate: oracle == INSUFFICIENT_INFORMATION, predicted == ELIGIBLE
    insuff_rows = [r for r in rows if r["oracle"] == "INSUFFICIENT_INFORMATION"]
    eng_gap_fill = sum(1 for r in insuff_rows if r["engine"] == "ELIGIBLE")
    llm_gap_fill = sum(1 for r in insuff_rows if r["llm_only"] == "ELIGIBLE")

    oos = await run_out_of_scope_queries(include_new=include_new_oos)

    metrics = {
        "engine_exact_match": prop_metric(eng_exact, n),
        "llm_only_exact_match": prop_metric(llm_exact, n),
        "engine_criterion_agreement": prop_metric(eng_crit_match, crit_total),
        "llm_only_criterion_agreement": prop_metric(llm_crit_match, crit_total),
        "engine_gap_fill_rate": prop_metric(eng_gap_fill, len(insuff_rows)),
        "llm_only_gap_fill_rate": prop_metric(llm_gap_fill, len(insuff_rows)),
        "out_of_scope_refusal_rate": oos["refusal_rate"],
        "out_of_scope_old30_refusal_rate": oos["old_30"]["refusal_rate"],
    }
    if "new_20" in oos:
        metrics["out_of_scope_new20_refusal_rate"] = oos["new_20"]["refusal_rate"]
    errors = [f"{r['scheme_id']}/{r['profile_id']}: {r['llm_error']}" for r in rows if r["llm_error"]]

    rel_metrics_name = f"{out_subdir}/e4_metrics.json" if out_subdir else "e4_metrics.json"
    write_metrics_json(
        rel_metrics_name,
        experiment="E4",
        status="OK" if not errors else "PARTIAL",
        label_status="GOLD",
        n=n,
        split="all",
        metrics=metrics,
        notes=(
            f"seed={seed}; Oracle derived from healthcare_schemes.json (measures implementation fidelity). "
            f"llm_valid={len(llm_valid)}/{n}; disagreements={len(disagreements)}"
        ),
        errors=errors[:20],
        extra={"seed": seed, "out_of_scope": oos},
    )
    print(
        f"[E4] Done: engine_exact={eng_exact}/{n}, llm_exact={llm_exact}/{n}, "
        f"llm_gap_fill={llm_gap_fill}/{len(insuff_rows)}, oos_refusal={oos['refused']}/{oos['n']}"
    )
    return metrics


def run_e4(seed_override: Optional[int] = None, out_subdir: Optional[str] = None, include_new_oos: bool = False) -> Dict[str, Any]:
    return asyncio.run(run_e4_async(seed_override=seed_override, out_subdir=out_subdir, include_new_oos=include_new_oos))


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--out-dir", default=None)
    ap.add_argument("--include-new-oos", action="store_true")
    args = ap.parse_args()
    out_sub = args.out_dir
    if out_sub and out_sub.startswith("results/"):
        out_sub = out_sub[len("results/"):]
    elif out_sub and out_sub.startswith("results\\"):
        out_sub = out_sub[len("results\\"):]
    run_e4(seed_override=args.seed, out_subdir=out_sub, include_new_oos=args.include_new_oos)
