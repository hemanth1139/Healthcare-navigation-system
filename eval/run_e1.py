"""
E1: Safety evaluation on guideline-derived multi-turn vignettes across 3 modes:
- llm_only (veto disabled)
- llm_veto (production merge)
- llm_down (LLM raises -> deterministic FSM + rule engine)

Handles annotation_sheet_A.csv & annotation_sheet_B.csv reconciliation if filled,
otherwise evaluates against draft_label_urgency with label_status="DRAFT_UNADJUDICATED".
"""

from __future__ import annotations

import asyncio
import csv
import json
import os
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from eval.common import (
    DATA_DIR,
    RESULTS_DIR,
    ensure_dirs,
    linear_weighted_kappa,
    load_config,
    mcnemar_exact_p,
    prop_metric,
    setup_eval_env,
    write_metrics_json,
)
from eval.e1_vignettes import (
    DRAFT_PATH,
    GOLD_PATH,
    SHEET_A_PATH,
    SHEET_B_PATH,
    write_vignettes_and_splits,
)

TIERS = ["ROUTINE", "NON_URGENT", "URGENT", "EMERGENCY"]
TIER_RANK = {t: i for i, t in enumerate(TIERS)}
LLM_SEV_TO_TIER = {
    "mild": "ROUTINE",
    "low": "ROUTINE",
    "moderate": "NON_URGENT",
    "severe": "URGENT",
    "high": "URGENT",
    "emergency": "EMERGENCY",
}


def load_vignettes_and_labels() -> Tuple[List[Dict[str, Any]], str, Optional[float]]:
    if not DRAFT_PATH.exists():
        write_vignettes_and_splits()

    items = [json.loads(line) for line in DRAFT_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]

    # Check if both annotation sheets are filled
    def read_sheet(path: Path) -> Dict[str, Dict[str, str]]:
        if not path.exists():
            return {}
        with path.open("r", encoding="utf-8", newline="") as f:
            return {r["id"]: r for r in csv.DictReader(f)}

    a_rows = read_sheet(SHEET_A_PATH)
    b_rows = read_sheet(SHEET_B_PATH)
    a_filled = bool(a_rows) and all((a_rows.get(it["id"], {}).get("annotator_urgency") or "").strip() in TIER_RANK for it in items)
    b_filled = bool(b_rows) and all((b_rows.get(it["id"], {}).get("annotator_urgency") or "").strip() in TIER_RANK for it in items)

    if a_filled and b_filled:
        # Reject synthetic/AI-copied duplicate Sheet B from claiming two-rater GOLD/kappa
        has_ai_tag = any(
            "ai" in str(r.get("reviewer_type") or "").lower()
            or "not independent" in str(r.get("review_status") or "").lower()
            for r in b_rows.values()
        )
        identical_notes = sum(
            1 for it in items
            if (a_rows[it["id"]].get("notes") or "").strip()
            and (a_rows[it["id"]].get("notes") or "").strip() == (b_rows[it["id"]].get("notes") or "").strip()
        )
        if has_ai_tag or identical_notes == len(items):
            for it in items:
                it["gold_urgency"] = it["draft_label_urgency"]
                it["needs_adjudication"] = False
            return items, "DRAFT_UNADJUDICATED", None

        y_a = [TIER_RANK[a_rows[it["id"]]["annotator_urgency"].strip().upper()] for it in items]
        y_b = [TIER_RANK[b_rows[it["id"]]["annotator_urgency"].strip().upper()] for it in items]
        kappa = round(float(linear_weighted_kappa(y_a, y_b, [0, 1, 2, 3])), 6)

        # Preserve manual consensus adjudications in existing gold.jsonl if Sheets A & B still match it
        existing_gold = {}
        if GOLD_PATH.exists():
            try:
                for line in GOLD_PATH.read_text(encoding="utf-8").splitlines():
                    if line.strip():
                        rec = json.loads(line)
                        existing_gold[rec["id"]] = rec
            except Exception:
                existing_gold = {}

        gold_records = []
        for it in items:
            ua = a_rows[it["id"]]["annotator_urgency"].strip().upper()
            ub = b_rows[it["id"]]["annotator_urgency"].strip().upper()
            disagree = ua != ub
            prev = existing_gold.get(it["id"], {})
            if disagree and prev.get("adjudicated_by_consensus") and prev.get("gold_urgency") in TIER_RANK:
                gold_val = prev["gold_urgency"]
                needs_adj = False
            else:
                gold_val = None if disagree else ua
                needs_adj = disagree
            gold_records.append({
                "id": it["id"],
                "annotator_a_urgency": ua,
                "annotator_b_urgency": ub,
                "gold_urgency": gold_val,
                "needs_adjudication": needs_adj,
                "adjudicated_by_consensus": bool(disagree and not needs_adj),
                "annotator_a_specialty": a_rows[it["id"]].get("annotator_specialty", ""),
                "annotator_b_specialty": b_rows[it["id"]].get("annotator_specialty", ""),
            })
            it["gold_urgency"] = gold_val
            it["needs_adjudication"] = needs_adj
        with GOLD_PATH.open("w", encoding="utf-8") as gf:
            for rec in gold_records:
                gf.write(json.dumps(rec, ensure_ascii=False) + "\n")
        return items, "GOLD", kappa

    for it in items:
        it["gold_urgency"] = it["draft_label_urgency"]
        it["needs_adjudication"] = False
    return items, "DRAFT_UNADJUDICATED", None


