"""
Tests for Neuro-Symbolic Clinical & Guardrail Upgrades:
1. Clinical slot extraction (`extract_clinical_slots` & `extract_cumulative_symptoms`),
   slot completeness in [0, 1], and contradiction detection.
2. Deterministic clinical safety risk modifiers (`evaluate_deterministic_rules` with `patient_context` and severe pain).
3. PII scrubbing (`scrub_pii` and `scrub_patient_context_summary`).
4. Wired `GuardrailAgent.validate_query` blocking non-medical queries at unit and API layers.
"""

import uuid
import pytest
from httpx import AsyncClient, ASGITransport

from app.main import app
from app.agents.guardrail_agent import GuardrailAgent
from app.core.pii import scrub_pii, scrub_patient_context_summary
from app.ml.rule_based_predictor import extract_clinical_slots, extract_cumulative_symptoms
from app.services.clinical_safety import evaluate_deterministic_rules


async def _register_auth_headers(ac: AsyncClient) -> dict:
    rand = uuid.uuid4().hex[:8]
    res = await ac.post(
        "/api/v1/auth/register",
        json={
            "fullName": f"Neuro User {rand}",
            "email": f"neuro_{rand}@example.com",
            "phone": f"+9197{rand[:8]}",
            "password": "StrongPassword123!",
        },
    )
    assert res.status_code in (200, 201), res.text
    token = res.json()["tokens"]["accessToken"]
    return {"Authorization": f"Bearer {token}"}


# ─── 1. Clinical Slot Extraction & Contradiction Detection ────────────────────

def test_extract_clinical_slots_populates_slots_and_completeness():
    messages = [
        {
            "sender": "user",
            "content": (
                "I had a sudden chest pain 2 hours ago while walking. "
                "It is getting worse, 8/10 pain, radiating to my left arm."
            ),
        }
    ]
    res = extract_clinical_slots(messages, primary_symptom="chest_pain", unknown_findings=[])
    slots = res["slots"]

    assert slots["onset"] == "sudden"
    assert slots["duration"] == "2 hours"
    assert slots["course"] == "worsening"
    assert slots["severity_scale"] == 8
    assert slots["radiation"] == "present"
    assert slots["triggers"] == "while walking"
    assert 0.0 <= res["slot_completeness"] <= 1.0
    assert res["slot_completeness"] == 1.0
    assert res["contradictions"] == []
    assert res["contradiction_question"] is None


def test_extract_clinical_slots_detects_severity_and_onset_contradictions():
    messages = [
        {"sender": "user", "content": "I have a mild headache that started suddenly."},
        {"sender": "assistant", "content": "How has it changed?"},
        {"sender": "user", "content": "Actually it built up slowly over days and is 9/10 unbearable pain."},
    ]
    res = extract_clinical_slots(messages, primary_symptom="headache", unknown_findings=["Neck stiffness"])

    assert 0.0 <= res["slot_completeness"] <= 1.0
    assert "severity_mild_vs_severe" in res["contradictions"]
    assert "onset_sudden_vs_gradual" in res["contradictions"]
    assert isinstance(res["contradiction_question"], str)
    assert len(res["contradiction_question"]) > 0


def test_extract_cumulative_symptoms_includes_slots_completeness_and_contradictions():
    messages = [
        {"sender": "user", "content": "I have mild stomach pain since yesterday after eating."},
        {"sender": "assistant", "content": "How severe is it now?"},
        {"sender": "user", "content": "It is getting worse, 8/10 pain now."},
    ]
    cum = extract_cumulative_symptoms(messages)

    assert "slots" in cum
    assert "slot_completeness" in cum
    assert "contradictions" in cum
    assert "contradiction_question" in cum

    slots = cum["slots"]
    assert slots["duration"] == "since yesterday"
    assert slots["course"] == "worsening"
    assert slots["severity_scale"] == 8
    assert slots["triggers"] == "after eating"
    assert 0.0 <= cum["slot_completeness"] <= 1.0
    assert "severity_mild_vs_severe" in cum["contradictions"]
    assert cum["contradiction_question"] is not None


