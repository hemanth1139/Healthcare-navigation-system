"""
E6: Latency and Cost aggregation from instrumented timings & token logs across E1 and E3 integrated runs.
"""

from __future__ import annotations

import csv
import json
import statistics
from typing import Any, Dict, List, Optional

from eval.common import (
    RESULTS_DIR,
    compute_cost_usd,
    ensure_dirs,
    load_config,
    write_metrics_json,
)

STAGES = [
    "guardrail",
    "intake",
    "extraction",
    "rule_engine",
    "retrieval",
    "guideline_retrieval",
    "rerank",
    "guideline_rerank",
    "generation",
]


def _percentile(vals: List[float], q: float) -> Optional[float]:
    if not vals:
        return None
    s = sorted(vals)
    idx = min(len(s) - 1, max(0, int(q * len(s))))
    return round(s[idx], 3)


def _event_cost_usd(te: Dict[str, Any], cfg: Dict[str, Any]) -> Optional[float]:
    tin = te.get("tokens_in")
    tout = te.get("tokens_out")
    if tin is None and tout is None:
        return None
    feat = str(te.get("feature") or "")
    if feat == "symptom_assessment" and cfg.get("groq_price_per_1k_input") is not None:
        pin = float(cfg["groq_price_per_1k_input"])
        pout = float(cfg["groq_price_per_1k_output"])
        return ((tin or 0) / 1000.0) * pin + ((tout or 0) / 1000.0) * pout
    if feat != "symptom_assessment" and cfg.get("gemini_price_per_1k_input") is not None:
        pin = float(cfg["gemini_price_per_1k_input"])
        pout = float(cfg["gemini_price_per_1k_output"])
        return ((tin or 0) / 1000.0) * pin + ((tout or 0) / 1000.0) * pout
    return compute_cost_usd(tin, tout, cfg)


