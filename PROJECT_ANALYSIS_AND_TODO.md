# Healthcare Navigation System — Remaining Project Issues, `report.md` Updates & Action Plan

**Updated:** 2026-12-04  
**Scope:** Remaining open bugs, environment/data steps, `report.md` & documentation updates, and pending roadmap items across `backend/` and `frontend/`.

---

## 1. Remaining Open Bugs & Issues

### Backend & Data

| # | Location | Open Issue | Impact |
|---|---|---|---|
| 1 | [backend/app/rag/vector_store/vector_store.json](backend/app/rag/vector_store/vector_store.json) | Still holds the old 14 chunks (3 schemes + 2 mock test patient docs) until `seed_schemes.py` / `reembed_schemes.py` is run locally in Python. | 17 schemes currently lack vector embeddings in `vector_store.json`; `test_vector_store_all_20_schemes_indexed` will fail until re-seeded. |
| 2 | [backend/tests/test_final_audit_fixes.py](backend/tests/test_final_audit_fixes.py#L58) | Line 58 asserts 768-d embeddings while `EmbeddingService` prioritizes 384-d `all-MiniLM-L6-v2` (if `sentence-transformers` is installed). | Embedding dimension test may fail depending on which embedding provider runs first. |
| 3 | [backend/app/agents/triage_agent.py](backend/app/agents/triage_agent.py#L787) vs [backend/app/services/conversation_service.py](backend/app/services/conversation_service.py#L155) | `run_triage_agent` still enforces `if assistant_questions < 4 and not is_emergency: needs_more_info = True`, conflicting with the comment in `conversation_service.py` about not forcing 4 questions. | Inconsistent turn-completion control between agent and service. |
| 4 | [backend/app/config.py](backend/app/config.py#L27) & [backend/app/main.py](backend/app/main.py#L81) | `SECRET_KEY` still defaults to `"CHANGE_THIS_SECRET_KEY_IN_PRODUCTION"` without a production startup guard; `main.py` seeds `sarah@example.com` while `README.md` documents `demo@healthcare.com`. | Security risk if deployed with default key + inconsistent demo credentials. |
| 5 | [backend/app/services/document_service.py](backend/app/services/document_service.py#L150-L157) & [backend/app/services/record_service.py](backend/app/services/record_service.py#L41-L44) | Uploaded `.png`/`.jpg`/`.docx` files fall back to `file_content.decode("utf-8", errors="ignore")` or a stub sentence (no OCR / `python-docx` parser). | Uploaded image cards or Word docs cannot actually be parsed by RAG. |

### Frontend

| # | Location | Open Issue | Impact |
|---|---|---|---|
| 1 | [frontend/components/chat/ChatWindow.tsx](frontend/components/chat/ChatWindow.tsx) & [frontend/components/chat/ConversationStartCard.tsx](frontend/components/chat/ConversationStartCard.tsx) | `/chat/[conversationId]` still uses `mockChatApi` instead of the real backend (`/api/v1/conversations`). | Legacy mock path still active if visited directly. |
| 2 | [frontend/components/schemes/SchemeQueryPanel.tsx](frontend/components/schemes/SchemeQueryPanel.tsx#L7) | Still imports `USE_MOCK_API` / `mockProfileData` and uses a different open-ended intake modal than [frontend/app/(dashboard)/schemes/page.tsx](frontend/app/(dashboard)/schemes/page.tsx). | Inconsistent intake behavior between `/schemes` and `/schemes/[id]`. |
| 3 | [frontend/app/(dashboard)/specialists/page.tsx](frontend/app/(dashboard)/specialists/page.tsx#L29) | `hospitalCount` values per specialist (`14`, `9`, `12`, etc.) are hardcoded constants instead of querying the hospitals API. | Displayed facility counts do not reflect actual database hospitals. |

---

## 2. Updates Needed in `report.md` & Project Docs

1. **Update [report.md](report.md) to match the current codebase:**
   - **Part 1 step 8 & Part 2 ("Missing in the live path"):** Note that `PredictionService.run_prediction` and `ConversationService.send_message` now invoke `predict_disease` via `clinical_safety.py` as a non-overridable safety gate and persist `differential` when matched (no longer hardcoded to `"AI Symptom Assessment"` + `[]` for rule-matched cases).
   - **Priority 1 & Priority 2 statuses:** Update items already implemented locally (reattached safety rules, patient vector isolation, `COVERAGE_QUERY` fix, actionability fields `portal_url` / `guidelines_url` / `how_to_apply_steps`, and differential display) and mark what still requires runtime verification (venv setup, DB migration, `vector_store.json` re-seed, and `pytest` + `npm run build` runs).
2. **Update [complete_module_justification_and_evaluation.md](complete_module_justification_and_evaluation.md):**
   - Replace claims that Gemini 2.5 Flash runs symptom intake (live triage uses Groq `GROQ_MODEL`), that Google Places API is used for hospitals (code uses OpenStreetMap/Nominatim/OSRM), and remove/qualify unmeasured 100% triage claims until a frozen gold-set benchmark is run.
3. **Update [README.md](README.md):**
   - Fix documented demo credentials (`sarah@example.com` vs `demo@healthcare.com`) and incorrect endpoint paths (`POST /schemes/query/continue` → `POST /schemes/eligibility/continue`; `POST /documents/upload` → `POST /documents`; `GET /predictions` → `GET /predictions/{conversation_id}` and `GET /predictions/by-id/{prediction_id}`).

---

## 3. Remaining Action Plan (Prioritized)

### Priority 0 — Local Setup, Re-Seeding & Build/Test Verification

- [ ] **Create Python virtual environment & install dependencies**
  ```powershell
  cd backend
  python -m venv venv
  .\venv\Scripts\activate
  pip install -r requirements.txt
  ```
- [ ] **Run DB migrations & re-seed all 20 schemes + 269 vectors**
  ```powershell
  alembic upgrade head
  python scripts/seed_schemes.py
  ```
  *(Rebuilds `vector_store.json` across all 20 schemes with zero mock patient chunks.)*
- [ ] **Fix embedding dimension test in [backend/tests/test_final_audit_fixes.py](backend/tests/test_final_audit_fixes.py#L58) and run full `pytest`**
  - Verify [test_rule_engine_integration.py](backend/tests/test_rule_engine_integration.py), [test_scheme_rag_actionability.py](backend/tests/test_scheme_rag_actionability.py), [test_symptom_triage_clinical.py](backend/tests/test_symptom_triage_clinical.py), [test_schemes_rag_all_20.py](backend/tests/test_schemes_rag_all_20.py), and [test_documents.py](backend/tests/test_documents.py).
- [ ] **Verify Frontend dependencies & production build**
  ```powershell
  cd frontend
  npm install
  npm run build
  ```
- [ ] **Enforce production `SECRET_KEY` check**
  - Fail startup in [backend/app/main.py](backend/app/main.py) / [backend/app/config.py](backend/app/config.py) if `APP_ENV == "production"` and `SECRET_KEY == "CHANGE_THIS_SECRET_KEY_IN_PRODUCTION"`.

---

### Priority 1 — Remaining RAG Pipeline Enhancements

- [ ] **Add Cross-Encoder Reranking & Retrieval Abstain Tuning**
  - Add a cross-encoder reranker (e.g., `cross-encoder/ms-marco-MiniLM-L-6-v2` if RAM budget allows) over top-20 hybrid candidates to select top-5 chunks in [backend/app/rag/pipeline.py](backend/app/rag/pipeline.py), plus an explicit abstain response when both semantic and lexical overlap are below threshold.
- [ ] **Upgrade Uploaded Document Extraction ([backend/app/services/document_service.py](backend/app/services/document_service.py))**
  - Add `.docx` parsing (`python-docx`) and OCR / Gemini multimodal text extraction for `.png`/`.jpg` uploaded cards/certificates instead of UTF-8 byte decoding.

---

### Priority 2 — Symptom Triage, Guardrails & Cross-Module Integration

- [ ] **Live Triage Safety Evaluation Suite (`tests/test_live_triage_safety.py`)**
  - Build a frozen golden JSON set (30+ emergency and 30+ non-emergency multi-turn transcripts) and run it through `ConversationService.send_message` / `run_triage_agent` (both Groq live/recorded and offline FSM) to measure **emergency sensitivity, specificity, denial handling, and turn-1 guard**.
- [ ] **Wire `GuardrailAgent` into Live Chat & Scheme Queries**
  - Call `GuardrailAgent.validate_query()` (or a fast deterministic + optional LLM guardrail) inside `ConversationService.send_message` and `SchemeService.query_scheme`, rather than leaving [guardrail_agent.py](backend/app/agents/guardrail_agent.py) only as a standalone `/guardrails` endpoint.
- [ ] **Add Structured Clinical Slots (`slots` object)**
  - Extend [triage_agent.py](backend/app/agents/triage_agent.py) JSON output, mock FSM, `AgentState` ([graph.py](backend/app/agents/graph.py)), and `symptom_vector` ([prediction_service.py](backend/app/services/prediction_service.py)) to capture typed fields: `onset`, `duration`, `progression` (`worsening`/`improving`/`stable`), `severity_scale` (`1–10`), `associated`, `negatives`.
  - Add contradiction checks (e.g., pain `9/10` or `"worst headache of my life"` cannot remain `"mild"`).
  - Align the `"4 questions"` rule between [triage_agent.py](backend/app/agents/triage_agent.py#L787) and [conversation_service.py](backend/app/services/conversation_service.py#L155).
- [ ] **Post-Triage Scheme Suggestion Hook (Clean Separation)**
  - After a symptom assessment completes, optionally query `SchemeService` / `filter_schemes_by_profile` using the user's **profile + recommended specialty + urgency** (e.g., trauma → *Nammai Kaakkum 48*; surgery/hospitalization → *CMCHIS / PM-JAY*; maternity → *MRMBS / PMMVY / JSY*) — keeping scheme retrieval strictly separate from clinical reasoning.
- [ ] **Profile-Based Clinical Risk Modifiers & History Comparison**
  - Use `patient_ctx` (age, pregnancy, chronic conditions, medications, allergies) in [clinical_safety.py](backend/app/services/clinical_safety.py) for deterministic risk escalation (not just prompt text).
  - Add episode-to-episode symptom comparison in `/history`.
- [ ] **Clean Up Dead / Mock Code**
  - Decide whether to integrate or remove orphaned [severity_agent.py](backend/app/agents/severity_agent.py) and [specialist_agent.py](backend/app/agents/specialist_agent.py).
  - Replace `mockChatApi` in [ChatWindow.tsx](frontend/components/chat/ChatWindow.tsx) / redirect `/chat/[conversationId]` → `/symptom-chat`.
  - Align [SchemeQueryPanel.tsx](frontend/components/schemes/SchemeQueryPanel.tsx) with `/schemes/page.tsx` (remove `mockProfileData` dependency).
  - Wire [specialists/page.tsx](frontend/app/(dashboard)/specialists/page.tsx) facility counts to live DB counts.

---

### Priority 3 & 4 — Evaluation Harness, Official PDF Ingestion & Docs Sync

- [ ] **Build a Frozen RAG Gold Evaluation Set (100+ Queries)**
  - Measure and track: `Precision@5`, `Recall@5`, `MRR`, `NDCG@5`, `Eligibility Exact-Match` vs. `healthcare_schemes.json`, `Citation Accuracy`, `Hallucination Rate` (invented income limits/steps/URLs), and `Abstain Accuracy` on out-of-scope queries.
  - Gate CI builds on zero regression in emergency-scheme routing and eligibility PASS/FAIL logic.
- [ ] **Real Official Document Ingest + Versioning + Parent-Child Chunking**
  - Replace synthetic paraphrased chunks with official PM-JAY / CMCHIS / TN Health PDFs/HTML tagged with `scheme_id`, `government_level`, `verified_on`, and `page_number`.
  - Use parent-child chunking so eligibility criteria & package tables are retrieved cleanly without splitting rows.
- [ ] **Optional Separate Medical Guideline Corpus (Third Index)**
  - Only if you want clinical symptom explanations grounded in citations: create a dedicated `guidelines` index (WHO/ICMR/MoHFW), strictly isolated from `schemes` and `user_docs`.
- [ ] **Synchronize Documentation**
  - Apply the updates listed in Section 2 to [report.md](report.md), [complete_module_justification_and_evaluation.md](complete_module_justification_and_evaluation.md), and [README.md](README.md).
