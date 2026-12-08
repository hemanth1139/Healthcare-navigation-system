"""Shared utilities for evaluation experiments E1-E7."""

from __future__ import annotations

import hashlib
import json
import math
import os
import random
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

import numpy as np
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
BACKEND_DIR = REPO_ROOT / "backend"
RESULTS_DIR = REPO_ROOT / "results"
DATA_DIR = REPO_ROOT / "data"
EVAL_DIR = REPO_ROOT / "eval"

if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))


def ensure_dirs() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    (RESULTS_DIR / "llm_cache").mkdir(parents=True, exist_ok=True)
    (DATA_DIR / "vignettes").mkdir(parents=True, exist_ok=True)


def load_config() -> Dict[str, Any]:
    cfg_path = EVAL_DIR / "config.yaml"
    if cfg_path.exists():
        return yaml.safe_load(cfg_path.read_text(encoding="utf-8")) or {}
    return {
        "seed": 42,
        "dev_ratio": 0.30,
        "test_ratio": 0.70,
        "max_total_usd": 5.0,
        "price_per_1k_input": None,
        "price_per_1k_output": None,
        "temperature": 0.0,
        "cache_enabled": True,
        "cache_dir": "results/llm_cache",
    }


def set_seed(seed: int = 42) -> None:
    random.seed(seed)
    np.random.seed(seed)


def wilson_ci(successes: int, total: int, z: float = 1.959963984540054) -> Tuple[Optional[float], Optional[float]]:
    """95% Wilson score confidence interval for a binomial proportion."""
    if total <= 0:
        return (None, None)
    p = successes / total
    denom = 1.0 + (z * z) / total
    center = (p + (z * z) / (2.0 * total)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + (z * z) / (4.0 * total)) / total)) / denom
    lo = max(0.0, center - half)
    hi = min(1.0, center + half)
    return (round(lo, 6), round(hi, 6))


def prop_metric(successes: int, total: int) -> Dict[str, Any]:
    if total <= 0:
        return {"value": None, "ci95": [None, None], "n": 0}
    val = round(successes / total, 6)
    lo, hi = wilson_ci(successes, total)
    return {"value": val, "ci95": [lo, hi], "n": int(total)}


def bootstrap_ci(values: Sequence[float], n_boot: int = 1000, seed: int = 42) -> List[Optional[float]]:
    if not values:
        return [None, None]
    rng = np.random.default_rng(seed)
    arr = np.asarray(values, dtype=float)
    n = len(arr)
    idx = rng.integers(0, n, size=(n_boot, n))
    means = arr[idx].mean(axis=1)
    lo, hi = np.percentile(means, [2.5, 97.5])
    return [round(float(lo), 6), round(float(hi), 6)]


def mcnemar_exact_p(b: int, c: int) -> Optional[float]:
    """Two-sided exact McNemar test using binomial test on discordant pairs (b, c)."""
    n = b + c
    if n == 0:
        return 1.0
    from scipy.stats import binomtest
    res = binomtest(min(b, c), n=n, p=0.5, alternative="two-sided")
    return float(res.pvalue)


def linear_weighted_kappa(y1: Sequence[int], y2: Sequence[int], categories: Sequence[int]) -> Optional[float]:
    """Cohen's linear-weighted ordinal kappa."""
    if len(y1) != len(y2) or len(y1) == 0:
        return None
    k = len(categories)
    if k < 2:
        return None
    idx_map = {c: i for i, c in enumerate(categories)}
    obs = np.zeros((k, k), dtype=float)
    for a, b in zip(y1, y2):
        obs[idx_map[a], idx_map[b]] += 1.0
    n = obs.sum()
    if n == 0:
        return None
    hist1 = obs.sum(axis=1)
    hist2 = obs.sum(axis=0)
    exp = np.outer(hist1, hist2) / n
    w = np.zeros((k, k), dtype=float)
    for i in range(k):
        for j in range(k):
            w[i, j] = abs(i - j) / (k - 1)
    denom = float((w * exp).sum())
    if denom == 0.0:
        return 1.0 if float((w * obs).sum()) == 0.0 else 0.0
    return round(1.0 - float((w * obs).sum()) / denom, 6)


