"""Run all evaluation steps E1-E7 and build tables.json + SUMMARY.md."""

from __future__ import annotations

from eval.build_tables import build_tables, write_summary
from eval.e1_vignettes import write_vignettes_and_splits
from eval.run_e1 import run_e1
from eval.run_e2 import run_e2
from eval.run_e3 import run_e3
from eval.run_e4 import run_e4
from eval.run_e5 import run_e5
from eval.run_e6 import run_e6
from eval.run_e7 import run_e7
from eval.run_step0 import run_pytest_suite, write_run_metadata


def run_all(skip_pytest: bool = False) -> None:
    write_run_metadata()
    if not skip_pytest:
        run_pytest_suite()
    write_vignettes_and_splits()
    run_e1()
    run_e2()
    run_e3()
    run_e4()
    run_e5()
    run_e6()
    run_e7()
    tbl = build_tables()
    write_summary(tbl)


if __name__ == "__main__":
    run_all()