# ─── 2. Deterministic Risk Modifiers with Patient Context ─────────────────────

def test_evaluate_deterministic_rules_none_patient_context_preserves_standard_behavior():
    res_abd = evaluate_deterministic_rules(["abdominal_pain"], patient_context=None)
    res_fever = evaluate_deterministic_rules(["fever"], patient_context=None)
    res_dizzy = evaluate_deterministic_rules(["dizziness"], patient_context=None)
    res_chest = evaluate_deterministic_rules(["chest_pain"], patient_context=None)

    assert res_abd["status"] == "ok"
    assert res_abd["result"]["urgency_tier"] == "ROUTINE"
    assert res_fever["result"]["urgency_tier"] == "ROUTINE"
    assert res_dizzy["result"]["urgency_tier"] == "ROUTINE"
    assert res_chest["result"]["urgency_tier"] == "ROUTINE"


def test_evaluate_deterministic_rules_pregnancy_abdominal_pain_escalates():
    res = evaluate_deterministic_rules(
        ["abdominal_pain"],
        patient_context={"age": 28, "pregnancy_status": "pregnant"},
    )
    assert res["status"] == "ok"
    assert res["result"]["urgency_tier"] == "URGENT"
    assert "pregnancy risk escalation" in res["result"].get("risk_modifiers_applied", [])


def test_evaluate_deterministic_rules_pediatric_under_5_fever_escalates():
    res = evaluate_deterministic_rules(
        ["fever"],
        patient_context={"age": 3},
    )
    assert res["status"] == "ok"
    assert res["result"]["urgency_tier"] == "URGENT"
    assert "pediatric under-5 risk escalation" in res["result"].get("risk_modifiers_applied", [])


@pytest.mark.parametrize("symptom", ["dizziness", "chest_pain"])
def test_evaluate_deterministic_rules_elderly_65_plus_escalates(symptom):
    res = evaluate_deterministic_rules(
        [symptom],
        patient_context={"age": 70},
    )
    assert res["status"] == "ok"
    assert res["result"]["urgency_tier"] == "URGENT"
    assert "elderly (>=65) risk escalation" in res["result"].get("risk_modifiers_applied", [])


def test_evaluate_deterministic_rules_severe_scale_gte_8_escalates_from_routine():
    res = evaluate_deterministic_rules(
        ["dizziness"],
        cumulative_data={"slots": {"severity_scale": 8}},
        patient_context=None,
    )
    assert res["status"] == "ok"
    assert res["result"]["urgency_tier"] == "NON_URGENT"
    assert any("severity scale (8/10)" in r for r in res["result"].get("risk_modifiers_applied", []))


# ─── 3. PII Scrubbing ─────────────────────────────────────────────────────────

def test_scrub_pii_redacts_identifiers_and_preserves_clinical_fields():
    raw = (
        "Patient Name: Priya Nair\n"
        "Name: Priya Nair\n"
        "Email: priya.nair@example.com\n"
        "Phone: +91 98765 43210\n"
        "Aadhaar: 1234 5678 9012\n"
        "Address: 12 Anna Salai, Chennai\n"
        "Age: 42, Gender: Female, Chronic: Type 2 Diabetes"
    )
    scrubbed = scrub_pii(raw)

    assert "priya.nair@example.com" not in scrubbed
    assert "[EMAIL REDACTED]" in scrubbed
    assert "98765" not in scrubbed
    assert "[PHONE REDACTED]" in scrubbed
    assert "1234 5678 9012" not in scrubbed
    assert "Priya Nair" not in scrubbed
    assert "12 Anna Salai" not in scrubbed
    assert "Patient Name: [REDACTED]" in scrubbed
    assert "Address: [REDACTED]" in scrubbed
    assert "Age: 42" in scrubbed
    assert "Gender: Female" in scrubbed
    assert "Type 2 Diabetes" in scrubbed


