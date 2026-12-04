"""
Integration tests: deterministic clinical rule engine reconnected to the live
symptom assessment workflow.

Covers:
A. Emergency override decision matrix (rule engine vs LLM severity).
B. Existing clinical rules exercised through the live assessment path.
C. Rule-engine failure handling (None / exception / malformed / edge inputs).
D. Regression of existing workflow behaviour.
E. Live workflow: mocked mild LLM/FSM output can never downgrade a
deterministic emergency; persisted report remains EMERGENCY.
"""

import uuid
import pytest
from httpx import AsyncClient, ASGITransport

from app.main import app
from app.services.clinical_safety import (
    evaluate_deterministic_rules,
    merge_assessment_decision,
    rule_engine_is_emergency,
    rule_engine_has_match,
)
from app.ml.rule_based_predictor import predict_disease, extract_cumulative_symptoms


# ─── Helpers ─────────────────────────────────────────────────────────────────

def _ok_rule(symptoms, cumulative=None):
    return evaluate_deterministic_rules(symptoms, cumulative)


def _emergency_rule_assessment():
    """A successfully executed rule engine that flagged an emergency."""
    res = _ok_rule(["chest_pain", "left_arm_radiation", "shortness_of_breath"])
    assert res["status"] == "ok"
    assert rule_engine_is_emergency(res)
    return res


def _non_emergency_rule_assessment():
    """A successfully executed rule engine with a non-emergency result."""
    res = _ok_rule(["fever", "body_aches", "fatigue"])
    assert res["status"] == "ok"
    assert not rule_engine_is_emergency(res)
    return res


async def _register_and_login(ac: AsyncClient) -> dict:
    rand = uuid.uuid4().hex[:8]
    res = await ac.post("/api/v1/auth/register", json={
        "fullName": "Safety Test User",
        "email": f"safety_{rand}@example.com",
        "phone": f"+1555{rand[:7]}",
        "password": "safetytestpassword123",
    })
    if res.status_code == 201:
        token = res.json()["tokens"]["accessToken"]
    else:
        res = await ac.post("/api/v1/auth/login", json={
            "email": f"safety_{rand}@example.com",
            "password": "safetytestpassword123",
        })
        token = res.json()["tokens"]["accessToken"]
    return {"Authorization": f"Bearer {token}"}


async def _start_conversation(ac: AsyncClient, headers: dict) -> str:
    res = await ac.post(
        "/api/v1/conversations",
        json={"language": "en", "inputType": "text"},
        headers=headers,
    )
    assert res.status_code == 201, res.text
    return res.json()["conversationId"]


# ══════════════════════════════════════════════════════════════════════════════
# GROUP A — Emergency override decision matrix
# ══════════════════════════════════════════════════════════════════════════════

class TestEmergencyOverrideMatrix:
    """Rule engine EMERGENCY must win over every LLM severity; LLM emergency is
    preserved when rules find none."""

    @pytest.mark.parametrize("llm_severity", ["mild", "moderate", "severe", "emergency", None])
    def test_rule_emergency_always_wins(self, llm_severity):
        rule = _emergency_rule_assessment()
        for llm_em in ([False, True] if llm_severity != "emergency" else [True]):
            d = merge_assessment_decision(rule, llm_is_emergency=llm_em, llm_severity=llm_severity)
            assert d["is_emergency"] is True
            assert d["emergency_flag"] is True
            assert d["severity"] == "emergency"
            assert d["urgency_tier"] == "EMERGENCY"
            assert d["severity_source"] == "deterministic_rules"

    @pytest.mark.parametrize("llm_severity,expected", [
        ("severe", "high"),
        ("moderate", "moderate"),
        ("mild", "low"),
        (None, "low"),
    ])
    def test_non_emergency_rule_preserves_llm(self, llm_severity, expected):
        rule = _non_emergency_rule_assessment()
        d = merge_assessment_decision(rule, llm_is_emergency=False, llm_severity=llm_severity)
        assert d["is_emergency"] is False
        assert d["severity"] == expected

    def test_non_emergency_rule_llm_emergency_severity_preserved(self):
        # LLM severity="emergency" is itself an emergency signal.
        rule = _non_emergency_rule_assessment()
        d = merge_assessment_decision(rule, llm_is_emergency=False, llm_severity="emergency")
        assert d["is_emergency"] is True
        assert d["severity"] == "emergency"

    def test_non_emergency_rule_llm_emergency_preserved(self):
        rule = _non_emergency_rule_assessment()
        d = merge_assessment_decision(rule, llm_is_emergency=True, llm_severity="mild")
        assert d["is_emergency"] is True
        assert d["severity"] == "emergency"
        assert d["severity_source"] == "llm_triage"

    def test_rule_urgent_not_downgraded_by_mild_llm(self):
        # Knee trauma + inability to bear weight → URGENT deterministic rule.
        rule = _ok_rule(
            ["knee_pain", "trauma_injury", "inability_to_bear_weight"],
            extract_cumulative_symptoms([
                {"sender": "user", "content": "I twisted my knee"},
                {"sender": "user", "content": "I cannot bear weight on it"},
            ]),
        )
        assert rule["status"] == "ok"
        assert not rule_engine_is_emergency(rule)
        d = merge_assessment_decision(rule, llm_is_emergency=False, llm_severity="mild")
        assert d["is_emergency"] is False
        assert d["severity"] == "high"
        assert d["urgency_tier"] == "URGENT"

    def test_rule_not_run_is_not_a_clearance(self):
        d = merge_assessment_decision(None, llm_is_emergency=False, llm_severity="mild")
        assert d["rule_engine_status"] == "not_run"
        assert d["is_emergency"] is False
        assert d["severity"] == "low"


