"""Run every lab task script and save its console output under Output/results/.

Usage:
    python run_all.py             # run everything
    python run_all.py Lab-03      # run one lab
    HEADFUL=1 python run_all.py   # watch the browser windows

Scripts whose tests are expected to fail (the deliberate failure demos in
Lab 06) are marked with EXPECTED_FAILURES and counted as passing when they
match that expectation.
"""
from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# unittest scripts that intentionally include one failing test.
EXPECTED_FAILURES = {
    "Lab-06/Tasks/Task-03-Exercise-3_Screenshot_On_Failure/test_screenshot_on_failure.py",
    "Lab-06/Tasks/Task-06-Lab_Task_18_Timestamped_Failure_Screenshot/test_timestamped_failure.py",
}


def lab_dirs(selected: str | None) -> list[Path]:
    labs = sorted(p for p in ROOT.glob("Lab-*") if p.is_dir())
    if selected:
        labs = [p for p in labs if p.name == selected]
    return labs


def main() -> int:
    selected = sys.argv[1] if len(sys.argv) > 1 else None
    scripts: list[Path] = []
    for lab in lab_dirs(selected):
        scripts.extend(sorted(lab.glob("Tasks/**/*.py")))

    if not scripts:
        print("No task scripts found.")
        return 1

    passed, failed = 0, 0
    summary: list[tuple[str, str]] = []

    for script in scripts:
        rel = script.relative_to(ROOT).as_posix()
        lab = rel.split("/", 1)[0]
        results_dir = ROOT / lab / "Output" / "results"
        results_dir.mkdir(parents=True, exist_ok=True)
        log_path = results_dir / f"{script.parent.name}-console.txt"

        print(f"\n>>> {rel}")
        started = time.perf_counter()
        proc = subprocess.run(
            [sys.executable, script.name],
            cwd=script.parent,
            capture_output=True,
            text=True,
        )
        elapsed = time.perf_counter() - started
        output = proc.stdout + ("\n[STDERR]\n" + proc.stderr if proc.stderr.strip() else "")
        log_path.write_text(output)
        print(output.rstrip())

        expected_fail = rel in EXPECTED_FAILURES
        ok = (proc.returncode != 0) if expected_fail else (proc.returncode == 0)
        status = "OK" if ok else "FAILED"
        if expected_fail and proc.returncode != 0:
            status = "OK (expected failure demo)"
        elif expected_fail and proc.returncode == 0:
            status = "FAILED (expected a failing test)"

        print(f"--- {status} in {elapsed:.1f}s -> {log_path.relative_to(ROOT)}")
        summary.append((rel, status))
        passed += ok
        failed += not ok

    print("\n" + "=" * 60)
    print(f"SUMMARY: {passed} ok, {failed} failed")
    for rel, status in summary:
        print(f"  [{status}] {rel}")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
