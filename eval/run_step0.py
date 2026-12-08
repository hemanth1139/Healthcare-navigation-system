"""Step 0 runner: run existing pytest modules and write results/pytest_summary.json & results/run_metadata.json."""

from __future__ import annotations

import glob
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from eval.common import (
    BACKEND_DIR,
    RESULTS_DIR,
    collect_library_versions,
    ensure_dirs,
    get_git_commit,
    load_config,
)


def run_pytest_suite() -> dict:
    ensure_dirs()
    py_exe = BACKEND_DIR / "venv" / "Scripts" / "python.exe"
    files = sorted(glob.glob(str(BACKEND_DIR / "tests" / "test_*.py")))
    modules = []
    total_passed = 0
    total_failed = 0
    total_skipped = 0
    total_errors = 0

    for f in files:
        rel = Path(f).relative_to(BACKEND_DIR).as_posix()
        t0 = time.perf_counter()
        try:
            proc = subprocess.run(
                [str(py_exe), "-m", "pytest", rel, "-q", "--tb=short"],
                cwd=str(BACKEND_DIR),
                capture_output=True,
                text=True,
                timeout=150,
            )
            rc = proc.returncode
            out = (proc.stdout + "\n" + proc.stderr).strip()
            status = "PASS" if rc == 0 else ("NO_TESTS" if rc == 5 else "FAIL")
        except subprocess.TimeoutExpired:
            rc = -1
            out = "TIMEOUT after 150s"
            status = "TIMEOUT"

        dt = round(time.perf_counter() - t0, 3)
        # Parse summary line counts
        import re
        p_m = re.search(r"(\d+)\s+passed", out)
        f_m = re.search(r"(\d+)\s+failed", out)
        s_m = re.search(r"(\d+)\s+skipped", out)
        e_m = re.search(r"(\d+)\s+error", out)
        n_pass = int(p_m.group(1)) if p_m else 0
        n_fail = int(f_m.group(1)) if f_m else 0
        n_skip = int(s_m.group(1)) if s_m else 0
        n_err = int(e_m.group(1)) if e_m else (1 if status == "TIMEOUT" else 0)
        total_passed += n_pass
        total_failed += n_fail
        total_skipped += n_skip
        total_errors += n_err

        last_lines = [l for l in out.splitlines() if l.strip()]
        summary_line = last_lines[-1] if last_lines else ""
        print(f"{rel:44s} {status:7s} {dt:6.2f}s | {summary_line}", flush=True)
        modules.append({
            "module": rel,
            "status": status,
            "returncode": rc,
            "duration_s": dt,
            "passed": n_pass,
            "failed": n_fail,
            "skipped": n_skip,
            "errors": n_err,
            "summary": summary_line,
            "failure_tail": "\n".join(last_lines[-15:]) if status != "PASS" else "",
        })

    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_modules": len(modules),
        "modules_passed": sum(1 for m in modules if m["status"] == "PASS"),
        "modules_failed": sum(1 for m in modules if m["status"] == "FAIL"),
        "modules_timeout": sum(1 for m in modules if m["status"] == "TIMEOUT"),
        "tests_passed": total_passed,
        "tests_failed": total_failed,
        "tests_skipped": total_skipped,
        "tests_errors": total_errors,
        "modules": modules,
    }
    (RESULTS_DIR / "pytest_summary.json").write_text(
        json.dumps(payload, indent=2), encoding="utf-8"
    )
    return payload


def write_run_metadata() -> dict:
    ensure_dirs()
    cfg = load_config()
    from app.config import settings
    from app.core.llm import CANDIDATE_MODELS, GROQ_CANDIDATE_MODELS

    meta = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "git": get_git_commit(),
        "seed": cfg.get("seed", 42),
        "split_ratios": {"dev": cfg.get("dev_ratio", 0.30), "test": cfg.get("test_ratio", 0.70)},
        "temperatures": {
            "eval_override": cfg.get("temperature", 0.0),
            "production_triage_default": 0.15,
            "production_rag_default": 0.3,
        },
        "models": {
            "symptom_triage_groq": GROQ_CANDIDATE_MODELS,
            "gemini_candidates": CANDIDATE_MODELS,
            "gemini_configured": settings.GEMINI_MODEL,
            "embedding_primary": "sentence-transformers/all-MiniLM-L6-v2",
            "embedding_secondary": settings.GEMINI_EMBEDDING_MODEL,
            "cross_encoder_eval": "cross-encoder/ms-marco-MiniLM-L-6-v2",
        },
        "library_versions": collect_library_versions(),
        "config": cfg,
    }
    (RESULTS_DIR / "run_metadata.json").write_text(
        json.dumps(meta, indent=2), encoding="utf-8"
    )
    return meta


if __name__ == "__main__":
    write_run_metadata()
    run_pytest_suite()
