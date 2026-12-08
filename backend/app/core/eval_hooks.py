"""
EVALUATION HOOKS — inactive unless environment variables are set.

EVAL_SYMPTOM_MODE:
    unset / empty  -> production default (equivalent to llm_veto)
    llm_only       -> rule veto disabled; final urgency is the LLM/FSM urgency
    llm_guard      -> rule veto disabled; system prompt adds an escalate-when-uncertain instruction
    llm_veto       -> production merge (rules can escalate, never downgrade)
    llm_down       -> LLM calls raise so the FSM + rule engine path runs

EVAL_LLM_CACHE=1           disk-cache LLM calls (prompt hash + model + temperature)
EVAL_LLM_CACHE_DIR         cache directory (default: <repo>/results/llm_cache)
EVAL_LLM_TEMPERATURE       override sampling temperature when set
EVAL_TIMING=1              collect per-stage wall times
"""

from __future__ import annotations

import hashlib
import json
import os
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional

_VALID_MODES = {"llm_only", "llm_guard", "llm_veto", "llm_veto_ue", "llm_veto_e", "llm_down"}
_TIMINGS: List[Dict[str, Any]] = []
_TOKEN_EVENTS: List[Dict[str, Any]] = []


def get_symptom_mode() -> Optional[str]:
    raw = (os.environ.get("EVAL_SYMPTOM_MODE") or "").strip().lower()
    if not raw:
        return None
    if raw not in _VALID_MODES:
        return None
    return raw


def llm_cache_enabled() -> bool:
    return (os.environ.get("EVAL_LLM_CACHE") or "").strip() in {"1", "true", "True", "yes"}


def timing_enabled() -> bool:
    return (os.environ.get("EVAL_TIMING") or "").strip() in {"1", "true", "True", "yes"}


def eval_temperature_override() -> Optional[float]:
    raw = os.environ.get("EVAL_LLM_TEMPERATURE")
    if raw is None or raw.strip() == "":
        return None
    try:
        return float(raw)
    except ValueError:
        return None


def eval_gemini_model_override() -> Optional[str]:
    raw = (os.environ.get("EVAL_GEMINI_MODEL") or "").strip()
    return raw or None


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def cache_dir() -> Path:
    override = os.environ.get("EVAL_LLM_CACHE_DIR")
    if override:
        p = Path(override)
    else:
        p = _repo_root() / "results" / "llm_cache"
    p.mkdir(parents=True, exist_ok=True)
    return p


def prompt_cache_key(model: str, temperature: float, prompt: str, feature: str = "") -> str:
    payload = json.dumps(
        {"model": model, "temperature": temperature, "prompt": prompt, "feature": feature},
        sort_keys=True,
        ensure_ascii=False,
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def cache_get(key: str) -> Optional[Dict[str, Any]]:
    path = cache_dir() / f"{key}.json"
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def cache_put(key: str, record: Dict[str, Any]) -> None:
    path = cache_dir() / f"{key}.json"
    path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")


def record_timing(stage: str, elapsed_ms: float, extra: Optional[Dict[str, Any]] = None) -> None:
    if not timing_enabled():
        return
    row = {"stage": stage, "elapsed_ms": float(elapsed_ms), **(extra or {})}
    _TIMINGS.append(row)


def record_tokens(feature: str, tokens_in: Optional[int], tokens_out: Optional[int], extra: Optional[Dict[str, Any]] = None) -> None:
    _TOKEN_EVENTS.append(
        {
            "feature": feature,
            "tokens_in": tokens_in,
            "tokens_out": tokens_out,
            **(extra or {}),
        }
    )


def pop_timings() -> List[Dict[str, Any]]:
    rows = list(_TIMINGS)
    _TIMINGS.clear()
    return rows


def peek_timings() -> List[Dict[str, Any]]:
    return list(_TIMINGS)


def pop_token_events() -> List[Dict[str, Any]]:
    rows = list(_TOKEN_EVENTS)
    _TOKEN_EVENTS.clear()
    return rows


@contextmanager
def timed(stage: str, extra: Optional[Dict[str, Any]] = None) -> Iterator[None]:
    start = time.perf_counter()
    try:
        yield
    finally:
        record_timing(stage, (time.perf_counter() - start) * 1000.0, extra)


_GROQ_RR_COUNTER: int = 0


def groq_round_robin_enabled() -> bool:
    return os.getenv("EVAL_GROQ_ROUND_ROBIN", "0").strip() == "1"


def next_groq_start_index(n_keys: int) -> int:
    global _GROQ_RR_COUNTER
    if n_keys <= 1 or not groq_round_robin_enabled():
        return 0
    idx = _GROQ_RR_COUNTER % n_keys
    _GROQ_RR_COUNTER += 1
    return idx