def run_e6() -> Dict[str, Any]:
    ensure_dirs()
    cfg = load_config()

    e1_raw_path = RESULTS_DIR / "e1_timings_raw.json"
    e3_raw_path = RESULTS_DIR / "e3_timings_raw.json"

    rows: List[Dict[str, Any]] = []
    stage_vals: Dict[str, List[float]] = {s: [] for s in STAGES}
    e2e_vals_ms: List[float] = []
    session_tokens_in: List[int] = []
    session_tokens_out: List[int] = []
    session_costs: List[Optional[float]] = []

    def ingest_file(path: Any, source_name: str) -> None:
        if not path.exists():
            return
        records = json.loads(path.read_text(encoding="utf-8"))
        for rec in records:
            # Skip llm_down mode for live LLM session cost/latency end-to-end unless noted; record stage rows for all
            mode = rec.get("mode", "llm_veto")
            sid = rec.get("id", "")
            tot_ms = rec.get("session_ms") if rec.get("session_ms") is not None else rec.get("total_ms")
            if tot_ms is not None and mode != "llm_down":
                e2e_vals_ms.append(float(tot_ms))

            by_stage: Dict[str, float] = {}
            for ev in rec.get("timings") or []:
                st = ev.get("stage")
                ms = float(ev.get("elapsed_ms", 0.0))
                if st in stage_vals:
                    stage_vals[st].append(ms)
                    by_stage[st] = by_stage.get(st, 0.0) + ms

            tin = 0
            tout = 0
            has_tok = False
            sess_cost = 0.0
            has_cost = False
            for te in rec.get("token_events") or []:
                if te.get("tokens_in") is not None:
                    tin += int(te["tokens_in"])
                    has_tok = True
                if te.get("tokens_out") is not None:
                    tout += int(te["tokens_out"])
                    has_tok = True
                ec = _event_cost_usd(te, cfg)
                if ec is not None:
                    sess_cost += ec
                    has_cost = True

            if mode != "llm_down" and has_tok:
                session_tokens_in.append(tin)
                session_tokens_out.append(tout)
                session_costs.append(round(sess_cost, 6) if has_cost else compute_cost_usd(tin, tout, cfg))

            rows.append({
                "source": source_name,
                "id": sid,
                "mode": mode,
                "guardrail_ms": round(by_stage.get("guardrail", 0.0), 3) if "guardrail" in by_stage else "",
                "intake_ms": round(by_stage.get("intake", 0.0), 3) if "intake" in by_stage else "",
                "extraction_ms": round(by_stage.get("extraction", 0.0), 3) if "extraction" in by_stage else "",
                "rule_engine_ms": round(by_stage.get("rule_engine", 0.0), 3) if "rule_engine" in by_stage else "",
                "retrieval_ms": round(by_stage.get("retrieval", 0.0), 3) if "retrieval" in by_stage else "",
                "guideline_retrieval_ms": round(by_stage.get("guideline_retrieval", 0.0), 3) if "guideline_retrieval" in by_stage else "",
                "rerank_ms": round(by_stage.get("rerank", 0.0), 3) if "rerank" in by_stage else "",
                "guideline_rerank_ms": round(by_stage.get("guideline_rerank", 0.0), 3) if "guideline_rerank" in by_stage else "",
                "generation_ms": round(by_stage.get("generation", 0.0), 3) if "generation" in by_stage else "",
                "end_to_end_ms": round(float(tot_ms), 3) if tot_ms is not None else "",
                "tokens_in": tin if has_tok else "",
                "tokens_out": tout if has_tok else "",
                "cost_usd": round(sess_cost, 6) if has_cost else (compute_cost_usd(tin, tout, cfg) if has_tok else ""),
            })

    ingest_file(e1_raw_path, "E1")
    ingest_file(e3_raw_path, "E3_integrated")

    if rows:
        with (RESULTS_DIR / "e6_timings.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)

    stage_stats: Dict[str, Any] = {}
    for st in STAGES:
        vals = stage_vals[st]
        stage_stats[st] = {
            "n": len(vals),
            "mean_ms": round(statistics.mean(vals), 3) if vals else None,
            "p50_ms": round(statistics.median(vals), 3) if vals else None,
            "p95_ms": _percentile(vals, 0.95),
        }

    p50_ms = round(statistics.median(e2e_vals_ms), 3) if e2e_vals_ms else None
    p95_ms = _percentile(e2e_vals_ms, 0.95)
    mean_ms = round(statistics.mean(e2e_vals_ms), 3) if e2e_vals_ms else None
    valid_costs = [c for c in session_costs if c is not None]
    mean_cost = round(statistics.mean(valid_costs), 6) if valid_costs else None

    metrics = {
        "end_to_end_mean_ms": {"value": mean_ms, "ci95": [None, None], "n": len(e2e_vals_ms)},
        "end_to_end_p50_s": {"value": round(p50_ms / 1000.0, 4) if p50_ms is not None else None, "ci95": [None, None], "n": len(e2e_vals_ms)},
        "end_to_end_p95_s": {"value": round(p95_ms / 1000.0, 4) if p95_ms is not None else None, "ci95": [None, None], "n": len(e2e_vals_ms)},
        "tokens_in_mean_per_session": {"value": round(statistics.mean(session_tokens_in), 2) if session_tokens_in else None, "ci95": [None, None], "n": len(session_tokens_in)},
        "tokens_out_mean_per_session": {"value": round(statistics.mean(session_tokens_out), 2) if session_tokens_out else None, "ci95": [None, None], "n": len(session_tokens_out)},
        "cost_per_session_usd": {"value": mean_cost, "ci95": [None, None], "n": len(valid_costs)},
    }

    status = "OK" if rows else "FAILED"
    errors = [] if rows else ["No timing rows found from E1 or E3_integrated."]
    write_metrics_json(
        "e6_metrics.json",
        experiment="E6",
        status=status,
        label_status="GOLD",
        n=len(e2e_vals_ms),
        split="all",
        metrics=metrics,
        notes="Provider-aware hypothetical paid-tier cost (Groq openai/gpt-oss-120b $0.33/1M in, $0.71/1M out; Gemini 3.5 Flash-Lite $0.30/1M in, $2.50/1M out). Actual evaluation spend used free-tier/studio keys ($0.00 billed). Disk-cached LLM hits can compress repeat-call latencies.",
        errors=errors,
        extra={"per_stage": stage_stats},
    )
    print(f"[E6] Done: n_e2e={len(e2e_vals_ms)}, p50={metrics['end_to_end_p50_s']['value']}s, p95={metrics['end_to_end_p95_s']['value']}s")
    return metrics


if __name__ == "__main__":
    run_e6()
