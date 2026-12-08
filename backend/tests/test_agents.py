"""
Conversational Triage Agent and conversations API integration tests.
"""

import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

pytestmark = pytest.mark.asyncio


import uuid

async def _get_auth_headers(ac: AsyncClient) -> dict:
    """Helper to register/login a user and get auth header."""
    rand = uuid.uuid4().hex[:6]
    reg_payload = {
        "fullName": "Agent Test User",
        "email": f"agent_{rand}@example.com",
        "phone": f"+1555{rand[:7]}",
        "password": "agenttestpassword123",
    }
    res = await ac.post("/api/v1/auth/register", json=reg_payload)
    if res.status_code == 201:
        token = res.json()["tokens"]["accessToken"]
    else:
        res_log = await ac.post("/api/v1/auth/login", json={"email": reg_payload["email"], "password": "agenttestpassword123"})
        token = res_log.json()["tokens"]["accessToken"]
    return {"Authorization": f"Bearer {token}"}


async def test_conversational_triage_flow():
    """Verify that a conversation can be started, processed via triage nodes, and concluded."""
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        headers = await _get_auth_headers(ac)

        # 1. Create a new conversation session
        res_create = await ac.post(
            "/api/v1/conversations",
            json={"language": "en", "inputType": "text"},
            headers=headers,
        )
        assert res_create.status_code == 201
        conv = res_create.json()
        assert conv["status"] == "active"
        conversation_id = conv["conversationId"]

        # 2. Send initial message about a symptom (e.g. fever)
        # Should ask a follow-up question
        res_msg1 = await ac.post(
            f"/api/v1/conversations/{conversation_id}/messages",
            json={"message": "I have had a high fever for the last two days.", "inputType": "text"},
            headers=headers,
        )
        assert res_msg1.status_code == 200
        msg1_data = res_msg1.json()
        assert msg1_data["sender"] == "agent"
        assert msg1_data["followUpQuestion"] is not None
        assert msg1_data["followUpQuestion"]["questionText"] != ""

        # 3. List conversations and verify it shows up
        res_list = await ac.get("/api/v1/conversations", headers=headers)
        assert res_list.status_code == 200
        assert len(res_list.json()) >= 1

        # 4. Fetch the specific conversation details
        res_detail = await ac.get(f"/api/v1/conversations/{conversation_id}", headers=headers)
        assert res_detail.status_code == 200
        assert res_detail.json()["status"] == "active"

        # 5. Send follow-up turns until conversational triage completes
        # Current production triage_agent enforces assistant_questions >= 4 for non-emergency completion.
        follow_ups = [
            "No, I don't think I have chest pain.",
            "Yes, I also have a mild headache.",
            "It started two days ago and feels about the same.",
            "I am drinking fluids and have no rash or neck stiffness.",
        ]
        conclude_data = msg1_data
        for reply in follow_ups:
            res_turn = await ac.post(
                f"/api/v1/conversations/{conversation_id}/messages",
                json={"message": reply, "inputType": "text"},
                headers=headers,
            )
            assert res_turn.status_code == 200
            conclude_data = res_turn.json()
            if conclude_data.get("predictionId") is not None:
                break

        assert conclude_data["predictionId"] is not None
        assert "not a diagnosis" in conclude_data["message"].lower()

        # 6. Verify that sending message to concluded conversation returns validation error
        res_blocked = await ac.post(
            f"/api/v1/conversations/{conversation_id}/messages",
            json={"message": "Wait, one more thing.", "inputType": "text"},
            headers=headers,
        )
        assert res_blocked.status_code == 422
