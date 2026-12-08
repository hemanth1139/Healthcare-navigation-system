# Repository Map (`h:\Healthcare-navigation-system`)

Generated directly from workspace inspection.

## 1. Core Symptom Intake, Extraction, Rules & Safety
- **LangGraph Triage Orchestrator**: `backend/app/agents/graph.py` (`AgentState`, `triage_node`, `triage_graph`, `execute_triage`)
- **Conversational Triage Agent & Offline FSM**: `backend/app/agents/triage_agent.py`
  - `SYSTEM_PROMPT`, `run_triage_agent` (calls Groq via `invoke_groq` with fallback to `_get_mock_triage_response`)
  - `_get_mock_triage_response` (deterministic multi-domain adaptive FSM for urinary, throat, MSK/knee, chest, abdominal, cough, dizziness, headache, fever, general)
  - `_recommend_specialists` (symptom-domain specialist referral)
- **Conversation Persistence & Turn Execution**: `backend/app/services/conversation_service.py` (`ConversationService.send_message`) and `backend/app/api/v1/conversations.py`
- **Symptom Extractor & Rule Engine**: `backend/app/ml/rule_based_predictor.py`
  - `SYMPTOM_SYNONYMS` (canonical controlled taxonomy), `normalize_symptom`, `normalize_symptom_list`, `extract_cumulative_symptoms`
  - `DISEASE_RULES` (23 clinical decision rules across `EMERGENCY`, `URGENT`, `NON_URGENT`, `ROUTINE`)
  - `predict_disease` (70% required / 30% supporting weighted confidence, sorted by urgency tier priority then score)
- **Clinical Safety / Veto Layer**: `backend/app/services/clinical_safety.py`
  - `evaluate_deterministic_rules`, `rule_engine_is_emergency`, `rule_engine_has_match`, `merge_assessment_decision`
  - `backend/app/services/prediction_service.py` (`PredictionService.run_prediction`)
- **Additional Agents**:
  - `backend/app/agents/guardrail_agent.py` (`GuardrailAgent.validate_query`, `NON_MEDICAL_KEYWORDS`) + `backend/app/api/v1/guardrails.py`
  - `backend/app/agents/severity_agent.py` (`run_severity_agent`)
  - `backend/app/agents/specialist_agent.py` (`recommend_specialist`)
  - `backend/app/agents/tips_agent.py`
- **LLM Router & Evaluation Hooks**:
  - `backend/app/core/llm.py` (`invoke_groq`, `invoke_gemini`, `_invoke_groq_model`, `_invoke_model`, `GROQ_CANDIDATE_MODELS`, `CANDIDATE_MODELS`)
  - `backend/app/core/eval_hooks.py` (`EVAL_SYMPTOM_MODE` in `{"llm_only", "llm_veto", "llm_down"}`, `EVAL_LLM_CACHE`, `EVAL_LLM_TEMPERATURE`, `EVAL_TIMING`)

## 2. RAG Pipeline, Retriever, Reranker & Abstention
- **Vector Store & BM25**: `backend/app/rag/vectorstore.py`
  - `VectorStore` (JSON-backed store at `backend/app/rag/vector_store/vector_store.json`; isolated per-user stores via `VectorStore.for_user_documents(profile_id)` under `user_docs/`)
  - `BM25Index`, `VectorStore.similarity_search` (cosine with BM25 fallback if top score < 0.3), `VectorStore.hybrid_search` (alpha-weighted min-max normalized cosine + BM25, with BM25 fallback if `max_vec < 0.3`)
  - Note: Production has 1 public vector store (`vector_store.json`, currently containing 14 chunks; `backend/healthcare_schemes.json` holds the full 269 chunks across 20 schemes) plus per-patient `user_docs/` stores. There is no `I_guide` collection or 3-collection clinical guideline store in this codebase.