# ══════════════════════════════════════════════════════════════════════════════
# GROUP C — Failure handling
# ══════════════════════════════════════════════════════════════════════════════

class TestRuleEngineFailureHandling:
    def test_exception_returns_error_status(self, monkeypatch):
        import app.services.clinical_safety as safety

        def _boom(*a, **k):
            raise RuntimeError("engine exploded")

        monkeypatch.setattr(safety, "predict_disease", _boom)
        res = evaluate_deterministic_rules(["chest_pain"])
        assert res["status"] == "error"
        assert res["result"] is None
        assert "RuntimeError" in res["error"]
        assert rule_engine_is_emergency(res) is False

    def test_none_result_is_error_not_clearance(self, monkeypatch):
        import app.services.clinical_safety as safety
        monkeypatch.setattr(safety, "predict_disease", lambda *a, **k: None)
        res = evaluate_deterministic_rules(["chest_pain"])
        assert res["status"] == "error"
        assert res["result"] is None

    def test_malformed_result_is_error(self, monkeypatch):
        import app.services.clinical_safety as safety
        monkeypatch.setattr(safety, "predict_disease", lambda *a, **k: "not-a-dict")
        res = evaluate_deterministic_rules(["chest_pain"])
        assert res["status"] == "error"

    def test_error_does_not_downgrade_but_preserves_llm(self, monkeypatch):
        import app.services.clinical_safety as safety
        monkeypatch.setattr(safety, "predict_disease", lambda *a, **k: (_ for _ in ()).throw(ValueError("x")))
        res = evaluate_deterministic_rules(["chest_pain"])
        d = merge_assessment_decision(res, llm_is_emergency=True, llm_severity="emergency")
        # LLM emergency still honored — failure is not treated as clearance,
        # and never fabricates an emergency either.
        assert d["is_emergency"] is True
        assert d["rule_engine_status"] == "error"

    def test_empty_symptom_list(self):
        res = evaluate_deterministic_rules([])
        assert res["status"] == "ok"
        assert not rule_engine_is_emergency(res)
        assert res["result"]["urgency_tier"] == "ROUTINE"

    def test_duplicate_and_negated_symptoms(self):
        history = [
            {"sender": "user", "content": "I have knee pain"},
            {"sender": "user", "content": "knee pain again, no fever, no swelling, can bear weight fine"},
        ]
        cum = extract_cumulative_symptoms(history)
        res = evaluate_deterministic_rules(cum["all_symptoms"], cum)
        assert res["status"] == "ok"
        # Denied findings must not produce an emergency.
        assert not rule_engine_is_emergency(res)
        assert "knee_pain" in res["result"]["canonical_symptoms"]

    def test_missing_symptoms_key_safe(self):
        res = evaluate_deterministic_rules(None, None)
        assert res["status"] == "ok"


# ══════════════════════════════════════════════════════════════════════════════
# GROUP B — Existing clinical rules through predict_disease (live path input)
# ══════════════════════════════════════════════════════════════════════════════

