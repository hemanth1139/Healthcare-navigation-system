"""
Seed the clinical guidelines RAG vector store (`guidelines_store.json`) from
`backend/clinical_guidelines.json` using local SentenceTransformers (`all-MiniLM-L6-v2`).

Run from the repo root or backend directory:
    H:\\Healthcare-navigation-system\\backend\\venv\\Scripts\\python.exe backend\\scripts\\seed_guidelines.py
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

BACKEND_DIR = Path(__file__).resolve().parent.parent
CACHE_DIR = BACKEND_DIR / ".cache" / "sentence_transformers"

# Configure offline SentenceTransformers cache before importing EmbeddingService
os.environ["HF_HOME"] = str(CACHE_DIR)
os.environ["TRANSFORMERS_CACHE"] = str(CACHE_DIR)
os.environ.setdefault("HF_HUB_OFFLINE", "1")

if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.rag.embeddings import DEFAULT_DIMENSION, EmbeddingService, _get_sentence_model  # noqa: E402

GUIDELINES_JSON_PATH = BACKEND_DIR / "clinical_guidelines.json"
STORE_OUT_PATH = BACKEND_DIR / "app" / "rag" / "vector_store" / "guidelines_store.json"

OOS_FORBIDDEN_TERMS = [
    "huntington",
    "cystic fibrosis",
    "marfan",
    "phenylketonuria",
    "amyloidosis",
    "ebola",
    "mpox",
    "zika",
    "guillain",
    "myasthenia",
    "wilson disease",
    "addison",
    "pheochromocytoma",
    "acromegaly",
    "sarcoidosis",
    "brugada",
    "kawasaki",
    "tay-sachs",
    "ehlers-danlos",
    "rett syndrome",
]


def _normalize_text(text: str) -> str:
    """Normalize whitespace and casing for SHA-256 deduplication."""
    return re.sub(r"\s+", " ", text.strip().lower())


def _sha256_norm(text: str) -> str:
    return hashlib.sha256(_normalize_text(text).encode("utf-8")).hexdigest()


def verify_oos_terms_absent(guidelines: List[Dict[str, Any]]) -> Dict[str, int]:
    blob = json.dumps(guidelines, ensure_ascii=False).lower()
    return {term: blob.count(term) for term in OOS_FORBIDDEN_TERMS}


async def build_guidelines_store() -> Dict[str, Any]:
    if not GUIDELINES_JSON_PATH.exists():
        raise FileNotFoundError(f"Missing guidelines file: {GUIDELINES_JSON_PATH}")

    guidelines: List[Dict[str, Any]] = json.loads(
        GUIDELINES_JSON_PATH.read_text(encoding="utf-8")
    )
    if not isinstance(guidelines, list) or not guidelines:
        raise ValueError("clinical_guidelines.json must contain a non-empty JSON list.")

    oos_hits = verify_oos_terms_absent(guidelines)
    nonzero_oos = {k: v for k, v in oos_hits.items() if v > 0}
    if nonzero_oos:
        raise ValueError(f"Forbidden OOS terms found in clinical_guidelines.json: {nonzero_oos}")

    # Verify offline SentenceTransformer model loads cleanly before embedding
    model = _get_sentence_model()
    if model is None:
        raise RuntimeError(
            f"SentenceTransformers model failed to load from cache {CACHE_DIR}; "
            "aborting to avoid pseudo-embedding fallback."
        )

    seen_hashes: set[str] = set()
    duplicates_skipped = 0
    chunk_items: List[Dict[str, Any]] = []
    section_count = 0

    for guide in guidelines:
        gid = str(guide["guideline_id"])
        title = str(guide["title"])
        authority = str(guide["source_authority"])
        domain = str(guide["domain"])
        version_date = str(guide["version_date"])
        sections = guide.get("sections") or []

        for sec in sections:
            section_count += 1
            parent_id = str(sec["parent_id"])
            section_title = str(sec["section_title"])
            parent_text = str(sec["parent_text"]).strip()
            chunks = sec.get("chunks") or []

            for cidx, raw_chunk in enumerate(chunks):
                child_text = str(raw_chunk).strip()
                if not child_text:
                    continue
                digest = _sha256_norm(child_text)
                if digest in seen_hashes:
                    duplicates_skipped += 1
                    continue
                seen_hashes.add(digest)

                chunk_id = f"{parent_id}__c{cidx}"
                chunk_items.append(
                    {
                        "text": child_text,
                        "metadata": {
                            "chunk_id": chunk_id,
                            "parent_id": parent_id,
                            "parent_text": parent_text,
                            "guideline_id": gid,
                            "guideline_title": title,
                            "section_title": section_title,
                            "source_authority": authority,
                            "domain": domain,
                            "version_date": version_date,
                            "chunk_index": cidx,
                            "corpus": "I_guide",
                            "is_patient_document": False,
                        },
                    }
                )

    texts = [item["text"] for item in chunk_items]
    print(
        f"[INFO] Embedding {len(texts)} deduplicated child chunks across "
        f"{len(guidelines)} guidelines ({section_count} sections)..."
    )

    embeddings = await EmbeddingService.get_embeddings(texts)
    if len(embeddings) != len(texts):
        raise RuntimeError(
            f"Embedding count mismatch: expected {len(texts)}, got {len(embeddings)}"
        )

    records: List[Dict[str, Any]] = []
    for idx, (item, vec) in enumerate(zip(chunk_items, embeddings)):
        if not isinstance(vec, list) or len(vec) != DEFAULT_DIMENSION:
            raise RuntimeError(
                f"Invalid embedding dimension at idx={idx}: "
                f"{len(vec) if isinstance(vec, list) else type(vec)} != {DEFAULT_DIMENSION}"
            )
        records.append(
            {
                "id": idx,
                "text": item["text"],
                "embedding": vec,
                "metadata": item["metadata"],
            }
        )

    STORE_OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    STORE_OUT_PATH.write_text(
        json.dumps(records, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    summary = {
        "guidelines_count": len(guidelines),
        "sections_count": section_count,
        "chunks_count": len(records),
        "duplicates_skipped": duplicates_skipped,
        "embedding_dimension": DEFAULT_DIMENSION,
        "oos_nonzero_count": len(nonzero_oos),
        "store_path": str(STORE_OUT_PATH),
    }
    print(f"[SUCCESS] Seeded guidelines vector store: {json.dumps(summary, indent=2)}")
    return summary


if __name__ == "__main__":
    asyncio.run(build_guidelines_store())