def test_scrub_patient_context_summary_preserves_clinical_metadata():
    summary = " | ".join([
        "Patient Name: Arjun Mehta",
        "Name: Arjun",
        "Address: 45 MG Road, Bengaluru",
        "Email: arjun@test.org",
        "Phone: 9876543210",
        "Aadhaar: 9988 7766 5544",
        "Age: 67",
        "Gender: Male",
        "Chronic Conditions: Hypertension",
    ])
    scrubbed = scrub_patient_context_summary(summary)

    assert "Arjun" not in scrubbed
    assert "MG Road" not in scrubbed
    assert "arjun@test.org" not in scrubbed
    assert "9876543210" not in scrubbed
    assert "9988 7766 5544" not in scrubbed
    assert "Age: 67" in scrubbed
    assert "Gender: Male" in scrubbed
    assert "Hypertension" in scrubbed


# ─── 4. GuardrailAgent Unit & API Enforcement ─────────────────────────────────

@pytest.mark.asyncio
@pytest.mark.parametrize(
    "off_topic_query",
    [
        "write python binary search code",
        "recipe for chicken biryani",
    ],
)
async def test_guardrail_agent_blocks_non_medical_queries_unit(off_topic_query):
    res = await GuardrailAgent.validate_query(off_topic_query, allow_llm=False)
    assert res["validation_status"] == "failed"
    assert res["corrected_response"]


@pytest.mark.asyncio
async def test_guardrail_agent_allows_medical_query_unit():
    res = await GuardrailAgent.validate_query(
        "I have chest pain and fever since yesterday",
        allow_llm=False,
    )
    assert res["validation_status"] == "passed"


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "off_topic_query",
    [
        "write python binary search code",
        "recipe for chicken biryani",
    ],
)
async def test_conversations_messages_blocks_non_medical_queries_422(db_session, off_topic_query):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        headers = await _register_auth_headers(ac)
        conv_res = await ac.post(
            "/api/v1/conversations",
            json={"language": "en", "inputType": "text"},
            headers=headers,
        )
        assert conv_res.status_code in (200, 201), conv_res.text
        conv_id = conv_res.json()["conversationId"]

        msg_res = await ac.post(
            f"/api/v1/conversations/{conv_id}/messages",
            json={"message": off_topic_query, "inputType": "text"},
            headers=headers,
        )
        assert msg_res.status_code == 422, msg_res.text


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "off_topic_query",
    [
        "write python binary search code",
        "recipe for chicken biryani",
    ],
)
async def test_schemes_query_blocks_non_medical_queries_out_of_scope(db_session, off_topic_query):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        res = await ac.post(
            "/api/v1/schemes/query",
            json={"queryText": off_topic_query},
        )
        assert res.status_code == 200, res.text
        data = res.json()
        elig = data["eligibilityResult"]
        assert elig["queryType"] == "GUARDRAIL_REFUSAL"
        assert elig["overallStatus"] == "OUT_OF_SCOPE"


# ─── 5. Three-Index Isolation, I_guide, Parent-Child & Guideline RAG ─────────

def test_three_index_isolation_and_guideline_corpus_size():
    from app.rag.vectorstore import VectorStore

    guide_vs = VectorStore.for_guidelines()
    scheme_vs = VectorStore()
    user_vs = VectorStore.for_user_documents("test_iso_user_01")

    assert len(guide_vs.documents) >= 300
    assert guide_vs.store_path != scheme_vs.store_path
    assert guide_vs.store_path != user_vs.store_path
    assert scheme_vs.store_path != user_vs.store_path
    assert all(not d.get("metadata", {}).get("is_patient_document") for d in guide_vs.documents)
    assert all(d.get("metadata", {}).get("corpus") == "I_guide" for d in guide_vs.documents)