class TestClinicalRulesThroughEngine:
    @pytest.mark.parametrize("text,expected_disease_fragment", [
        ("I have severe crushing chest pain radiating down my left arm with cold sweats and shortness of breath",
         "Coronary"),
        ("Sudden facial droop and slurred speech on one side",
         "Cerebrovascular"),
        ("Severe chest pressure with sweating, dizziness and shortness of breath",
         "Coronary"),
        ("I cannot pass any urine at all, bladder painfully full",
         "Urinary Retention"),
        ("Burning when urinating with high fever, chills and right flank back pain",
         "Pyelonephritis"),
        ("Knee pain with fever, hot swollen joint, cannot bear weight",
         "Septic Arthritis"),
        ("Sudden worst headache of my life, thunderclap, with vomiting and stiff neck",
         "Thunderclap"),
    ])
    def test_emergency_combinations_flag_emergency(self, text, expected_disease_fragment):
        cum = extract_cumulative_symptoms([{"sender": "user", "content": text}])
        res = evaluate_deterministic_rules(cum["all_symptoms"], cum)
        assert res["status"] == "ok"
        assert rule_engine_is_emergency(res), f"{text} -> {res['result'].get('predicted_disease')}"
        assert res["result"]["urgency_tier"] == "EMERGENCY"
        if expected_disease_fragment:
            assert expected_disease_fragment.lower() in res["result"]["predicted_disease"].lower()
        assert res["result"]["differential"]


# ══════════════════════════════════════════════════════════════════════════════
# GROUP E — Live workflow: LLM/FSM can never downgrade deterministic emergency
# ══════════════════════════════════════════════════════════════════════════════

EMERGENCY_TRANSCRIPT = (
    "I have severe crushing chest pain that is radiating down my left arm, "
    "with cold sweating and shortness of breath"
)

MILD_LLM_STATE = {
    "needs_more_info": False,
    "is_emergency": False,
    "question": None,
    "options": None,
    "symptoms": ["chest_pain"],
    "severity": "mild",
    "specialists": ["General Physician"],
    "message": "Your symptoms sound mild and manageable with rest. This is not a diagnosis.",
}


