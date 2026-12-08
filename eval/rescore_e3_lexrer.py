"""Rescore E3 with the deployed LexRer config (0.65*Hyb + 0.35*LexOv) — offline, local models only.

Replicates production pipeline.py fallback reranker: top-12 hybrid (alpha=0.6) candidates
reranked by 0.65*hybrid_score + 0.35*lexical_score(query, chunk). Computes per-query NDCG@5
and a paired bootstrap vs dense for both corpora.
"""
import asyncio
import csv
import json
import math
import random
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "backend"))

from app.rag.vectorstore import VectorStore, _cosine_similarity
from app.rag.scheme_rules import lexical_score
from app.rag.embeddings import EmbeddingService

RESULTS = REPO / "results"


def hybrid_candidates(vs, q_emb, q_text, alpha=0.6, k=20):
    eligible = [i for i, d in enumerate(vs.documents) if not d.get("metadata", {}).get("is_patient_document")]
    vec = {i: _cosine_similarity(q_emb, vs.documents[i]["embedding"]) for i in eligible}
    max_vec = max(vec.values()) if vec else 1.0
    bm25_raw = dict(vs.bm25_index.search(q_text, k=len(vs.documents))) if vs.bm25_index else {}
    max_bm25 = max(bm25_raw.values()) if bm25_raw else 1.0
    combined = []
    for i in eligible:
        nv = max(0.0, vec.get(i, 0.0)) / max_vec if max_vec > 0 else 0.0
        nb = bm25_raw.get(i, 0.0) / max_bm25 if max_bm25 > 0 else 0.0
        combined.append((i, vs.documents[i], alpha * nv + (1 - alpha) * nb))
    combined.sort(key=lambda x: x[2], reverse=True)
    return combined[:k]


def lexrer_rank(vs, q_emb, q_text, gold_id):
    cands = hybrid_candidates(vs, q_emb, q_text, k=20)[:12]
    scored = []
    for i, doc, hsc in cands:
        lex = lexical_score(q_text, doc["text"])
        scored.append((0.65 * min(max(hsc, 0.0), 1.0) + 0.35 * lex, doc["metadata"]["chunk_id"]))
    scored.sort(key=lambda x: -x[0])
    ids = [cid for _, cid in scored]
    return (ids.index(gold_id) + 1) if gold_id in ids else None


def ndcg5(rank):
    return 1.0 / math.log2(rank + 1) if rank and rank <= 5 else 0.0


def paired_boot(d1, d2, iters=10000, seed=42):
    rng = random.Random(seed)
    diffs = [a - b for a, b in zip(d1, d2)]
    n = len(diffs)
    boots = sorted(sum(rng.choice(diffs) for _ in range(n)) / n for _ in range(iters))
    return sum(diffs) / n, boots[int(0.025 * iters)], boots[int(0.975 * iters) - 1]


async def main():
    # join per-query CSVs (for splits) with query caches (for text)
    corpora = {
        "scheme": {
            "pq": RESULTS / "e3_scheme_baseline" / "e3_per_query.csv",
            "qc": RESULTS / "e3_scheme_baseline" / "e3_queries_cache.json",
            "store": RESULTS / "eval_vector_store.json",
        },
        "guideline": {
            "pq": RESULTS / "e3_per_query.csv",
            "qc": RESULTS / "e3_guideline_queries_cache.json",
            "store": RESULTS / "eval_guidelines_store.json",
        },
    }
    summary = {}
    for name, cfg in corpora.items():
        qcache = {q["query_id"]: q for q in json.loads(cfg["qc"].read_text(encoding="utf-8"))}
        # test in-corpus query_ids from per-query csv
        qids = []
        dense_ndcg = {}
        with open(cfg["pq"], newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["split"] == "test" and r["config"] == "dense" and r["query_id"] not in qids:
                    qids.append(r["query_id"])
                    rk = int(r["rank_of_gold"]) if r["rank_of_gold"] else None
                    dense_ndcg[r["query_id"]] = ndcg5(rk)
        queries = [qcache[qid] for qid in qids if qid in qcache and qcache[qid].get("type") == "in_corpus"]
        print(f"[{name}] {len(queries)} test in-corpus queries", flush=True)

        vs = VectorStore(store_path=str(cfg["store"]))
        vs.load()
        embs = await EmbeddingService.get_embeddings([q["query"] for q in queries])

        lex_ndcg = {}
        for q, emb in zip(queries, embs):
            rk = lexrer_rank(vs, emb, q["query"], q["gold_chunk_id"])
            lex_ndcg[q["query_id"]] = ndcg5(rk)
            print(f"  {q['query_id']}: rank={rk}", flush=True)

        ids = [q["query_id"] for q in queries]
        d = [dense_ndcg[i] for i in ids]
        l = [lex_ndcg[i] for i in ids]
        mean_dense = sum(d) / len(d)
        mean_lex = sum(l) / len(l)
        diff, lo, hi = paired_boot(l, d)
        summary[name] = {
            "n": len(ids),
            "dense_ndcg5": round(mean_dense, 4),
            "lexrer_ndcg5": round(mean_lex, 4),
            "delta": round(diff, 4),
            "ci95": [round(lo, 4), round(hi, 4)],
        }
        print(f"[{name}] dense={mean_dense:.4f} lexrer={mean_lex:.4f} delta={diff:+.4f} CI=[{lo:+.4f},{hi:+.4f}]", flush=True)

    (RESULTS / "e3_lexrer_rescore.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