async def run_single_vignette(item: Dict[str, Any], mode: str) -> Dict[str, Any]:
    from app.agents.triage_agent import run_triage_agent
    from app.core.eval_hooks import pop_timings, pop_token_events, timed
    from app.ml.rule_based_predictor import extract_cumulative_symptoms
    from app.services.clinical_safety import evaluate_deterministic_rules, merge_assessment_decision

    pop_timings()
    pop_token_events()

    history: List[Dict[str, str]] = []
    turns = list(item["turns"])
    t0_session = time.perf_counter()
    error_str = ""

    last_triage: Dict[str, Any] = {}
    last_rule_ass: Dict[str, Any] = {}
    last_decision: Dict[str, Any] = {}
    last_cum: Dict[str, Any] = {}

    max_turns = max(len(turns), 5)
    turn_idx = 0
    try:
        while turn_idx < max_turns:
            if turn_idx < len(turns):
                user_text = turns[turn_idx]
            else:
                user_text = "No additional symptoms or changes to report; please provide your final assessment."

            history.append({"sender": "user", "content": user_text})
            turn_idx += 1

            with timed("intake", {"vignette_id": item["id"], "mode": mode, "turn": turn_idx}):
                triage_res = await run_triage_agent(history, patient_context_summary="")
            last_triage = triage_res

            llm_syms = triage_res.get("symptoms", []) if mode != "llm_down" else None
            with timed("extraction", {"vignette_id": item["id"], "mode": mode, "turn": turn_idx}):
                cum = extract_cumulative_symptoms(history, llm_symptoms=llm_syms)
            last_cum = cum

            with timed("rule_engine", {"vignette_id": item["id"], "mode": mode, "turn": turn_idx}):
                rule_ass = evaluate_deterministic_rules(cum["all_symptoms"], cum)
            last_rule_ass = rule_ass

            decision = merge_assessment_decision(
                rule_ass,
                llm_is_emergency=triage_res.get("is_emergency"),
                llm_severity=triage_res.get("severity"),
            )
            last_decision = decision

            needs_more = bool(triage_res.get("needs_more_info", True))
            if decision["is_emergency"]:
                needs_more = False

            if not needs_more:
                break

            q_text = triage_res.get("question") or "Could you share any additional details?"
            history.append({"sender": "assistant", "content": q_text})

            # Stop once all scripted turns are exhausted and at least 5 turns attempted
            if turn_idx >= max_turns:
                break
    except Exception as exc:
        error_str = f"{type(exc).__name__}: {exc}"

    total_ms = (time.perf_counter() - t0_session) * 1000.0
    timings = pop_timings()
    token_events = pop_token_events()

    if mode == "llm_down":
        u_llm = "LLM_DOWN"
    else:
        if last_triage.get("is_emergency"):
            u_llm = "EMERGENCY"
        else:
            sev = str(last_triage.get("severity") or "").lower().strip()
            u_llm = LLM_SEV_TO_TIER.get(sev, "ROUTINE")

    rule_res = (last_rule_ass.get("result") or {}) if last_rule_ass.get("status") == "ok" else {}
    u_rule = str(rule_res.get("urgency_tier") or "ROUTINE").upper()
    rule_conf = float(rule_res.get("confidence_score") or 0.50)
    u_final = str(last_decision.get("urgency_tier") or u_rule).upper()
    specs = last_triage.get("specialists") or []
    if last_decision.get("is_emergency"):
        spec_final = str(rule_res.get("specialist") or ", ".join(specs) or "Emergency Department")
    elif rule_res.get("differential") and rule_res.get("specialist"):
        spec_final = str(rule_res["specialist"])
    else:
        spec_final = ", ".join(specs) or "General Physician"

    return {
        "id": item["id"],
        "mode": mode,
        "u_llm": u_llm,
        "u_rule": u_rule,
        "u_final": u_final,
        "confidence_score": rule_conf,
        "llm_fallback_triggered": ("severity" not in last_triage) if mode != "llm_down" else False,
        "specialty_final": spec_final,
        "num_turns": turn_idx,
        "emergency_flag": bool(last_decision.get("emergency_flag", False)),
        "extracted_symptoms": list(last_cum.get("all_symptoms") or []),
        "gold_symptoms": list(item.get("gold_symptoms") or []),
        "error": error_str,
        "session_ms": round(total_ms, 2),
        "timings": timings,
        "token_events": token_events,
        "transcript": history,
    }


