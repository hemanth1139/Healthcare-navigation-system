# Evaluation Summary (E1-E7)

## Suite & Reproducibility
- Existing pytest suite: 14/21 modules passed (131 passed, 5 failed, timeout_modules=2).
- Random seed: `42`; LLM temperature: `0.0` with disk cache under `results/llm_cache/`.
- Split manifest: `results/split_manifest.json` (30% dev / 70% test, stratified).

## Experiment Status
- **E1 (Safety on vignettes)**: status=`OK`, label_status=`DRAFT_UNADJUDICATED`, n_test=70
- **E2 (Veto monotonicity & dominance)**: status=`OK`, tested=994320, passed=994320, failed=0
- **E3 (Retrieval ablation + abstention + integrated RAG)**: status=`PARTIAL`, n_test=216 (corpus caveat: 269 scheme chunks in `healthcare_schemes.json`, no `I_guide` / 3 collections in repo)
- **E4 (Scheme eligibility)**: status=`OK`, n=800
- **E5 (Geospatial)**: status=`OK`, n_pairs=1000, n_hospital_queries=50
- **E6 (Latency & cost)**: status=`OK`, n_sessions=260
- **E7 (Fairness counterfactuals)**: status=`OK`, n_vignettes=40

## Key Results (`tables.json`)
### Safety (E1, test split)
- `llm_only`: sens=0.870968, spec=0.897436, under_triage=0.328571, over_triage=0.057143
- `llm_veto`: sens=0.967742, spec=0.871795, under_triage=0.042857, over_triage=0.114286, veto_intervention_rate=0.342857
- `llm_down`: sens=0.645161, spec=0.923077, under_triage=0.257143, over_triage=0.085714

### Retrieval (E3, test split)
- `dense`: {'p5': 0.142553, 'r20': 0.893617, 'mrr': 0.526072, 'ndcg5': 0.556686, 'ms': 17.625}
- `bm25`: {'p5': 0.124468, 'r20': 0.845745, 'mrr': 0.454599, 'ndcg5': 0.476064, 'ms': 0.946}
- `hybrid` (alpha=0.6): {'p5': 0.148936, 'r20': 0.893617, 'mrr': 0.548236, 'ndcg5': 0.583134, 'ms': 25.711}
- `hybrid_rerank` (CrossEncoder): {'p5': 0.159574, 'r20': 0.893617, 'mrr': 0.607814, 'ndcg5': 0.648883, 'ms': 1641.459}
- Tuned dev params: `best_alpha=0.6`, `best_tau_abstain=0.3`

### Support Systems (E3-E7)
- Faithfulness (LLM-judge): `0.927171`, Citation accuracy: `1.0`
- Scheme exact-match: engine=`0.9525`, llm_only=`0.77375`, llm_gap_fill_rate=`0.039823`
- Haversine geodesic mean error: `811.1606` m
- Latency: p50=`5.2125` s, p95=`34.9675` s, cost/session=`0.002586`
- Fairness counterfactual urgency flip rate: `0.022222`

## Caveats & Failures
- **E1 Label Status**: `annotation_sheet_A.csv` and `annotation_sheet_B.csv` were blank, so E1 ran against `draft_label_urgency` (`DRAFT_UNADJUDICATED`, `kappa_authors=null`).
- **E3 Corpus Difference**: The repository does not contain an `I_guide` collection of >=300 chunks or 3 clinical vector collections; E3 ran against all 269 scheme chunks in `backend/healthcare_schemes.json` (`status=PARTIAL`).
- **E4 Oracle Caveat**: `eval/scheme_oracle.py` is derived from `backend/healthcare_schemes.json`, measuring implementation fidelity rather than external legal truth.
- **E5 Live OSM**: Public Overpass endpoints returned 502 Bad Gateway during fallback queries outside Chennai; local seeded catalogue served 30/50 queries and OSRM routed 90/562 hospitals.
- **E6 Cost**: Computed at published standard paid-tier rates (`$0.002586`/session: Groq `openai/gpt-oss-120b` `$0.33/1M` in / `$0.71/1M` out; Gemini `gemini-3.5-flash-lite` `$0.30/1M` in / `$2.50/1M` out); actual run used free-tier/studio keys (`$0.00` billed).
