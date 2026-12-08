"""
Tests for RAG actionability (websites, portals, how-to-apply steps, documents, helplines),
follow-up suggestions, coverage accuracy, and patient-document vector isolation.
"""

import pytest
from httpx import AsyncClient, ASGITransport

from app.main import app
from app.rag.pipeline import RAGPipeline
from app.rag.vectorstore import VectorStore


@pytest.fixture(autouse=True)
def _mock_scheme_llm_phrasing(monkeypatch):
    """Avoid sequential live Gemini API calls (preventing >60s timeout on rate limits)."""
    import app.rag.pipeline as rag_pipeline

    async def _fast_gen(**kwargs):
        scheme_name = kwargs.get("scheme_name", "the scheme")
        chunks = kwargs.get("retrieved_chunks") or []
        snippet = chunks[0][:220] if chunks else ""
        return f"Grounded eligibility/coverage summary for {scheme_name}: {snippet}"

    monkeypatch.setattr(rag_pipeline, "_generate_llm_response", _fast_gen)


@pytest.mark.asyncio
async def test_multi_scheme_returns_apply_details_and_urls():
    """Multi-scheme eligibility matches must include portal URL, guidelines URL, steps, and required docs."""
    res = await RAGPipeline.query(
        query_text="What schemes am I eligible for?",
        patient_context={"state": "Tamil Nadu", "age": 72, "annual_income": 80000},
    )
    assert res["eligibility_result"]["overall_status"] == "ELIGIBLE"
    chunks = res["retrieved_chunks"]
    assert len(chunks) > 0
    first = chunks[0]
    assert first.get("official_url")
    assert first.get("portal_url")
    assert first.get("guidelines_url")
    assert first.get("how_to_apply_steps")
    assert len(first["how_to_apply_steps"]) >= 1
    assert first.get("where_to_apply")
    assert res.get("follow_up_suggestions")


@pytest.mark.asyncio
async def test_application_query_returns_scheme_details_and_followups():
    """Application queries must return structured scheme_details and follow_up_suggestions."""
    res = await RAGPipeline.query(
        query_text="How to apply for CMCHIS in Tamil Nadu?",
        scoped_scheme_id="scheme_TN01",
    )
    elig = res["eligibility_result"]
    assert elig["query_type"] == "APPLICATION"
    details = elig.get("scheme_details")
    assert details is not None
    assert "cmchistn.com" in (details.get("portal_url") or "")
    assert len(details.get("how_to_apply_steps") or []) >= 2
    assert len(details.get("required_documents") or []) >= 1
    assert details.get("helpline")
    assert len(res.get("follow_up_suggestions") or []) >= 1


@pytest.mark.asyncio
async def test_coverage_query_does_not_blindly_assume_covered():
    """Routine OPD is excluded in PM-JAY JSON and must NOT be pre-labeled COVERED."""
    res = await RAGPipeline.query(
        query_text="Is routine OPD consultation covered under PM-JAY?",
        scoped_scheme_id="scheme_C01",
    )
    elig = res["eligibility_result"]
    assert elig["overall_status"] != "COVERED"
    assert len(res.get("follow_up_suggestions") or []) >= 1


@pytest.mark.asyncio
async def test_patient_document_isolated_from_scheme_search():
    """Patient document vectors are stored per profile and never leak into public scheme retrieval."""
    vstore = VectorStore()
    user_store = VectorStore.for_user_documents("test_profile_isolation_1")
    user_store.clear()
    user_store.add_texts(
        ["CONFIDENTIAL PATIENT RECORD: John Doe income INR 45,000 Ayushman Bharat PM-JAY"],
        [[0.1] * 384],
        [{
            "document_id": "doc_iso_1",
            "profile_id": "test_profile_isolation_1",
            "file_name": "secret.pdf",
            "is_patient_document": True,
        }],
    )
    # Public scheme search without uploaded_document_id must return zero patient chunks
    res = await RAGPipeline.query(
        query_text="CONFIDENTIAL PATIENT RECORD John Doe PM-JAY",
        scoped_scheme_id="scheme_C01",
    )
    all_excerpts = " ".join(c.get("excerpt", "") for c in res.get("retrieved_chunks", []))
    assert "CONFIDENTIAL PATIENT RECORD" not in all_excerpts
    # And public store does not contain doc_iso_1
    assert not any(
        d.get("metadata", {}).get("document_id") == "doc_iso_1"
        for d in vstore.documents
    )
    user_store.clear()
