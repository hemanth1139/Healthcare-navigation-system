"""Run each of the 21 pytest modules separately with a 120s timeout and save structured results."""

from __future__ import annotations

import argparse
import glob
import json
import re
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

from eval.common import BACKEND_DIR, RESULTS_DIR, ensure_dirs


def run_all_modules(out_filename: str, timeout_s: int = 120) -> dict:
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
                timeout=timeout_s,
            )
            rc = proc.returncode
            out = (proc.stdout + "\n" + proc.stderr).strip()
            status = "PASS" if rc == 0 else ("NO_TESTS" if rc == 5 else "FAIL")
        except subprocess.TimeoutExpired as exc:
            rc = -1
            partial = ((exc.stdout or b"").decode("utf-8", errors="ignore") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
            out = f"TIMEOUT after {timeout_s}s\n{partial}".strip()
            status = "TIMEOUT"

        dt = round(time.perf_counter() - t0, 3)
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

        failing_tests = re.findall(r"FAILED\s+([^\s]+)", out)
        lines = [l for l in out.splitlines() if l.strip()]
        summary_line = lines[-1] if lines else ""
        error_text = "\n".join(lines[-40:]) if status != "PASS" else ""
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
            "failing_tests": failing_tests,
            "summary": summary_line,
            "error_text": error_text,
        })

    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "timeout_s": timeout_s,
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
    (RESULTS_DIR / out_filename).write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="pytest_before.json")
    ap.add_argument("--timeout", type=int, default=120)
    args = ap.parse_args()
    run_all_modules(args.out, args.timeout)