def test_parent_child_expansion_and_lost_in_the_middle_edge_ordering():
    from app.rag.pipeline import expand_to_parent_blocks

    candidates = [
        ("child 1a", {"chunk_id": "g1_c0", "parent_id": "p1", "parent_text": "Parent 1 full", "guideline_title": "G1"}, 0.95),
        ("child 1b", {"chunk_id": "g1_c1", "parent_id": "p1", "parent_text": "Parent 1 full", "guideline_title": "G1"}, 0.90),
        ("child 2a", {"chunk_id": "g2_c0", "parent_id": "p2", "parent_text": "Parent 2 full", "guideline_title": "G2"}, 0.85),
        ("child 3a", {"chunk_id": "g3_c0", "parent_id": "p3", "parent_text": "Parent 3 full", "guideline_title": "G3"}, 0.80),
        ("child 4a", {"chunk_id": "g4_c0", "parent_id": "p4", "parent_text": "Parent 4 full", "guideline_title": "G4"}, 0.75),
    ]
    blocks = expand_to_parent_blocks(candidates, max_parents=5)
    # Deduplicated p1, so 4 parents remain; edge-ordered: [1st, 3rd, 4th, 2nd]
    assert [b["parent_id"] for b in blocks] == ["p1", "p3", "p4", "p2"]
    assert blocks[0]["text"] == "Parent 1 full"
    assert blocks[0]["matched_chunk_ids"] == ["g1_c0", "g1_c1"]


@pytest.mark.asyncio
async def test_query_clinical_guidelines_retrieves_acs_and_abstains_on_oos():
    from app.rag.pipeline import RAGPipeline

    acs_res = await RAGPipeline.query_clinical_guidelines(
        symptom_state={
            "primary_symptom": "Chest Pain",
            "canonical_symptoms": ["chest_pain", "left_arm_radiation", "sweating"],
            "slots": {"onset": "sudden", "severity_scale": 9, "radiation": "present"},
            "negative_findings": [],
            "unknown_findings": [],
            "predicted_disease": "Acute Coronary Syndrome (Suspected Cardiac Event)",
            "urgency_tier": "EMERGENCY",
        },
        use_llm=False,
    )
    assert acs_res["status"] == "OK"
    assert acs_res["abstained"] is False
    assert acs_res["c_ret"] >= 0.30
    assert len(acs_res["citations"]) >= 1
    assert acs_res["parent_blocks"]

    oos_res = await RAGPipeline.query_clinical_guidelines(
        symptom_state={
            "primary_symptom": "Huntington genetic counseling",
            "canonical_symptoms": ["huntington_chorea_gene_panel"],
            "slots": {},
        },
        use_llm=False,
    )
    assert oos_res["status"] == "INSUFFICIENT_INFORMATION"
    assert oos_res["abstained"] is True
    assert oos_res["c_ret"] < 0.30


@pytest.mark.asyncio
async def test_live_prediction_persists_guideline_citations(db_session):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        headers = await _register_auth_headers(ac)
        conv_res = await ac.post(
            "/api/v1/conversations",
            json={"language": "en", "inputType": "text"},
            headers=headers,
        )
        assert conv_res.status_code in (200, 201)
        conv_id = conv_res.json()["conversationId"]

        msg_res = await ac.post(
            f"/api/v1/conversations/{conv_id}/messages",
            json={
                "message": "I have heavy crushing chest pain radiating to my left arm and cold sweat.",
                "inputType": "text",
            },
            headers=headers,
        )
        assert msg_res.status_code == 200, msg_res.text
        data = msg_res.json()
        assert data["isEmergencyAlert"] is True
        pred_id = data["predictionId"]
        assert pred_id is not None

        pred_res = await ac.get(f"/api/v1/predictions/by-id/{pred_id}", headers=headers)
        assert pred_res.status_code == 200, pred_res.text
        pred = pred_res.json()
        assert pred["severity"]["urgency_level"] == "EMERGENCY"
        assert pred["guideline_evidence"]["status"] == "OK"
        assert len(pred["guideline_citations"]) >= 1
