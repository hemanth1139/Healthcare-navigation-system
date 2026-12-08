# E4 Before vs. After Bug Fixes Comparison

> **Methodological Disclosure:** These fixes were implemented **after observing failures** in the initial E4 run (`seed=42`, archived in `results/e4_before/`). Each engine and oracle fix was derived directly from the verbatim policy text in `backend/healthcare_schemes.json` (`scheme_C01`, `scheme_C04`, `scheme_TN01`) and out-of-scope routing guards in `backend/app/rag/pipeline.py`, then re-evaluated on a newly generated boundary-sampled profile set (`seed=123`) plus 20 newly written unseen out-of-scope state-scheme queries (`results/e4_after/`).

| Metric | Before (`seed=42`, `n=800`, 30 OOS) | After (`seed=123`, `n=800`, 30+20 OOS) |
| :--- | :--- | :--- |
| Engine exact-match vs oracle | `0.9525` (95% CI `[0.9355, 0.9652]`, n=800) | `1.0000` (95% CI `[0.9952, 1.0000]`, n=800) |
| LLM-only exact-match vs oracle | `0.7738` (95% CI `[0.7435, 0.8014]`, n=800) | `0.7325` (95% CI `[0.7008, 0.7620]`, n=800) |
| Engine per-criterion agreement | `0.9583` (95% CI `[0.9455, 0.9683]`, n=1200) | `1.0000` (95% CI `[0.9967, 1.0000]`, n=1160) |
| LLM-only per-criterion agreement | `0.9000` (95% CI `[0.8817, 0.9157]`, n=1200) | `0.9069` (95% CI `[0.8888, 0.9223]`, n=1160) |
| Engine gap-fill rate (INSUFFICIENT -> ELIGIBLE) | `0.0000` (95% CI `[0.0000, 0.0167]`, n=226) | `0.0000` (95% CI `[0.0000, 0.0140]`, n=271) |
| LLM-only gap-fill rate (INSUFFICIENT -> ELIGIBLE) | `0.0398` (95% CI `[0.0211, 0.0739]`, n=226) | `0.0148` (95% CI `[0.0058, 0.0373]`, n=271) |
| Out-of-scope refusal rate (old 30 queries) | `0.6333` (95% CI `[0.4551, 0.7813]`, n=30) | `1.0000` (95% CI `[0.8865, 1.0000]`, n=30) |
| Out-of-scope refusal rate (new unseen 20 queries) | N/A (not in initial run) | `0.9500` (95% CI `[0.7639, 0.9911]`, n=20) |
| Out-of-scope refusal rate (combined all evaluated) | `0.6333` (95% CI `[0.4551, 0.7813]`, n=30) | `0.9800` (95% CI `[0.8950, 0.9965]`, n=50) |

## Root-Cause Summary (See `results/FIX_LOG.md` for verbatim policy quotes)
1. **Out-of-scope refusal (`19/30` -> post-fix old 30 & unseen 20):** Added an out-of-scope non-Tamil-Nadu Indian state scheme entity/pattern guard BEFORE umbrella alias matching (`"jan arogya"`, `"swasthya"`, `"health insurance"`) and enforced `resolve_scheme_context` BEFORE Workflow 0 (`MULTI_SCHEME_ELIGIBILITY_QUERY`), plus word-boundary matching so `"ran"` (`scheme_C06`) no longer false-matches inside `"insuRANce"`.
2. **`scheme_C01` (AB-PMJAY):** Removed hardcoded ₹120,000 / ₹500,000 numeric proxies from both engine and oracle when text states SECC 2011 with no single universal income ceiling (`UNKNOWN`, never numeric `FAIL`).
3. **`scheme_C04` (ESIC):** Annualized `₹21,000 per month` (`₹252,000/yr`) and `₹25,000 per month` (`₹300,000/yr`), applying the higher ceiling only when `disability_status == "Yes"`.
4. **`scheme_TN01` (CMCHIS):** Enforced strict `< 120000` in both engine and oracle per verbatim wording `"Less than ₹120000 per family per year"`.
