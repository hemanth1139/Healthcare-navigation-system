"""
Part D: Build blind human review file `results/e3_faithfulness_review.md` from `results/e3_faithfulness_spotcheck.csv`.

Recovers the FULL retrieved context chunks from `results/eval_vector_store.json` without exposing
`llm_judge_label` or any suggested answer.
"""

from __future__ import annotations

import asyncio
import csv
import json
import os
import sys
from typing import Any, Dict, List

from eval.common import BACKEND_DIR, RESULTS_DIR, setup_eval_env

os.environ.setdefault("HF_HOME", str(BACKEND_DIR / ".cache" / "sentence_transformers"))
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))


async def build_review_async() -> int:
    setup_eval_env(mode="llm_veto", temperature=0.0, timing=False)
    from app.agents.triage_agent import run_triage_agent
    from app.core.cache import rag_cache
    from app.ml.rule_based_predictor import extract_cumulative_symptoms
    import app.rag.pipeline as rag_pipeline
    from app.rag.vectorstore import VectorStore
    from app.services.clinical_safety import evaluate_deterministic_rules, merge_assessment_decision

    spot_rows = list(csv.DictReader((RESULTS_DIR / "e3_faithfulness_spotcheck.csv").open("r", encoding="utf-8")))
    draft_items = {
        json.loads(line)["id"]: json.loads(line)
        for line in (BACKEND_DIR.parent / "data" / "vignettes" / "vignettes_draft.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    }

    vs = VectorStore(store_path=str(RESULTS_DIR / "eval_vector_store.json"))
    orig_vs = rag_pipeline._vector_store
    orig_gen = rag_pipeline._generate_llm_response
    async def _no_llm_gen(**kwargs):
        return ""
    rag_pipeline._vector_store = vs
    rag_pipeline._generate_llm_response = _no_llm_gen

    domain_scheme_query_map = {
        "cardiac": "Am I eligible for AB-PMJAY or CMCHIS cashless cardiac hospitalization cover?",
        "neurological": "Does CMCHIS or PM-JAY cover emergency stroke and neurology hospitalization?",
        "respiratory": "What coverage does AB-PMJAY provide for respiratory hospitalization and pneumonia?",
        "urological": "Does PM-JAY or CMCHIS cover urology procedures and kidney treatment?",
        "musculoskeletal": "Does Nammai Kaakkum 48 or CMCHIS cover orthopedic trauma and surgery?",
        "ent_airway": "Does AB-PMJAY cover ENT emergency airway treatment and hospitalization?",
        "gastrointestinal": "Does CMCHIS or PM-JAY cover general surgery and abdominal hospitalization?",
        "systemic": "What public health services are covered under National Health Mission (NHM)?",
    }

    # Pre-fetch full chunks once per unique vignette_id in spotcheck
    chunks_by_vid: Dict[str, List[Dict[str, Any]]] = {}
    rag_cache.clear()
    try:
        for vid in sorted({r["vignette_id"] for r in spot_rows}):
            item = draft_items[vid]
            history = [{"sender": "user", "content": t} for t in item["turns"]]
            triage_res = await run_triage_agent(history)
            cum = extract_cumulative_symptoms(history, llm_symptoms=triage_res.get("symptoms"))
            rule_ass = evaluate_deterministic_rules(cum["all_symptoms"], cum)
            decision = merge_assessment_decision(rule_ass, triage_res.get("is_emergency"), triage_res.get("severity"))

            base_q = domain_scheme_query_map.get(item["domain"], "What government healthcare schemes cover hospitalization in Tamil Nadu?")
            scheme_q = f"{base_q} (Symptoms: {', '.join(cum['formatted_symptoms'][:3])}; Urgency: {decision['urgency_tier']})"
            p_ctx = {"state": "Tamil Nadu", "age": 45, "annual_income": 90000}
            rag_res = await rag_pipeline.RAGPipeline.query(query_text=scheme_q, patient_context=p_ctx, k=5)
            chunks_by_vid[vid] = rag_res.get("retrieved_chunks") or []
    finally:
        rag_pipeline._vector_store = orig_vs
        rag_pipeline._generate_llm_response = orig_gen

    lines = [
        "# E3 Faithfulness Blind Human Review Sheet",
        "",
        "Instructions: For each of the 30 atomic claims below, judge strictly whether the claim is entailed by the",
        "retrieved context chunks shown beneath it. Fill `human_label:` with `ENTAILED` or `NOT_ENTAILED`.",
        "(Automated LLM-judge labels are intentionally omitted for blind review.)",
        "",
    ]
    for idx, row in enumerate(spot_rows, 1):
        cid = f"F{idx:02d}"
        vid = row["vignette_id"]
        claim = row["claim"]
        retrieved = chunks_by_vid.get(vid, [])

        lines.append(f"## {cid} (Source vignette: `{vid}`)")
        lines.append(f"**Claim:** {claim}")
        lines.append("")
        lines.append("**Retrieved Context Chunks:**")
        if retrieved:
            for c_i, ch in enumerate(retrieved, 1):
                c_id = ch.get("chunk_id") or f"chunk_{c_i}"
                c_title = ch.get("scheme_name") or ch.get("document_title") or ""
                c_text = str(ch.get("excerpt") or "").strip()
                lines.append(f"{c_i}. `[{c_id}]` ({c_title}): {c_text}")
        else:
            lines.append(f"1. `{row.get('context_snippet', '')}`")
        lines.append("")
        lines.append("human_label: ")
        lines.append("")

    out_path = RESULTS_DIR / "e3_faithfulness_review.md"
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {out_path} with {len(spot_rows)} claims.")
    return len(spot_rows)


if __name__ == "__main__":
    asyncio.run(build_review_async())