- **Embeddings**: `backend/app/rag/embeddings.py` (`EmbeddingService`: SentenceTransformers `all-MiniLM-L6-v2` 384-d -> Gemini `gemini-embedding-001` -> `_pseudo_embed`)
- **RAG Pipeline, Reranker & Abstention**: `backend/app/rag/pipeline.py`
  - `RAGPipeline.query` (query classification `_classify_query_type`, scheme resolution `resolve_scheme_context`, hybrid search `alpha=0.6`, lexical rerank `0.65 * score + 0.35 * lexical_score`, `compress_context_with_citations`, `_generate_llm_response`)
  - Abstention / refusal / low-confidence logic: `SCHEME_NOT_SUPPORTED`, `UNRECOGNIZED_SCHEME`, `NO_EVIDENCE` (`INSUFFICIENT_INFORMATION`), `is_low_confidence` (`confidence < 0.45` for informational/coverage, `confidence < 0.65` for personal eligibility), `PROFILE_DATA_REQUIRED`
  - Note: No neural cross-encoder reranker exists in production `pipeline.py` (only lexical overlap reranking).

## 3. Scheme Eligibility Engine
- **Rule Engine**: `backend/app/rag/scheme_rules.py`
  - `evaluate_scheme_from_json`, `analyze_scheme`, `filter_schemes_by_profile`, `determine_intake_questions`, `assess_coverage_from_json`, `build_scheme_context_block`, `parse_age_bounds`, `parse_income_ceiling`
- **Dataset**: `backend/healthcare_schemes.json` (20 schemes: 11 Central Government `scheme_C01`..`scheme_C11`, 9 Tamil Nadu `scheme_TN01`..`scheme_TN09`, 269 chunks total)
- **Service & API**: `backend/app/services/scheme_service.py`, `backend/app/api/v1/schemes.py`

## 4. Hospital Finder & Geospatial Utilities
- **Hospital Service**: `backend/app/services/hospital_service.py` (`HospitalService.get_nearby_hospitals`, `match_specialty`, `SPECIALTY_TAXONOMY`, Tamil Nadu bounding box `8.0 <= lat <= 13.75`, `76.0 <= lon <= 80.4`)
- **OSM / Routing / Distance**: `backend/app/utils/maps.py`
  - `haversine_distance` (`R = 6371` km)
  - `resolve_tamil_nadu_district`
  - `OpenStreetMapService` (Overpass API fallback when local DB matches < 3)
  - `NominatimService` (geocoding / reverse geocoding)
  - `OSRMService` (`get_route`, `attach_travel_times` with kinematic `1.25x` / `24 km/h` fallback)
- **API & Seed Scripts**: `backend/app/api/v1/hospitals.py`, `backend/scripts/seed_chennai_hospitals.py`, `backend/scripts/seed_thandalam_demo_hospitals.py`

## 5. Pytest Suite (21 test modules in `backend/tests/`)
Note: The prompt mentioned 18 pytest modules; the repository actually contains **21** `test_*.py` modules:
1. `backend/tests/test_agents.py`
2. `backend/tests/test_auth.py`
3. `backend/tests/test_documents.py`
4. `backend/tests/test_final_audit_fixes.py`
5. `backend/tests/test_gemini_rotator.py`
6. `backend/tests/test_hospitals.py`
7. `backend/tests/test_hospitals_travel_time.py`
8. `backend/tests/test_phase9.py`
9. `backend/tests/test_phase10.py`
10. `backend/tests/test_predictions.py`
11. `backend/tests/test_profile.py`
12. `backend/tests/test_profile_eligibility.py`
13. `backend/tests/test_records.py`
14. `backend/tests/test_rule_engine_integration.py`
15. `backend/tests/test_rules.py`
16. `backend/tests/test_scheme_rag_actionability.py`
17. `backend/tests/test_schemes.py`
18. `backend/tests/test_schemes_rag_all_20.py`
19. `backend/tests/test_schemes_rag_resilience.py`
20. `backend/tests/test_symptom_assessment.py`
21. `backend/tests/test_symptom_triage_clinical.py`
