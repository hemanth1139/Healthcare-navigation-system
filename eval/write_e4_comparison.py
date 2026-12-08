"""Generate results/e4_before_after.md comparing results/e4_before and results/e4_after with Wilson 95% CIs."""

from __future__ import annotations

import json
from eval.common import RESULTS_DIR


def _fmt_metric(m: dict) -> str:
    if not m or m.get("value") is None:
        return "null"
    v = m["value"]
    lo, hi = m.get("ci95") or [None, None]
    n = m.get("n")
    if lo is not None and hi is not None:
        return f"`{v:.4f}` (95% CI `[{lo:.4f}, {hi:.4f}]`, n={n})"
    return f"`{v}` (n={n})"


def write_comparison() -> None:
    before = json.loads((RESULTS_DIR / "e4_before" / "e4_metrics.json").read_text(encoding="utf-8"))
    after = json.loads((RESULTS_DIR / "e4_after" / "e4_metrics.json").read_text(encoding="utf-8"))

    bm = before["metrics"]
    am = after["metrics"]

    rows = [
        ("Engine exact-match vs oracle", _fmt_metric(bm.get("engine_exact_match")), _fmt_metric(am.get("engine_exact_match"))),
        ("LLM-only exact-match vs oracle", _fmt_metric(bm.get("llm_only_exact_match")), _fmt_metric(am.get("llm_only_exact_match"))),
        ("Engine per-criterion agreement", _fmt_metric(bm.get("engine_criterion_agreement")), _fmt_metric(am.get("engine_criterion_agreement"))),
        ("LLM-only per-criterion agreement", _fmt_metric(bm.get("llm_only_criterion_agreement")), _fmt_metric(am.get("llm_only_criterion_agreement"))),
        ("Engine gap-fill rate (INSUFFICIENT -> ELIGIBLE)", _fmt_metric(bm.get("engine_gap_fill_rate")), _fmt_metric(am.get("engine_gap_fill_rate"))),
        ("LLM-only gap-fill rate (INSUFFICIENT -> ELIGIBLE)", _fmt_metric(bm.get("llm_only_gap_fill_rate")), _fmt_metric(am.get("llm_only_gap_fill_rate"))),
        ("Out-of-scope refusal rate (old 30 queries)", _fmt_metric(bm.get("out_of_scope_refusal_rate")), _fmt_metric(am.get("out_of_scope_old30_refusal_rate"))),
        ("Out-of-scope refusal rate (new unseen 20 queries)", "N/A (not in initial run)", _fmt_metric(am.get("out_of_scope_new20_refusal_rate"))),
        ("Out-of-scope refusal rate (combined all evaluated)", _fmt_metric(bm.get("out_of_scope_refusal_rate")), _fmt_metric(am.get("out_of_scope_refusal_rate"))),
    ]

    lines = [
        "# E4 Before vs. After Bug Fixes Comparison",
        "",
        "> **Methodological Disclosure:** These fixes were implemented **after observing failures** in the initial E4 run (`seed=42`, archived in `results/e4_before/`). Each engine and oracle fix was derived directly from the verbatim policy text in `backend/healthcare_schemes.json` (`scheme_C01`, `scheme_C04`, `scheme_TN01`) and out-of-scope routing guards in `backend/app/rag/pipeline.py`, then re-evaluated on a newly generated boundary-sampled profile set (`seed=123`) plus 20 newly written unseen out-of-scope state-scheme queries (`results/e4_after/`).",
        "",
        "| Metric | Before (`seed=42`, `n=800`, 30 OOS) | After (`seed=123`, `n=800`, 30+20 OOS) |",
        "| :--- | :--- | :--- |",
    ]
    for label, b_str, a_str in rows:
        lines.append(f"| {label} | {b_str} | {a_str} |")

    lines.extend([
        "",
        "## Root-Cause Summary (See `results/FIX_LOG.md` for verbatim policy quotes)",
        "1. **Out-of-scope refusal (`19/30` -> post-fix old 30 & unseen 20):** Added an out-of-scope non-Tamil-Nadu Indian state scheme entity/pattern guard BEFORE umbrella alias matching (`\"jan arogya\"`, `\"swasthya\"`, `\"health insurance\"`) and enforced `resolve_scheme_context` BEFORE Workflow 0 (`MULTI_SCHEME_ELIGIBILITY_QUERY`), plus word-boundary matching so `\"ran\"` (`scheme_C06`) no longer false-matches inside `\"insuRANce\"`.",
        "2. **`scheme_C01` (AB-PMJAY):** Removed hardcoded ₹120,000 / ₹500,000 numeric proxies from both engine and oracle when text states SECC 2011 with no single universal income ceiling (`UNKNOWN`, never numeric `FAIL`).",
        "3. **`scheme_C04` (ESIC):** Annualized `₹21,000 per month` (`₹252,000/yr`) and `₹25,000 per month` (`₹300,000/yr`), applying the higher ceiling only when `disability_status == \"Yes\"`.",
        "4. **`scheme_TN01` (CMCHIS):** Enforced strict `< 120000` in both engine and oracle per verbatim wording `\"Less than ₹120000 per family per year\"`.",
    ])

    out = RESULTS_DIR / "e4_before_after.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {out}")


if __name__ == "__main__":
    write_comparison()