def write_metrics_json(
    filename: str,
    experiment: str,
    status: str,
    label_status: str,
    n: int,
    split: str,
    metrics: Dict[str, Any],
    notes: str = "",
    errors: Optional[List[str]] = None,
    extra: Optional[Dict[str, Any]] = None,
) -> Path:
    ensure_dirs()
    payload: Dict[str, Any] = {
        "experiment": experiment,
        "status": status,
        "label_status": label_status,
        "n": int(n),
        "split": split,
        "metrics": metrics,
        "notes": notes,
        "errors": errors or [],
    }
    if extra:
        payload.update(extra)
    out = RESULTS_DIR / filename
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return out


def get_git_commit() -> Dict[str, Any]:
    try:
        commit = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=str(REPO_ROOT), text=True
        ).strip()
        dirty = bool(
            subprocess.check_output(
                ["git", "status", "--porcelain"], cwd=str(REPO_ROOT), text=True
            ).strip()
        )
        return {"commit": commit, "dirty_working_tree": dirty}
    except Exception as exc:
        return {"commit": None, "error": str(exc)}


def collect_library_versions() -> Dict[str, Optional[str]]:
    import importlib.metadata as md
    libs = [
        "fastapi", "langgraph", "langchain-core", "google-genai", "groq",
        "sentence-transformers", "torch", "transformers", "scipy",
        "scikit-learn", "numpy", "pydantic", "sqlalchemy", "httpx",
        "pytest", "geopy", "PyYAML",
    ]
    out: Dict[str, Optional[str]] = {"python": sys.version.split()[0]}
    for lib in libs:
        try:
            out[lib] = md.version(lib)
        except Exception:
            out[lib] = None
    return out


def setup_eval_env(mode: Optional[str] = None, temperature: float = 0.0, timing: bool = True) -> None:
    cfg = load_config()
    if mode is None:
        os.environ.pop("EVAL_SYMPTOM_MODE", None)
    else:
        os.environ["EVAL_SYMPTOM_MODE"] = mode
    os.environ["EVAL_LLM_CACHE"] = "1" if cfg.get("cache_enabled", True) else "0"
    cache_path = REPO_ROOT / str(cfg.get("cache_dir", "results/llm_cache"))
    cache_path.mkdir(parents=True, exist_ok=True)
    os.environ["EVAL_LLM_CACHE_DIR"] = str(cache_path)
    os.environ["EVAL_LLM_TEMPERATURE"] = str(temperature)
    os.environ["EVAL_TIMING"] = "1" if timing else "0"
    os.environ.setdefault("EVAL_GEMINI_MODEL", "gemini-2.5-flash")


def compute_cost_usd(tokens_in: Optional[int], tokens_out: Optional[int], cfg: Optional[Dict[str, Any]] = None) -> Optional[float]:
    cfg = cfg or load_config()
    pin = cfg.get("price_per_1k_input")
    pout = cfg.get("price_per_1k_output")
    if pin is None or pout is None:
        return None
    if tokens_in is None and tokens_out is None:
        return None
    return ((tokens_in or 0) / 1000.0) * float(pin) + ((tokens_out or 0) / 1000.0) * float(pout)


def check_spend_cap(total_usd: Optional[float], cfg: Optional[Dict[str, Any]] = None) -> None:
    cfg = cfg or load_config()
    cap = cfg.get("max_total_usd")
    if cap is not None and total_usd is not None and total_usd > float(cap):
        raise RuntimeError(f"Spend cap exceeded: ${total_usd:.4f} > max_total_usd=${float(cap):.4f}")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()
