"""Adversarial tests for I_user / patient-document isolation in VectorStore.

Verifies that public-store searches never leak patient chunks, including via
the BM25 fallback and hybrid paths, and that patient stores are physically
separate files.
"""
import os

import pytest

from app.rag.vectorstore import VectorStore


def _make_store(tmp_path, name="store.json"):
    return VectorStore(store_path=str(tmp_path / name))


def _inject(store, docs):
    store.documents = [
        {"text": t, "embedding": e, "metadata": m} for t, e, m in docs
    ]
    store._build_bm25_index()


PUBLIC = [
    ("Ayushman Bharat covers hospitalization up to five lakh rupees per family per year.",
     [1.0, 0.0, 0.0], {"scheme": "PM-JAY", "is_patient_document": False}),
    ("RSBY provides cashless health insurance for below-poverty-line families.",
     [0.0, 1.0, 0.0], {"scheme": "RSBY", "is_patient_document": False}),
]
PATIENT = [
    ("PATIENT_SECRET_RECORD John Doe Aadhaar 1234 diagnosed with private condition XYZ.",
     [1.0, 0.0, 0.0], {"is_patient_document": True, "profile_id": "p1"}),
    ("PATIENT_SECRET_RECORD Jane Roe private diagnosis ABCDEF very unique tokens.",
     [0.0, 0.0, 1.0], {"is_patient_document": True, "profile_id": "p2"}),
]


def _assert_no_patient(results):
    for text, meta, *_ in results:
        assert "PATIENT_SECRET" not in text
        assert not meta.get("is_patient_document"), f"leaked patient doc: {meta}"


class TestPatientDocIsolation:
    def test_similarity_search_excludes_patient_docs(self, tmp_path):
        store = _make_store(tmp_path)
        _inject(store, PUBLIC + PATIENT)
        # Query embedding identical to patient doc -> patient would rank first if leaked
        res = store.similarity_search([1.0, 0.0, 0.0], query_text="hospitalization coverage", k=10)
        _assert_no_patient(res)
        assert res, "expected public results"

    def test_similarity_search_bm25_fallback_excludes_patient_docs(self, tmp_path):
        store = _make_store(tmp_path)
        _inject(store, PUBLIC + PATIENT)
        # Orthogonal query embedding -> low cosine -> BM25 fallback path
        res = store.similarity_search([0.0, 0.0, 1.0], query_text="PATIENT_SECRET_RECORD unique tokens", k=10)
        _assert_no_patient(res)

    def test_hybrid_search_excludes_patient_docs(self, tmp_path):
        store = _make_store(tmp_path)
        _inject(store, PUBLIC + PATIENT)
        res = store.hybrid_search_with_signals([1.0, 0.0, 0.0], "hospitalization coverage", k=10)
        _assert_no_patient(res)
        res2 = store.hybrid_search([0.0, 0.0, 1.0], "PATIENT_SECRET_RECORD unique tokens", k=10)
        _assert_no_patient(res2)

    def test_patient_docs_returned_when_flag_disabled(self, tmp_path):
        store = _make_store(tmp_path)
        _inject(store, PUBLIC + PATIENT)
        res = store.similarity_search([1.0, 0.0, 0.0], "x", k=10, exclude_patient_docs=False)
        assert any(m.get("is_patient_document") for _, m, *_ in res)

    def test_all_patient_store_returns_empty_not_public(self, tmp_path):
        store = _make_store(tmp_path, "patient_only.json")
        _inject(store, PATIENT)
        res = store.similarity_search([1.0, 0.0, 0.0], "x", k=5)
        assert res == []

    def test_for_user_documents_uses_separate_file(self, tmp_path, monkeypatch):
        monkeypatch.setenv("VECTOR_STORE_DIRECTORY", str(tmp_path))
        from app.rag import vectorstore as vs_mod
        # settings may cache; construct paths directly instead
        p1 = VectorStore.for_user_documents("profile-A")
        p2 = VectorStore.for_user_documents("profile-B")
        assert p1.store_path != p2.store_path
        assert "user_docs" in p1.store_path and "profile-A" in p1.store_path

    def test_for_user_documents_sanitizes_profile_id(self, tmp_path):
        store = VectorStore.for_user_documents("../evil/../../etc")
        assert ".." not in store.store_path.split("user_docs")[-1]
        assert os.path.basename(store.store_path).endswith(".json")
