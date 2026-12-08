"""Build results/tables.json and results/SUMMARY.md from all experiment outputs."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Optional

from eval.common import RESULTS_DIR, ensure_dirs


def _load_json(name: str) -> Optional[Dict[str, Any]]:
    p = RESULTS_DIR / name
    if not p.exists():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


def _mval(doc: Optional[Dict[str, Any]], key: str) -> Any:
    if not doc:
        return None
    m = (doc.get("metrics") or {}).get(key)
    if isinstance(m, dict):
        return m.get("value")
    return None


def _load_latest_pytest() -> tuple[Dict[str, Any], str]:
    pt_summary = _load_json("pytest_summary.json")
    pt_after = _load_json("pytest_after.json")
    if pt_summary and pt_after:
        if str(pt_after.get("generated_at") or "") > str(pt_summary.get("generated_at") or ""):
            return pt_after, "pytest_after.json"
        return pt_summary, "pytest_summary.json"
    if pt_summary:
        return pt_summary, "pytest_summary.json"
    if pt_after:
        return pt_after, "pytest_after.json"
    return {}, "pytest_summary.json"


def _load_e4() -> tuple[Optional[Dict[str, Any]], Optional[Dict[str, Any]]]:
    e4_after = _load_json("e4_after/e4_metrics.json")
    e4_top = _load_json("e4_metrics.json")
    e4_before = _load_json("e4_before/e4_metrics.json")
    return (e4_after or e4_top), e4_before


def build_tables() -> Dict[str, Any]:
    ensure_dirs()
    e1 = _load_json("e1_metrics.json")
    e2 = _load_json("e2_property_test.json")
    e3 = _load_json("e3_metrics.json")
    e3_faith = _load_json("e3_faithfulness_metrics.json")
    e4, e4_before = _load_e4()
    e5 = _load_json("e5_metrics.json")
    e6 = _load_json("e6_metrics.json")
    e7 = _load_json("e7_metrics.json")

    def safety_mode(mode: str) -> Dict[str, Any]:
        if not e1 or mode not in (e1.get("by_mode_test") or {}):
            return {"sensitivity": None, "specificity": None, "under_triage": None, "over_triage": None}
        bm = e1["by_mode_test"][mode]
        out: Dict[str, Any] = {
            "sensitivity": (bm.get("emergency_sensitivity") or {}).get("value"),
            "specificity": (bm.get("emergency_specificity") or {}).get("value"),
            "under_triage": (bm.get("under_triage_rate") or {}).get("value"),
            "over_triage": (bm.get("over_triage_rate") or {}).get("value"),
        }
        ece_obj = bm.get("ece_10bins")
        if ece_obj is None:
            ece_obj = (e1.get("metrics") or {}).get(f"{mode}__ece_10bins")
        if isinstance(ece_obj, dict) and "value" in ece_obj:
            out["ece_10bins"] = ece_obj.get("value")
        return out

    def ret_cfg(cfg: str, src_key: str = "ablation_test") -> Dict[str, Any]:
        if not e3 or cfg not in (e3.get(src_key) or {}):
            return {"p5": None, "r20": None, "mrr": None, "ndcg5": None, "ms": None}
        ab = e3[src_key][cfg]
        return {
            "p5": ab.get("p5"),
            "r20": ab.get("r20"),
            "mrr": ab.get("mrr"),
            "ndcg5": ab.get("ndcg5"),
            "ms": ab.get("mean_ms"),
        }

    faithfulness_val = _mval(e3_faith, "entailed_rate_excl_absence")
    if faithfulness_val is None:
        faithfulness_val = _mval(e3, "integrated_faithfulness")

    tables: Dict[str, Any] = {
        "table_safety": {
            "llm_only": safety_mode("llm_only"),
            "llm_veto": safety_mode("llm_veto"),
            "llm_down": safety_mode("llm_down"),
            "veto_intervention_rate": (
                ((e1 or {}).get("by_mode_test") or {}).get("llm_veto", {}).get("veto_intervention_rate", {}).get("value")
            ),
        },
        "table_retrieval": {
            "dense": ret_cfg("dense"),
            "bm25": ret_cfg("bm25"),
            "hybrid": ret_cfg("hybrid"),
            "hybrid_rerank": ret_cfg("hybrid_rerank"),
        },
        "table_support": {
            "faithfulness": faithfulness_val,
            "citation_accuracy": _mval(e3, "integrated_citation_accuracy"),
            "scheme_engine_exact": _mval(e4, "engine_exact_match"),
            "scheme_llm_exact": _mval(e4, "llm_only_exact_match"),
            "scheme_llm_gap_fill_rate": _mval(e4, "llm_only_gap_fill_rate"),
            "haversine_error_m_mean": _mval(e5, "haversine_error_m_mean"),
            "latency_p50_s": _mval(e6, "end_to_end_p50_s"),
            "latency_p95_s": _mval(e6, "end_to_end_p95_s"),
            "cost_per_session_usd": _mval(e6, "cost_per_session_usd"),
            "fairness_flip_rate": _mval(e7, "overall_flip_rate"),
        },
        "kappa_authors": (e1 or {}).get("kappa_authors"),
        "e2": {
            "tested": (e2 or {}).get("tested"),
            "passed": (e2 or {}).get("passed"),
        },
        "best_alpha": (e3 or {}).get("best_alpha"),
        "best_tau_abstain": (e3 or {}).get("best_tau_abstain"),
    }

    if e4_before:
        tables["e4_pre_post"] = {
            "before": {
                "n": e4_before.get("n"),
                "engine_exact_match": _mval(e4_before, "engine_exact_match"),
                "llm_only_exact_match": _mval(e4_before, "llm_only_exact_match"),
                "llm_only_gap_fill_rate": _mval(e4_before, "llm_only_gap_fill_rate"),
                "out_of_scope_refusal_rate": _mval(e4_before, "out_of_scope_refusal_rate"),
            },
            "after": {
                "n": (e4 or {}).get("n"),
                "engine_exact_match": _mval(e4, "engine_exact_match"),
                "llm_only_exact_match": _mval(e4, "llm_only_exact_match"),
                "llm_only_gap_fill_rate": _mval(e4, "llm_only_gap_fill_rate"),
                "out_of_scope_refusal_rate": _mval(e4, "out_of_scope_refusal_rate"),
                "out_of_scope_old30_refusal_rate": _mval(e4, "out_of_scope_old30_refusal_rate"),
                "out_of_scope_new20_refusal_rate": _mval(e4, "out_of_scope_new20_refusal_rate"),
            },
        }

    if e3 and isinstance(e3.get("guideline_ablation_test"), dict):
        tables["table_guideline_retrieval"] = {
            cfg_k: ret_cfg(cfg_k, src_key="guideline_ablation_test")
            for cfg_k in e3["guideline_ablation_test"]
            if isinstance(e3["guideline_ablation_test"].get(cfg_k), dict)
        }

    (RESULTS_DIR / "tables.json").write_text(json.dumps(tables, indent=2), encoding="utf-8")
    return tables


def write_summary(tables: Dict[str, Any]) -> None:
    pt, pt_source = _load_latest_pytest()
    e1 = _load_json("e1_metrics.json") or {}
    e2 = _load_json("e2_metrics.json") or {}
    e2_raw = _load_json("e2_property_test.json") or {}
    e3 = _load_json("e3_metrics.json") or {}
    e3_faith = _load_json("e3_faithfulness_metrics.json") or {}
    e4_loaded, e4_before = _load_e4()
    e4 = e4_loaded or {}
    e5 = _load_json("e5_metrics.json") or {}
    e6 = _load_json("e6_metrics.json") or {}
    e7 = _load_json("e7_metrics.json") or {}

    ts = tables["table_safety"]
    tr = tables["table_retrieval"]
    tsup = tables["table_support"]

    def _fmt_safety(mode: str, extra: str = "") -> str:
        m = ts[mode]
        ece_str = f", ece_10bins={m['ece_10bins']}" if "ece_10bins" in m else ""
        return (
            f"- `{mode}`: sens={m['sensitivity']}, spec={m['specificity']}, "
            f"under_triage={m['under_triage']}, over_triage={m['over_triage']}{ece_str}{extra}"
        )

    e3_status = e3.get("status")
    e3_notes = e3.get("notes") or ""
    e3_status_suffix = f" ({e3_notes})" if (e3_status != "OK" and e3_notes) else ""

    faith_src = (
        "entailed_rate_excl_absence via e3_faithfulness_metrics.json"
        if _mval(e3_faith, "entailed_rate_excl_absence") is not None
        else "integrated_faithfulness via e3_metrics.json"
    )

    lines = [
        "# Evaluation Summary (E1-E7)",
        "",
        "## Suite & Reproducibility",
        f"- Existing pytest suite (`{pt_source}`): {pt.get('modules_passed')}/{pt.get('total_modules')} modules passed "
        f"({pt.get('tests_passed')} passed, {pt.get('tests_failed')} failed, timeout_modules={pt.get('modules_timeout')}).",
        "- Random seed: `42`; LLM temperature: `0.0` with disk cache under `results/llm_cache/`.",
        "- Split manifest: `results/split_manifest.json` (30% dev / 70% test, stratified).",
        "",
        "## Experiment Status",
        f"- **E1 (Safety on vignettes)**: status=`{e1.get('status')}`, label_status=`{e1.get('label_status')}`, kappa_authors=`{e1.get('kappa_authors')}`, n_test={e1.get('n')}",
        f"- **E2 (Veto monotonicity & dominance)**: status=`{e2.get('status')}`, tested={e2_raw.get('tested')}, passed={e2_raw.get('passed')}, failed={e2_raw.get('failed')}",
        f"- **E3 (Retrieval ablation + abstention + integrated RAG)**: status=`{e3_status}`, n_test={e3.get('n')}{e3_status_suffix}",
        f"- **E4 (Scheme eligibility)**: status=`{e4.get('status')}`, n={e4.get('n')}",
        f"- **E5 (Geospatial)**: status=`{e5.get('status')}`, n_pairs={e5.get('n')}, n_hospital_queries={(e5.get('hospital_search_stats') or {}).get('n_queries')}",
        f"- **E6 (Latency & cost)**: status=`{e6.get('status')}`, n_sessions={e6.get('n')}",
        f"- **E7 (Fairness counterfactuals)**: status=`{e7.get('status')}`, n_vignettes={e7.get('n')}",
        "",
        "## Key Results (`tables.json`)",
        "### Safety (E1, test split)",
        _fmt_safety("llm_only"),
        _fmt_safety("llm_veto", f", veto_intervention_rate={ts['veto_intervention_rate']}"),
        _fmt_safety("llm_down"),
        "",
        "### Retrieval (E3, test split)",
        f"- `dense`: {tr['dense']}",
        f"- `bm25`: {tr['bm25']}",
        f"- `hybrid` (alpha=0.6): {tr['hybrid']}",
        f"- `hybrid_rerank` (CrossEncoder): {tr['hybrid_rerank']}",
        f"- Tuned dev params: `best_alpha={tables['best_alpha']}`, `best_tau_abstain={tables['best_tau_abstain']}`",
    ]
    if isinstance(tables.get("table_guideline_retrieval"), dict):
        lines.append("- Guideline retrieval ablation (`I_guide`):")
        for g_cfg, g_vals in tables["table_guideline_retrieval"].items():
            lines.append(f"  - `{g_cfg}`: {g_vals}")
    lines.extend([
        "",
        "### Support Systems (E3-E7)",
        f"- Faithfulness (LLM-judge, {faith_src}): `{tsup['faithfulness']}`, Citation accuracy: `{tsup['citation_accuracy']}`",
        (
            f"- Scheme exact-match (`e4_after`): engine=`{tsup['scheme_engine_exact']}`, llm_only=`{tsup['scheme_llm_exact']}`, "
            f"llm_gap_fill_rate=`{tsup['scheme_llm_gap_fill_rate']}`, oos_refusal=`{_mval(e4, 'out_of_scope_refusal_rate')}` "
            f"(pre-fix `e4_before`: engine=`{_mval(e4_before, 'engine_exact_match')}`, oos_refusal=`{_mval(e4_before, 'out_of_scope_refusal_rate')}`)"
            if e4_before
            else f"- Scheme exact-match: engine=`{tsup['scheme_engine_exact']}`, llm_only=`{tsup['scheme_llm_exact']}`, llm_gap_fill_rate=`{tsup['scheme_llm_gap_fill_rate']}`"
        ),
        f"- Haversine geodesic mean error: `{tsup['haversine_error_m_mean']}` m",
        f"- Latency: p50=`{tsup['latency_p50_s']}` s, p95=`{tsup['latency_p95_s']}` s, cost/session=`{tsup['cost_per_session_usd']}`",
        f"- Fairness counterfactual urgency flip rate: `{tsup['fairness_flip_rate']}`",
        "",
        "## Caveats & Failures",
    ])

    # Dynamic E1 label-status caveat
    e1_label_status = e1.get("label_status")
    kappa_authors = e1.get("kappa_authors")
    if e1_label_status == "GOLD":
        lines.append(
            f"- **E1 Label Status**: `GOLD` (independent two-rater adjudication; linear-weighted `kappa_authors={kappa_authors}`)."
        )
    elif e1_label_status:
        lines.append(
            f"- **E1 Label Status**: `{e1_label_status}` (`kappa_authors={kappa_authors}`; evaluated against `draft_label_urgency` because two-rater annotation sheets were incomplete or unadjudicated)."
        )
    else:
        lines.append("- **E1 Label Status**: `e1_metrics.json` not yet available.")

    # Dynamic E3 corpus caveat
    if e3_status == "OK":
        lines.append(
            f"- **E3 Corpus Status**: `status=OK`. {e3_notes or 'Evaluated full configured retrieval and guideline corpora.'}"
        )
    elif e3_status:
        lines.append(
            f"- **E3 Corpus Status**: `status={e3_status}`. {e3_notes or 'Evaluated available corpus only.'}"
        )
    else:
        lines.append("- **E3 Corpus Status**: `e3_metrics.json` not yet available.")

    # Dynamic E3 faithfulness note
    if e3_faith:
        lines.append(
            f"- **E3 Faithfulness**: Cross-family judge `{e3_faith.get('judge_model')}` over `{e3_faith.get('n_claims')}` claims "
            f"(`entailed_rate_excl_absence={_mval(e3_faith, 'entailed_rate_excl_absence')}`)."
        )

    # Dynamic E4 oracle / pre-post caveat
    e4_errs = len(e4.get("errors") or [])
    if e4_before:
        lines.append(
            f"- **E4 Oracle & Pre/Post Caveat**: `eval/scheme_oracle.py` is derived from `backend/healthcare_schemes.json` "
            f"(measures implementation fidelity). Loaded post-fix `results/e4_after/e4_metrics.json` (`status={e4.get('status')}`, "
            f"llm_json_errors={e4_errs}, engine_exact=`{tsup['scheme_engine_exact']}`, oos_refusal=`{_mval(e4, 'out_of_scope_refusal_rate')}`) "
            f"alongside pre-fix `results/e4_before/e4_metrics.json` (`engine_exact={_mval(e4_before, 'engine_exact_match')}`, "
            f"oos_refusal=`{_mval(e4_before, 'out_of_scope_refusal_rate')}`)."
        )
    else:
        lines.append(
            f"- **E4 Oracle Caveat**: `eval/scheme_oracle.py` is derived from `backend/healthcare_schemes.json`, "
            f"measuring implementation fidelity rather than external legal truth (`status={e4.get('status')}`, errors={e4_errs})."
        )

    # Dynamic E5 OSM caveat
    hs = e5.get("hospital_search_stats") or {}
    if hs:
        lines.append(
            f"- **E5 Live OSM**: Seeded local catalogue served {hs.get('queries_with_hits')}/{hs.get('n_queries')} queries; "
            f"Overpass fallback fired {hs.get('overpass_fallback_fired')} times (live_hits={hs.get('overpass_live_hits')}); "
            f"OSRM routed {hs.get('osrm_road_route_hospitals')}/{hs.get('total_results_returned')} hospitals."
        )
    else:
        lines.append("- **E5 Live OSM**: `e5_metrics.json` not yet available.")

    # Dynamic E6 cost caveat
    lines.append(
        "- **E6 Cost**: Pricing fields in `eval/config.yaml` are `null`, so `cost_per_session_usd` is `null`."
        if tsup.get("cost_per_session_usd") is None
        else f"- **E6 Cost**: `${tsup['cost_per_session_usd']}`/session ({e6.get('notes') or 'computed at configured paid-tier rates'})."
    )

    # Dynamic Pytest caveat
    if pt:
        n_fail = pt.get("tests_failed") or 0
        n_err = pt.get("tests_errors") or 0
        n_to = pt.get("modules_timeout") or 0
        m_fail = pt.get("modules_failed") or 0
        if m_fail or n_fail or n_err or n_to:
            bad_mods = [m.get("module") for m in (pt.get("modules") or []) if m.get("status") != "PASS"]
            mod_note = f" [{', '.join(str(x) for x in bad_mods)}]" if bad_mods else ""
            lines.append(
                f"- **Pytest Suite (`{pt_source}`)**: {pt.get('modules_passed')}/{pt.get('total_modules')} modules passed "
                f"({pt.get('tests_passed')} passed, {n_fail} failed, {n_err} errors, timeout_modules={n_to}){mod_note}."
            )
        else:
            lines.append(
                f"- **Pytest Suite (`{pt_source}`)**: All {pt.get('modules_passed')}/{pt.get('total_modules')} modules passed "
                f"({pt.get('tests_passed')} passed, 0 failed, 0 timeouts)."
            )
    else:
        lines.append("- **Pytest Suite**: `pytest_summary.json` not found.")

    (RESULTS_DIR / "SUMMARY.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    tbl = build_tables()
    write_summary(tbl)
    print("Built tables.json and SUMMARY.md")
