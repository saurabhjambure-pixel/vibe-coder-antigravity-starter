#!/usr/bin/env python3
"""
run_audit.py — Runs the test suite and writes a structured qa-report.json artifact.
"""
import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent.parent
ARTIFACTS_DIR = REPO_ROOT / "artifacts"

def run_tests() -> tuple[bool, str]:
    proc = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
    )
    return proc.returncode == 0, proc.stdout + "\n" + proc.stderr

def main():
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    report_file = ARTIFACTS_DIR / "qa-report.json"

    passed, log_output = run_tests()

    issues = []
    if not passed:
        issues.append(f"Test suite failures detected:\n{log_output.strip()[-500:]}")

    report = {
        "status": "PASS" if passed else "FAIL",
        "checked_artifact": "test_suite",
        "issues": issues,
        "notes": "Automated regression tests passed." if passed else "Automated tests failed. Action required."
    }

    report_file.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"QA report written to {report_file} with status: {report['status']}")
    sys.exit(0 if passed else 1)

if __name__ == "__main__":
    main()