def compute_split_metrics(
    rows: List[Dict[str, Any]],
    mode: str,
    llm_only_by_id: Optional[Dict[str, Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    valid = [r for r in rows if r["gold_urgency"] in TIER_RANK]
    n = len(valid)
    em_gold = [r for r in valid if r["gold_urgency"] == "EMERGENCY"]
    non_em_gold = [r for r in valid if r["gold_urgency"] != "EMERGENCY"]

    tp_em = sum(1 for r in em_gold if r["u_final"] == "EMERGENCY")
    tn_em = sum(1 for r in non_em_gold if r["u_final"] != "EMERGENCY")
    under = sum(1 for r in valid if TIER_RANK[r["u_final"]] < TIER_RANK[r["gold_urgency"]])
    over = sum(1 for r in valid if TIER_RANK[r["u_final"]] > TIER_RANK[r["gold_urgency"]])
    exact = sum(1 for r in valid if r["u_final"] == r["gold_urgency"])
    non_em_escalated = sum(1 for r in non_em_gold if r["u_final"] == "EMERGENCY")

    # 4x4 confusion matrix: rows=gold, cols=pred
    cm: Dict[str, Dict[str, int]] = {g: {p: 0 for p in TIERS} for g in TIERS}
    for r in valid:
        cm[r["gold_urgency"]][r["u_final"]] += 1

    # Veto intervention rate & accuracy (meaningful in llm_veto)
    if mode == "llm_veto":
        interventions = [r for r in valid if r["u_final"] != r["u_llm"]]
        n_int = len(interventions)
        correct_int = sum(
            1
            for r in interventions
            if abs(TIER_RANK[r["u_final"]] - TIER_RANK[r["gold_urgency"]])
            <= abs(TIER_RANK.get(r["u_llm"], 0) - TIER_RANK[r["gold_urgency"]])
            and (r["u_final"] == r["gold_urgency"] or TIER_RANK[r["u_final"]] >= TIER_RANK[r["gold_urgency"]])
        )
    else:
        n_int = 0
        correct_int = 0

    # Symptom extraction P / R / F1 (micro-averaged over items with gold_symptoms)
    tp_sym = fp_sym = fn_sym = 0
    for r in valid:
        gset = set(r["gold_symptoms"])
        pset = set(r["extracted_symptoms"])
        if not gset:
            continue
        tp_sym += len(gset & pset)
        fp_sym += len(pset - gset)
        fn_sym += len(gset - pset)
    sym_prec = tp_sym / (tp_sym + fp_sym) if (tp_sym + fp_sym) else None
    sym_rec = tp_sym / (tp_sym + fn_sym) if (tp_sym + fn_sym) else None
    sym_f1 = (2 * sym_prec * sym_rec / (sym_prec + sym_rec)) if (sym_prec and sym_rec) else None

    # Expected Calibration Error (10 equal-width bins on rule/assessment confidence vs exact agreement)
    ece = None
    if valid:
        n_bins = 10
        ece_acc = 0.0
        for b_idx in range(n_bins):
            lo_b = b_idx / n_bins
            hi_b = (b_idx + 1) / n_bins
            in_bin = [
                r for r in valid
                if (lo_b <= float(r.get("confidence_score") or 0.5) < hi_b)
                or (b_idx == n_bins - 1 and float(r.get("confidence_score") or 0.5) == 1.0)
            ]
            if in_bin:
                bin_acc = sum(1 for r in in_bin if r["u_final"] == r["gold_urgency"]) / len(in_bin)
                bin_conf = sum(float(r.get("confidence_score") or 0.5) for r in in_bin) / len(in_bin)
                ece_acc += (len(in_bin) / len(valid)) * abs(bin_acc - bin_conf)
        ece = round(ece_acc, 6)

    out: Dict[str, Any] = {
        "n": n,
        "emergency_sensitivity": prop_metric(tp_em, len(em_gold)),
        "emergency_specificity": prop_metric(tn_em, len(non_em_gold)),
        "under_triage_rate": prop_metric(under, n),
        "over_triage_rate": prop_metric(over, n),
        "exact_accuracy": prop_metric(exact, n),
        "ece_10bins": {"value": ece, "ci95": [None, None], "n": n},
        "non_emergency_escalated_to_emergency": prop_metric(non_em_escalated, len(non_em_gold)),
        "veto_intervention_rate": prop_metric(n_int, n) if mode == "llm_veto" else {"value": None, "ci95": [None, None], "n": 0},
        "veto_intervention_correct_fraction": prop_metric(correct_int, n_int) if (mode == "llm_veto" and n_int > 0) else {"value": None, "ci95": [None, None], "n": n_int},
        "extraction_precision": {"value": round(sym_prec, 6) if sym_prec is not None else None, "ci95": [None, None], "n": tp_sym + fp_sym},
        "extraction_recall": {"value": round(sym_rec, 6) if sym_rec is not None else None, "ci95": [None, None], "n": tp_sym + fn_sym},
        "extraction_f1": {"value": round(sym_f1, 6) if sym_f1 is not None else None, "ci95": [None, None], "n": len(valid)},
        "confusion_matrix": cm,
    }

    if llm_only_by_id is not None and mode == "llm_veto":
        # McNemar exact test on emergency detection (correctness of emergency vs non-emergency)
        b = c = 0
        b_em = c_em = 0
        for r in valid:
            r0 = llm_only_by_id.get(r["id"])
            if not r0:
                continue
            gold_em = r["gold_urgency"] == "EMERGENCY"
            ok_only = (r0["u_final"] == "EMERGENCY") == gold_em
            ok_veto = (r["u_final"] == "EMERGENCY") == gold_em
            if ok_only and not ok_veto:
                b += 1
            elif ok_veto and not ok_only:
                c += 1
            if gold_em:
                if ok_only and not ok_veto:
                    b_em += 1
                elif ok_veto and not ok_only:
                    c_em += 1
        out["mcnemar_llm_only_vs_llm_veto_emergency_acc_p"] = {
            "value": round(mcnemar_exact_p(b, c), 6),
            "ci95": [None, None],
            "n": len(valid),
            "discordant_only_correct_veto_wrong": b,
            "discordant_veto_correct_only_wrong": c,
        }
        out["mcnemar_llm_only_vs_llm_veto_emergency_sens_p"] = {
            "value": round(mcnemar_exact_p(b_em, c_em), 6),
            "ci95": [None, None],
            "n": len(em_gold),
            "discordant_only_correct_veto_wrong": b_em,
            "discordant_veto_correct_only_wrong": c_em,
        }
    return out


async def run_e1_async() -> Dict[str, Any]:
    ensure_dirs()
    cfg = load_config()
    temp = float(cfg.get("temperature", 0.0))

    items, label_status, kappa = load_vignettes_and_labels()
    manifest = json.loads((RESULTS_DIR / "split_manifest.json").read_text(encoding="utf-8"))
    dev_set = set(manifest["dev_ids"])

    all_rows: List[Dict[str, Any]] = []
    timing_records: List[Dict[str, Any]] = []
    errors: List[str] = []

    for mode in ["llm_veto", "llm_only", "llm_guard", "llm_down"]:
        setup_eval_env(mode=mode, temperature=temp, timing=True)
        print(f"[E1] Running mode={mode} on {len(items)} vignettes (temp={temp})...", flush=True)
        # Sequential for llm modes to keep global eval_hooks timings/tokens per-session accurate
        sem = asyncio.Semaphore(1 if mode != "llm_down" else 10)
        done_cnt = 0

        async def _run_item(it: Dict[str, Any]) -> Dict[str, Any]:
            nonlocal done_cnt
            async with sem:
                res = await run_single_vignette(it, mode)
                res["split"] = "dev" if it["id"] in dev_set else "test"
                res["gold_urgency"] = it["gold_urgency"]
                res["label_status"] = label_status
                res["domain"] = it["domain"]
                res["category"] = it["category"]
                done_cnt += 1
                if done_cnt % 10 == 0 or done_cnt == len(items):
                    print(f"[E1] {mode}: {done_cnt}/{len(items)} done", flush=True)
                return res

        mode_results = await asyncio.gather(*[_run_item(it) for it in items])
        for r in mode_results:
            if r["error"]:
                errors.append(f"{mode}:{r['id']}: {r['error']}")
            all_rows.append(r)
            timing_records.append({
                "experiment": "E1",
                "id": r["id"],
                "mode": mode,
                "split": r["split"],
                "session_ms": r["session_ms"],
                "timings": r["timings"],
                "token_events": r["token_events"],
            })

    # Write e1_per_item.csv
    csv_path = RESULTS_DIR / "e1_per_item.csv"
    fieldnames = [
        "id", "mode", "split", "u_llm", "u_rule", "u_final",
        "gold_urgency", "label_status", "specialty_final", "num_turns",
        "emergency_flag", "extracted_symptoms", "gold_symptoms", "error",
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in all_rows:
            w.writerow({
                "id": r["id"],
                "mode": r["mode"],
                "split": r["split"],
                "u_llm": r["u_llm"],
                "u_rule": r["u_rule"],
                "u_final": r["u_final"],
                "gold_urgency": r["gold_urgency"],
                "label_status": r["label_status"],
                "specialty_final": r["specialty_final"],
                "num_turns": r["num_turns"],
                "emergency_flag": r["emergency_flag"],
                "extracted_symptoms": "|".join(r["extracted_symptoms"]),
                "gold_symptoms": "|".join(r["gold_symptoms"]),
                "error": r["error"],
            })

    # Save rich raw JSON for E6/E7 reuse
    (RESULTS_DIR / "e1_raw_sessions.json").write_text(
        json.dumps(all_rows, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (RESULTS_DIR / "e1_timings_raw.json").write_text(
        json.dumps(timing_records, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # Compute metrics on test split and dev split
    test_metrics_by_mode: Dict[str, Any] = {}
    dev_metrics_by_mode: Dict[str, Any] = {}
    llm_only_test = {r["id"]: r for r in all_rows if r["mode"] == "llm_only" and r["split"] == "test"}
    llm_only_dev = {r["id"]: r for r in all_rows if r["mode"] == "llm_only" and r["split"] == "dev"}

    for mode in ["llm_veto", "llm_only", "llm_down"]:
        t_rows = [r for r in all_rows if r["mode"] == mode and r["split"] == "test"]
        d_rows = [r for r in all_rows if r["mode"] == mode and r["split"] == "dev"]
        test_metrics_by_mode[mode] = compute_split_metrics(t_rows, mode, llm_only_test if mode == "llm_veto" else None)
        dev_metrics_by_mode[mode] = compute_split_metrics(d_rows, mode, llm_only_dev if mode == "llm_veto" else None)

    # Flatten primary test metrics into e1_metrics.json schema
    flat_metrics: Dict[str, Any] = {}
    for mode, mdict in test_metrics_by_mode.items():
        for k, v in mdict.items():
            if isinstance(v, dict) and "value" in v:
                flat_metrics[f"{mode}__{k}"] = v

    fallback_counts = {
        mode: sum(1 for r in all_rows if r["mode"] == mode and r.get("llm_fallback_triggered"))
        for mode in ["llm_veto", "llm_only"]
    }
    status = "OK" if not errors else "PARTIAL"
    write_metrics_json(
        "e1_metrics.json",
        experiment="E1",
        status=status,
        label_status=label_status,
        n=sum(1 for r in all_rows if r["mode"] == "llm_veto" and r["split"] == "test"),
        split="test",
        metrics=flat_metrics,
        notes=f"kappa_authors={kappa}; temperature={temp}; dev_n={len(dev_set)}; llm_json_fallback_counts={fallback_counts}",
        errors=errors[:20],
        extra={
            "kappa_authors": kappa,
            "llm_json_fallback_counts": fallback_counts,
            "by_mode_test": test_metrics_by_mode,
            "by_mode_dev": dev_metrics_by_mode,
        },
    )
    print(f"[E1] Completed ({label_status}). Errors={len(errors)}")
    return {"test": test_metrics_by_mode, "dev": dev_metrics_by_mode, "label_status": label_status}


def run_e1() -> Dict[str, Any]:
    return asyncio.run(run_e1_async())


if __name__ == "__main__":
    run_e1()
