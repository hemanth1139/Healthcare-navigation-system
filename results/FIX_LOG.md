# Fix Log & Changelog

This log records all fixes made across **Part A** (Pytest suite), **Part B/C** (`E4` scheme engine & oracle), and **Task 3** (`E3` faithfulness evaluation).
No test expectations were fabricated or weakened merely to turn failures green; any test that still fails under current behavior is left failing and documented below.

---

## Part A: Pytest Suite Classification & Changes

**Before (`results/pytest_before.json`, 120s timeout/module):**
`13/21` modules passed, `6` failed, `2` timed out (`130` passed, `6` failed, `0` skipped, `2` errors).

**After (`results/pytest_after.json`, 120s timeout/module):**
`20/21` modules passed, `1` failed, `0` timed out (`151` passed, `1` failed, `0` skipped, `0` errors).

| Module & Test | Classification | File(s) Changed | Before -> After | Justification & Evidence |
| :--- | :--- | :--- | :--- | :--- |
| `tests/test_agents.py::test_conversational_triage_flow` | `OUTDATED_TEST` | `backend/tests/test_agents.py` | `FAIL` -> `PASS` | `backend/app/agents/triage_agent.py:797` enforces `assistant_questions >= 4` before non-emergency completion, and `backend/app/services/conversation_service.py:223-224` returns `"Thank you. I have gathered enough clinical details... This is not a diagnosis..."` instead of `"assessment has been completed"`. Updated loop turns up to completion and verified `predictionId is not None` + disclaimer text. |
| `tests/test_auth.py::test_complete_auth_lifecycle_and_security` | `ENV_OR_NETWORK` + `OUTDATED_TEST` | `backend/tests/test_auth.py` | `FAIL` -> `PASS` | (1) `POST /api/v1/auth/forgot-password` invoked live `aiosmtplib.send` against external Gmail SMTP (`SMTPServerDisconnected`); mocked `app.utils.email.aiosmtplib.send`. (2) `backend/app/services/auth_service.py:135-140` validates Google token `aud == settings.GOOGLE_CLIENT_ID`; added matching `"aud"` to the Google mock payload without weakening audience verification. |
| `tests/test_final_audit_fixes.py::test_real_gemini_embeddings_dimension_and_semantic_search` | `OUTDATED_TEST` (left failing) | *(none on assertion; left unchanged)* | `FAIL` -> **`FAIL`** | Left failing honestly (not hidden). `backend/app/rag/embeddings.py:21-23` sets primary embedding provider to SentenceTransformers `all-MiniLM-L6-v2` (`384`-d), which fails both `len(emb1) == 768` (`384 != 768`) and the domain ranking assertion (`0.3335 < 0.4290` vs Gemini `gemini-embedding-001`). |
| `tests/test_final_audit_fixes.py::test_tn_cmchis_income_eligibility` | `OUTDATED_TEST` (spec alignment) | `backend/tests/test_final_audit_fixes.py` | `PASS` (old `<=`) -> `PASS` (`<`) | After Part B implemented the verbatim `backend/healthcare_schemes.json` `scheme_TN01` rule (`"Less than ₹120000 per family per year"`), boundary `120000.0` became `FAIL` and `119999.0` `PASS` per JSON spec. |
| `tests/test_hospitals.py` (timeout + `test_gps_outside_tamil_nadu_safety`) | `ENV_OR_NETWORK` + `SLOW` + `OUTDATED_TEST` | `backend/tests/test_hospitals.py` | `TIMEOUT` -> `PASS` | Mocked live external `NominatimService.geocode`, `OpenStreetMapService.search_hospitals`, and `OSRMService.attach_travel_times` to avoid Overpass/OSRM network hangs. Updated `test_gps_outside_tamil_nadu_safety` to expect HTTP `404` (`"outside Tamil Nadu"`), matching `backend/app/services/hospital_service.py:109-111`. |
| `tests/test_phase9.py::test_daily_health_tips` | `REAL_BUG` + `ENV_OR_NETWORK` | `backend/app/core/llm.py`, `backend/tests/test_phase9.py` | `FAIL` -> `PASS` | (1) Fixed `NameError: name 'pos' is not defined` inside `invoke_gemini` (`backend/app/core/llm.py:538`), restoring `key_idx < len(api_keys) - 1` while keeping `pos < len(key_schedule) - 1` strictly in `invoke_groq` (`llm.py:389`). (2) Stubbed `invoke_gemini` inside `test_phase9.py` for offline/quota-exhausted stability instead of hitting live fallback `GENERAL_TIPS` (2 items < 3). |
| `tests/test_phase10.py::test_dashboard_and_settings_endpoints` | `OUTDATED_TEST` | `backend/tests/test_phase10.py` | `FAIL` -> `PASS` | `backend/app/models/user.py:34` defines `preferred_theme` default as `"dark"`. Updated initial assertion to `"dark"` and verified round-trip `PUT` `"light"` and `"dark"`. |
| `tests/test_schemes.py` | `ENV_OR_NETWORK` + `SLOW` | `backend/tests/test_schemes.py` | `TIMEOUT` -> `PASS` | Stubbed `rag_pipeline._generate_llm_response` to prevent 12+ sequential live Gemini API waits from exceeding 120s, keeping full vector retrieval, deterministic criteria evaluation, interview state machine, and DB isolation live. |
| `tests/test_schemes_rag_all_20.py::test_vector_store_all_20_schemes_indexed` | `REAL_BUG` | `backend/app/rag/vector_store/vector_store.json` | `FAIL` -> `PASS` | Production `vector_store.json` only contained 14 stale test chunks (`%PDF-1.4 Mock Government Income Certificate Content`). Restored clean 269-chunk index covering all 20 schemes from `results/eval_vector_store.json`. |