class TestLiveWorkflowEmergencyProtection:
    """Exercise the real /conversations/{id}/messages path with the LLM layer
    stubbed to a mild assessment. The deterministic engine must still force
    EMERGENCY end-to-end, including the persisted report."""

    @pytest.mark.asyncio
    async def test_mild_llm_cannot_downgrade_deterministic_emergency(self, monkeypatch):
        import app.services.conversation_service as conv_service

        async def _fake_triage(messages, patient_context=""):
            return dict(MILD_LLM_STATE)

        monkeypatch.setattr(conv_service, "execute_triage", _fake_triage)

        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
            headers = await _register_and_login(ac)
            conv_id = await _start_conversation(ac, headers)

            res = await ac.post(
                f"/api/v1/conversations/{conv_id}/messages",
                json={"message": EMERGENCY_TRANSCRIPT, "inputType": "text"},
                headers=headers,
            )
            assert res.status_code == 200, res.text
            data = res.json()

            # Deterministic emergency wins despite mild LLM output.
            assert data["isEmergencyAlert"] is True
            assert data["completed"] is True
            assert data["predictionId"]
            assert "112" in data["message"] or "108" in data["message"]

            report = data["predictionReport"]
            assert report["severity"]["emergency_flag"] is True
            assert report["severity"]["urgency_level"] == "EMERGENCY"
            assert report["severity"]["severity"] == "emergency"
            assert report["rule_engine"]["status"] == "ok"
            assert report["rule_engine"]["emergency_flag"] is True
            assert report["differential"], "differential diagnoses must be persisted"
            assert any("Coronary" in d.get("disease_name", "") for d in report["differential"])
            assert "Cardiologist" in report["specialist"]["specialist"]

            # Persisted record retrievable via the standard endpoints.
            pred = await ac.get(f"/api/v1/predictions/{conv_id}", headers=headers)
            assert pred.status_code == 200
            pdata = pred.json()
            assert pdata["severity"]["urgency_level"] == "EMERGENCY"
            assert pdata["severity"]["emergency_flag"] is True

            by_id = await ac.get(f"/api/v1/predictions/by-id/{data['predictionId']}", headers=headers)
            assert by_id.status_code == 200
            assert by_id.json()["severity"]["urgency_level"] == "EMERGENCY"
            assert by_id.json()["differential"]

    @pytest.mark.asyncio
    async def test_fsm_path_cannot_downgrade_deterministic_emergency(self, monkeypatch):
        """Same protection when the mock FSM (no LLM key) produces the triage output."""
        import app.agents.graph as graph
        import app.services.conversation_service as conv_service

        async def _fake_agent(messages, patient_context_summary=""):
            return {
                "needs_more_info": False,
                "is_emergency": False,
                "question": None,
                "options": None,
                "symptoms": ["chest_pain"],
                "severity": "mild",
                "specialists": ["General Physician"],
                "message": "Mild symptoms, rest advised.",
            }

        # Patch at the graph node binding so the real execute_triage/graph runs.
        monkeypatch.setattr(graph, "run_triage_agent", _fake_agent)
        # Ensure the service uses the real orchestrator (undo any prior patch).
        monkeypatch.setattr(conv_service, "execute_triage", graph.execute_triage)

        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
            headers = await _register_and_login(ac)
            conv_id = await _start_conversation(ac, headers)

            res = await ac.post(
                f"/api/v1/conversations/{conv_id}/messages",
                json={"message": EMERGENCY_TRANSCRIPT, "inputType": "text"},
                headers=headers,
            )
            assert res.status_code == 200, res.text
            data = res.json()
            assert data["isEmergencyAlert"] is True
            assert data["completed"] is True
            assert data["predictionReport"]["severity"]["urgency_level"] == "EMERGENCY"

    @pytest.mark.asyncio
    async def test_rule_engine_failure_preserves_llm_emergency(self, monkeypatch):
        """If the rule engine raises mid-conversation, the LLM emergency path
        must still work and the failure must be recorded — not hidden."""
        import app.services.conversation_service as conv_service
        import app.services.clinical_safety as safety

        async def _fake_triage(messages, patient_context=""):
            return {
                "needs_more_info": False,
                "is_emergency": True,
                "question": None,
                "options": None,
                "symptoms": ["chest_pain"],
                "severity": "emergency",
                "specialists": [],
                "message": "Please seek emergency care now.",
            }

        def _boom(*a, **k):
            raise RuntimeError("simulated engine failure")

        monkeypatch.setattr(conv_service, "execute_triage", _fake_triage)
        monkeypatch.setattr(safety, "predict_disease", _boom)

        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
            headers = await _register_and_login(ac)
            conv_id = await _start_conversation(ac, headers)

            res = await ac.post(
                f"/api/v1/conversations/{conv_id}/messages",
                json={"message": "I have crushing chest pain", "inputType": "text"},
                headers=headers,
            )
            assert res.status_code == 200, res.text
            data = res.json()
            assert data["isEmergencyAlert"] is True
            report = data["predictionReport"]
            assert report["severity"]["emergency_flag"] is True
            assert report["rule_engine"]["status"] == "error"
            assert report["rule_engine"]["error"]

    @pytest.mark.asyncio
    async def test_non_emergency_transcript_still_completes_normally(self):
        """Regression: a routine transcript is not force-escalated by the rules."""
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
            headers = await _register_and_login(ac)
            conv_id = await _start_conversation(ac, headers)

            res = await ac.post(
                f"/api/v1/conversations/{conv_id}/messages",
                json={"message": "I have a mild sore throat since yesterday", "inputType": "text"},
                headers=headers,
            )
            assert res.status_code == 200, res.text
            data = res.json()
            assert data["isEmergencyAlert"] is False


# ══════════════════════════════════════════════════════════════════════════════
# GROUP D — Rule engine unit sanity (existing engine untouched)
# ══════════════════════════════════════════════════════════════════════════════

class TestEngineSanity:
    def test_predict_disease_direct_still_works(self):
        res = predict_disease(["chest_pain", "left_arm_radiation", "shortness_of_breath"])
        assert res["urgency_tier"] == "EMERGENCY"
        assert res["emergency_flag"] is True

    def test_differential_shape(self):
        res = predict_disease(["fever", "body_aches", "fatigue"])
        assert isinstance(res["differential"], list)
        for item in res["differential"]:
            assert "disease_name" in item
            assert "confidence_score" in item
            assert "urgency_tier" in item
