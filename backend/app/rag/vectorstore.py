"""
In-Memory JSON Vector Store with Hybrid Search (Vector + BM25).
Stores document chunks and embedding vectors in a local JSON file.
Performs cosine similarity search using pure Python math — no numpy, no chromadb.
"""

import os
import json
import math
import re
import logging
from collections import Counter, defaultdict
from typing import List, Dict, Any, Tuple, Optional
from app.config import settings

logger = logging.getLogger("app.rag.vectorstore")

STORE_DIR = os.path.abspath(settings.VECTOR_STORE_DIRECTORY)
STORE_PATH = os.path.join(STORE_DIR, "vector_store.json")


def _cosine_similarity(a: List[float], b: List[float]) -> float:
    """Pure Python cosine similarity between two vectors."""
    if not a or not b:
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def _tokenize(text: str) -> List[str]:
    """Simple tokenizer - lowercase, remove punctuation, split on whitespace."""
    text = text.lower()
    text = re.sub(r'[^\w\s]', ' ', text)
    return text.split()


class BM25Index:
    """BM25 keyword search index for hybrid search."""
    
    def __init__(self, k1: float = 1.5, b: float = 0.75):
        self.k1 = k1
        self.b = b
        self.doc_freqs = defaultdict(Counter)
        self.idf = defaultdict(float)
        self.doc_len = []
        self.avg_doc_len = 0
        self.n_docs = 0
        self.documents = []
    
    def add_document(self, doc_id: int, text: str):
        """Add a document to the BM25 index."""
        tokens = _tokenize(text)
        self.doc_freqs[doc_id] = Counter(tokens)
        self.doc_len.append(len(tokens))
        self.documents.append(text)
        self.n_docs += 1
        self.avg_doc_len = sum(self.doc_len) / self.n_docs
    
    def build_idf(self):
        """Build IDF scores for all terms."""
        N = self.n_docs
        df = defaultdict(int)
        for doc_id in self.doc_freqs:
            for term in self.doc_freqs[doc_id]:
                df[term] += 1
        
        for term, freq in df.items():
            self.idf[term] = math.log((N - freq + 0.5) / (freq + 0.5) + 1.0)
    
    def search(self, query: str, k: int = 5) -> List[Tuple[int, float]]:
        """Search using BM25 scoring."""
        if self.n_docs == 0 or self.avg_doc_len <= 0:
            return []
        query_tokens = _tokenize(query)
        scores = []
        
        for doc_id in range(self.n_docs):
            score = 0.0
            doc_len = self.doc_len[doc_id]
            doc_terms = self.doc_freqs[doc_id]
            
            for term in query_tokens:
                if term in doc_terms:
                    tf = doc_terms[term]
                    idf = self.idf.get(term, 0)
                    numerator = tf * (self.k1 + 1)
                    denominator = tf + self.k1 * (1 - self.b + self.b * (doc_len / self.avg_doc_len))
                    score += idf * (numerator / denominator)
            
            if score > 0:
                scores.append((doc_id, score))
        
        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:k]