---

## Part B & C: E4 Scheme Engine & Oracle Fixes (Verbatim JSON Specification)

*(Methodological note: These fixes were implemented after observing failures in `results/e4_before/` (`seed=42`) and then re-evaluated on `seed=123` + 20 new unseen OOS queries in `results/e4_after/`.)*

1. **Out-of-scope state schemes (`backend/app/rag/pipeline.py`):**
   - **Before:** `19/30` (`0.6333`) refused. Two root causes: (a) alias `"ran"` (`scheme_C06`) used bare substring `alias in q_low` matching inside `"insuRANce"`, and (b) `RAGPipeline.query` ran `MULTI_SCHEME_ELIGIBILITY_QUERY` (Workflow 0) without first checking `resolve_scheme_context`, and lacked an entity/pattern guard for state schemes outside Tamil Nadu.
   - **After:** Added word-boundary regex alias matching (`(?<![a-z0-9]){alias}(?![a-z0-9])`), expanded `unsupported_state_keywords` + added a generic non-Tamil-Nadu Indian state scheme guard BEFORE umbrella aliases (`"jan arogya"`, `"swasthya"`, `"health insurance"`, `"ayushman"`), and enforced `resolve_scheme_context` BEFORE Workflow 0 in `RAGPipeline.query`, returning `SCHEME_NOT_SUPPORTED`.
   - **Re-evaluation (`seed=123`, `n=50`):** Old 30 queries: `30/30` (`1.0000`, CI `[0.8865, 1.0000]`). New unseen 20 queries: `19/20` (`0.9500`, CI `[0.7639, 0.9911]`) — left un-tuned honestly: `"Am I eligible for Gujarat Mukhyamantri Amrutam Vatsalya card?"` slipped through (`scheme_C11`) due to spelling `"Amrutam"` vs blocklist `"Amrutum"` + noun `"card"`.

2. **`scheme_C01` (AB-PMJAY) (`backend/app/rag/scheme_rules.py` & `eval/scheme_oracle.py`):**
   - **Source text quote (`backend/healthcare_schemes.json`):**
     `"income_limit_per_annum_inr": "Primarily SECC 2011 and other notified categories; no single universal income ceiling"`, `"bpl_or_secc_required": "SECC 2011 or other notified category"`.
   - **Before:** `scheme_rules.py` defaulted `secc_or_bpl` with `income_ceiling is None` to hardcoded `120000.0` (and `"secc"` -> `500000.0` in `parse_income_ceiling`); `eval/scheme_oracle.py` similarly returned hardcoded `500000.0`/`120000.0`.
   - **After:** Removed hardcoded ₹120,000 and ₹500,000 defaults in both `scheme_rules.py` (`parse_income_spec`) and `eval/scheme_oracle.py`. SECC/BPL-targeted schemes with no stated numeric INR ceiling (`scheme_C01`, `scheme_C06`) now yield `UNKNOWN` (`SECC 2011 / BPL category verification`), never numeric `FAIL`.

3. **`scheme_C04` (ESIC) (`backend/app/rag/scheme_rules.py` & `eval/scheme_oracle.py`):**
   - **Source text quote (`backend/healthcare_schemes.json`):**
     `"income_limit_per_annum_inr": "Employees earning up to ₹21,000 per month (₹25,000 for persons with disabilities)"`.
   - **Before:** `parse_income_ceiling` took `max(21000, 25000) = 25000.0` without annualizing (`× 12`) or distinguishing PwD status.
   - **After:** Added explicit `"per month"` parsing annualizing base ceiling (`21,000 × 12 = ₹252,000/yr`) and PwD ceiling (`25,000 × 12 = ₹300,000/yr`, applied only when `effective_disability == "Yes"`), aligned across both engine and oracle.