class VectorStore:
    def __init__(self, store_path: Optional[str] = None):
        base_dir = os.path.abspath(settings.VECTOR_STORE_DIRECTORY)
        self.store_path = os.path.abspath(store_path) if store_path else os.path.join(base_dir, "vector_store.json")
        self.store_dir = os.path.dirname(self.store_path)
        self._ensure_store_dir()
        self.documents: List[Dict[str, Any]] = []
        self.bm25_index: Optional[BM25Index] = None
        self._loaded_mtime: Optional[float] = None
        self._last_hybrid_signals: Optional[Tuple[int, Dict[Tuple[str, int], Tuple[float, float]]]] = None
        self.load()

    @classmethod
    def for_user_documents(cls, profile_id: str) -> "VectorStore":
        """Dedicated per-patient vector store isolated from public scheme embeddings."""
        safe_profile_id = re.sub(r"[^a-zA-Z0-9_-]", "_", str(profile_id or "anonymous"))
        base_dir = os.path.abspath(settings.VECTOR_STORE_DIRECTORY)
        user_store_path = os.path.join(base_dir, "user_docs", f"{safe_profile_id}.json")
        return cls(store_path=user_store_path)

    @classmethod
    def for_guidelines(cls) -> "VectorStore":
        """Dedicated clinical guidelines vector store (I_guide) isolated from scheme & patient docs."""
        base_dir = os.path.abspath(settings.VECTOR_STORE_DIRECTORY)
        guidelines_store_path = os.path.join(base_dir, "guidelines_store.json")
        return cls(store_path=guidelines_store_path)

    def _ensure_store_dir(self):
        if not os.path.exists(self.store_dir):
            os.makedirs(self.store_dir, exist_ok=True)

    def load(self):
        """Loads vector store from JSON file on disk."""
        if os.path.exists(self.store_path):
            try:
                with open(self.store_path, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                self.documents = loaded if isinstance(loaded, list) else []
                print(f"[INFO] Vector store loaded: {len(self.documents)} chunks.")
                self._build_bm25_index()
                self._loaded_mtime = os.path.getmtime(self.store_path)
            except Exception as e:
                print(f"[WARN] Failed to load vector store: {e}. Starting fresh.")
                self.documents = []
                self.bm25_index = None
                self._loaded_mtime = None
        else:
            self.documents = []
            self.bm25_index = None
            self._loaded_mtime = None

    def reload_if_changed(self):
        """Reload an index replaced by a scheme update while the API is running."""
        try:
            current_mtime = os.path.getmtime(self.store_path)
        except OSError:
            current_mtime = None
        if current_mtime != self._loaded_mtime:
            self.load()

    def _build_bm25_index(self):
        """Build BM25 index for keyword search."""
        self.bm25_index = BM25Index()
        for idx, doc in enumerate(self.documents):
            self.bm25_index.add_document(idx, doc.get("text", "") or "")
        self.bm25_index.build_idf()

    def save(self):
        """Persists vector store to JSON file on disk."""
        self._ensure_store_dir()
        with open(self.store_path, "w", encoding="utf-8") as f:
            json.dump(self.documents, f, indent=2, ensure_ascii=False)
        self._loaded_mtime = os.path.getmtime(self.store_path)

    def _save_store(self):
        """Alias for save."""
        self.save()

    def add_texts(
        self,
        texts: List[str],
        embeddings: List[List[float]],
        metadatas: List[Dict[str, Any]],
    ):
        """Adds document chunks with their embeddings to the store."""
        for text, emb, meta in zip(texts, embeddings, metadatas):
            self.documents.append({
                "text": text,
                "embedding": emb,
                "metadata": meta,
            })
        self.save()
        self._build_bm25_index()

    def similarity_search(
        self,
        query_embedding: List[float],
        query_text: str = "",
        k: int = 3,
        exclude_patient_docs: bool = True,
    ) -> List[Tuple[str, Dict[str, Any], float]]:
        """
        Cosine similarity search — pure Python, no numpy.
        Returns top-k (chunk_text, metadata, score) tuples.
        Falls back to BM25 keyword search if cosine similarity scores are too low (indicates embedding mismatch).
        Never returns patient document chunks when exclude_patient_docs=True.
        """
        if not self.documents:
            return []

        eligible_docs = [
            doc for doc in self.documents
            if not (exclude_patient_docs and doc.get("metadata", {}).get("is_patient_document"))
        ]
        if not eligible_docs:
            return []

        scores = [
            (doc["text"], doc["metadata"], _cosine_similarity(query_embedding, doc["embedding"]))
            for doc in eligible_docs
        ]
        scores.sort(key=lambda x: x[2], reverse=True)
        
        # If top score is very low (likely due to embedding mismatch), use BM25 fallback
        if scores and scores[0][2] < 0.3 and self.bm25_index:
            logger.info("[VECTORSTORE] Low similarity score detected, falling back to BM25 keyword search")
            bm25_results = self.bm25_index.search(query_text, k=len(self.documents))
            filtered_bm25 = [
                (self.documents[idx]["text"], self.documents[idx]["metadata"], score)
                for idx, score in bm25_results
                if not (exclude_patient_docs and self.documents[idx].get("metadata", {}).get("is_patient_document"))
            ][:k]
            if filtered_bm25:
                return filtered_bm25
        
        return scores[:k]

    def hybrid_search_with_signals(
        self,
        query_embedding: List[float],
        query_text: str,
        k: int = 5,
        alpha: float = 0.5,
        exclude_patient_docs: bool = True,
    ) -> List[Tuple[str, Dict[str, Any], float, float, float]]:
        """
        Hybrid search combining vector similarity and BM25 keyword search.
        Returns top-k (chunk_text, metadata, combined_score, raw_cosine, norm_bm25) tuples
        with normalized combined_score and norm_bm25 in [0.0, 1.0].
        Never returns patient document chunks when exclude_patient_docs=True.
        """
        if not self.documents or k <= 0:
            return []

        eligible_indices = [
            idx for idx, doc in enumerate(self.documents)
            if not (exclude_patient_docs and doc.get("metadata", {}).get("is_patient_document"))
        ]
        if not eligible_indices:
            return []

        # Vector search scores
        vector_scores = {
            idx: _cosine_similarity(query_embedding, self.documents[idx].get("embedding") or [])
            for idx in eligible_indices
        }

        # BM25 search scores
        bm25_scores: Dict[int, float] = {}
        if self.bm25_index:
            bm25_results = self.bm25_index.search(query_text, k=len(self.documents))
            eligible_set = set(eligible_indices)
            bm25_scores = {doc_id: score for doc_id, score in bm25_results if doc_id in eligible_set}

        max_vec = max(vector_scores.values()) if vector_scores else 0.0
        max_bm25 = max(bm25_scores.values()) if bm25_scores else 0.0

        # If vector scores are very low (embedding mismatch), use normalized BM25-only search
        if max_vec < 0.3 and bm25_scores and max_bm25 > 0:
            logger.info("[VECTORSTORE] Low vector scores detected, using BM25-only search")
            sorted_bm25 = sorted(bm25_scores.items(), key=lambda x: x[1], reverse=True)[:k]
            fallback_results: List[Tuple[str, Dict[str, Any], float, float, float]] = []
            for idx, score in sorted_bm25:
                doc = self.documents[idx]
                norm_bm25 = max(0.0, min(1.0, float(score) / max_bm25))
                raw_cos = float(vector_scores.get(idx, 0.0))
                fallback_results.append((
                    doc.get("text", ""),
                    doc.get("metadata") or {},
                    norm_bm25,
                    raw_cos,
                    norm_bm25,
                ))
            return fallback_results

        # Combine normalized vector and BM25 signals
        combined_scores: List[Tuple[str, Dict[str, Any], float, float, float]] = []
        for idx in eligible_indices:
            doc = self.documents[idx]
            raw_cos = float(vector_scores.get(idx, 0.0))
            bm25_score = float(bm25_scores.get(idx, 0.0))

            if max_vec >= 0.3:
                norm_vec = max(0.0, raw_cos) / max_vec
            else:
                norm_vec = max(0.0, min(1.0, raw_cos))
            norm_bm25 = (bm25_score / max_bm25) if max_bm25 > 0 else 0.0

            combined_score = max(0.0, min(1.0, alpha * norm_vec + (1.0 - alpha) * norm_bm25))
            combined_scores.append((
                doc.get("text", ""),
                doc.get("metadata") or {},
                combined_score,
                raw_cos,
                norm_bm25,
            ))

        combined_scores.sort(key=lambda x: (x[2], x[3]), reverse=True)
        return combined_scores[:k]

    def hybrid_search(
        self,
        query_embedding: List[float],
        query_text: str,
        k: int = 5,
        alpha: float = 0.5,
        exclude_patient_docs: bool = True,
    ) -> List[Tuple[str, Dict[str, Any], float]]:
        """
        Hybrid search combining vector similarity and BM25 keyword search.
        alpha: weight for vector search (0-1), (1-alpha) for BM25
        Returns top-k (chunk_text, metadata, combined_score) tuples.
        Never returns patient document chunks when exclude_patient_docs=True.
        """
        rows = self.hybrid_search_with_signals(
            query_embedding=query_embedding,
            query_text=query_text,
            k=k,
            alpha=alpha,
            exclude_patient_docs=exclude_patient_docs,
        )
        result = [(text, meta, combined_score) for text, meta, combined_score, _, _ in rows]
        self._last_hybrid_signals = (
            id(result),
            {(text, id(meta)): (raw_cos, norm_bm25) for text, meta, _, raw_cos, norm_bm25 in rows},
        )
        return result

    def _iter_user_doc_store_paths(self) -> List[str]:
        base_dir = os.path.abspath(settings.VECTOR_STORE_DIRECTORY)
        user_docs_dir = os.path.join(base_dir, "user_docs")
        if not os.path.isdir(user_docs_dir):
            return []
        return [
            os.path.join(user_docs_dir, fname)
            for fname in os.listdir(user_docs_dir)
            if fname.endswith(".json")
        ]

    def delete_by_document_id(self, document_id: str) -> int:
        """Removes all vector chunks associated with a specific uploaded document ID."""
        doc_id_str = str(document_id)
        original_count = len(self.documents)
        self.documents = [
            d for d in self.documents
            if str(d.get("metadata", {}).get("document_id")) != doc_id_str
        ]
        removed = original_count - len(self.documents)
        if removed > 0:
            self.save()
            self._build_bm25_index()
            print(f"[INFO] Removed {removed} vector chunks for document {doc_id_str}.")

        # Also clean any isolated per-profile user document store if called on default store
        if os.path.basename(self.store_path) == "vector_store.json":
            for path in self._iter_user_doc_store_paths():
                ustore = VectorStore(store_path=path)
                removed += ustore.delete_by_document_id(doc_id_str)
        return removed

    def get_chunks_by_document_id(
        self, document_id: str, profile_id: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Retrieves all indexed vector chunks for a specific document ID (with optional profile ACL)."""
        doc_id_str = str(document_id)
        if profile_id:
            ustore = VectorStore.for_user_documents(profile_id)
            matches = [
                d for d in ustore.documents
                if str(d.get("metadata", {}).get("document_id")) == doc_id_str
                and str(d.get("metadata", {}).get("profile_id")) == str(profile_id)
            ]
            if matches:
                return matches

        matches = [
            d for d in self.documents
            if str(d.get("metadata", {}).get("document_id")) == doc_id_str
            and (not profile_id or str(d.get("metadata", {}).get("profile_id")) == str(profile_id))
        ]
        if matches or profile_id:
            return matches

        # Scan isolated per-profile stores when caller did not pass profile_id
        if os.path.basename(self.store_path) == "vector_store.json":
            for path in self._iter_user_doc_store_paths():
                ustore = VectorStore(store_path=path)
                found = [
                    d for d in ustore.documents
                    if str(d.get("metadata", {}).get("document_id")) == doc_id_str
                ]
                if found:
                    return found
        return []

    def clear(self):
        """Clears the vector store from memory and disk."""
        self.documents = []
        self.bm25_index = None
        if os.path.exists(self.store_path):
            os.remove(self.store_path)
        self._loaded_mtime = None
        self._ensure_store_dir()

    def __len__(self) -> int:
        return len(self.documents)