4. **`scheme_TN01` (CMCHIS) (`backend/app/rag/scheme_rules.py`):**
   - **Source text quote (`backend/healthcare_schemes.json`):**
     `"income_limit_per_annum_inr": "Less than ₹120000 per family per year under existing eligibility documentation"` (and Step 1 chunk: `"confirming family income below the CMCHIS ceiling"`).
   - **Before:** Engine evaluated `parsed_income <= 120000.0`, accepting exact `₹120,000` (`PASS`).
   - **After:** Added `income_strict_lt` flag (`"less than"` / `"strictly below"`) so `scheme_TN01` checks strict inequality `parsed_income < 120000.0` (`120000 -> FAIL`, `119999 -> PASS`), matching `eval/scheme_oracle.py`.

5. **E4 LLM-only runner robustness (`eval/run_e4.py`):**
   - Because `gemini-3.5-flash-lite` exhausted daily quota across all 3 keys on `v1`, updated `eval/run_e4.py` to call `google.genai.Client(..., http_options=types.HttpOptions(api_version="v1beta"))` across `gemini-3.1-flash-lite`, `gemini-3.6-flash`, `gemini-3-flash-preview`, `gemini-2.5-flash-lite`. Re-run (`seed=123`) achieved `llm_valid = 780/800` (`20` JSON parse truncations -> `status: PARTIAL` documented in `results/e4_after/e4_metrics.json`).

---

## Task 3: E3 Faithfulness Evaluation Repair (Full Context & Strict Cross-Family Judge)

*(Retrieval ablations, dev sweeps, and citation accuracy in `results/e3_metrics.json` were untouched; prior faithfulness outputs were archived in `results/e3_faithfulness_before/`.)*

1. **Part A — Full Untruncated Context Export (`eval/repair_e3_faithfulness.py`):**
   - **Before:** `results/e3_faithfulness_spotcheck.csv` stored only `context_blob[:400]` (truncated top-5 chunks without chunk IDs, omitting `VERIFIED APPLICATION & WEBSITE RECORD`, `PATIENT DETAILS`, and `RULE-BASED RESULT & CRITERIA BREAKDOWN` passed to `_generate_llm_response`).
   - **After:** Archived originals in `results/e3_faithfulness_before/`. Implemented `eval/repair_e3_faithfulness.py` (`--mode ab`) with read-only Option A exact-replay (`EVAL_GEMINI_MODEL=gemini-3.5-flash-lite`, `60/60` cache hits, `0` regenerations; in-memory `scheme_C01` `2011.0` replay for `V023`/`V056`/`V076` and deterministic mock triage replay for `V013`/`V023`/`V055`/`V059`/`V067`/`V088` leaving `scheme_rules.py` untouched). Regenerated `results/e3_faithfulness_spotcheck.csv` and blind `results/e3_faithfulness_review.md` with full untruncated generator context (`chunk_id` + full excerpts + `action_block` + `patient_info` + criteria breakdown), matched to the same 30 vignette slots via `seed=42` / max token Jaccard and zero leaked judge labels.

2. **Part B — Strict Cross-Family Judge (`openai/gpt-oss-20b`, `temp=0.0`):**
   - **Judge prompt:** Rewrote strict atomic-claim prompt enforcing `ENTAILED`, `NOT_ENTAILED`, or `UNVERIFIABLE_ABSENCE` (zero external knowledge; any unstated number/date/URL/name/rule marked `NOT_ENTAILED` with `added_detail_types`).
   - **Judge model:** Switched from `openai/gpt-oss-120b` to **`openai/gpt-oss-20b`** across all 4 Groq keys after all 4 keys hit Groq's 200,000 daily token (TPD) cap on `120b`. Using a single consistent cross-family OpenAI OSS judge against the `gemini-3.5-flash-lite` generator avoided mixed-model confounding.
   - **Measured Results (`results/e3_faithfulness_metrics.json`, `n=60` answers, `459` atomic claims):**
     - `ENTAILED`: **`407`** (`entailed_rate_excl_absence = 0.959906`, Wilson 95% CI `[0.936734, 0.974819]`, `n=424`)
     - `NOT_ENTAILED`: **`17`** (`3.70%` of all `459` claims; `4.01%` excluding absence claims). Added detail types among the `17`: `numbers=3`, `dates=0`, `urls=0`, `names=0`, `rules=3`, `other=13`.
     - `UNVERIFIABLE_ABSENCE`: **`35`** (`7.63%` of all `459` claims)
   - **Part C decision:** Because `NOT_ENTAILED` is **`3.70%` (`<= 10%`)**, Part C (generator re-prompting & regeneration) was **not triggered**.
   - **Updated `results/tables.json`:** `table_support.faithfulness` updated from `0.927171` to **`0.959906`**.

