#!/usr/bin/env python3
"""Run smoke regression for writing-expert-team 3.0.

Reads tests/cases/st-*.json and verifies each case's presence, schema,
and pass criteria. This is a structural regression: it confirms the
case set is complete and well-formed, and cross-checks count against
skillhub.json quality.smoke_tests.

Usage:
    python3 scripts/run-smoke.py [--json]

Exit code 0 when all cases pass, 1 otherwise.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CASES_DIR = ROOT / "tests" / "cases"

REQUIRED_FIELDS = [
    "id",
    "title",
    "input",
    "expected_patterns",
    "output_schema",
    "pass_criteria",
    "rubric_weights",
    "required_pass",
]

RUBRIC_TOTAL = 100


def main() -> int:
    cases = sorted(CASES_DIR.glob("st-*.json"))
    results: list[dict] = []
    errors: list[str] = []

    if not cases:
        errors.append("no st-*.json cases found under tests/cases/")
        _report(results, errors)
        return 1

    for path in cases:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{path.name}: invalid JSON: {exc}")
            continue

        case_id = data.get("id", path.stem)
        missing = [f for f in REQUIRED_FIELDS if f not in data]
        if missing:
            errors.append(f"{case_id}: missing fields {missing}")

        rubric = data.get("rubric_weights", {})
        total = sum(rubric.values()) if isinstance(rubric, dict) else 0
        if total != RUBRIC_TOTAL:
            errors.append(f"{case_id}: rubric_weights sum {total} != {RUBRIC_TOTAL}")

        ok = not missing and total == RUBRIC_TOTAL
        results.append({
            "id": case_id,
            "title": data.get("title", ""),
            "pass": ok,
            "schema": data.get("output_schema", ""),
        })

    # cross-check count against skillhub.json
    skillhub = ROOT / "skillhub.json"
    if skillhub.exists():
        meta = json.loads(skillhub.read_text(encoding="utf-8"))
        declared = meta.get("quality", {}).get("smoke_tests")
        actual = len(cases)
        if declared is not None and int(declared) != actual:
            errors.append(f"skillhub.json smoke_tests={declared} but cases={actual}")

    _report(results, errors)
    return 1 if errors else 0


def _report(results: list[dict], errors: list[str]) -> None:
    as_json = "--json" in sys.argv
    passed = sum(1 for r in results if r["pass"])
    total = len(results)

    if as_json:
        print(json.dumps({
            "total": total,
            "passed": passed,
            "failed": total - passed,
            "cases": results,
            "errors": errors,
        }, ensure_ascii=False, indent=2))
    else:
        print(f"writing-expert-team smoke regression: {passed}/{total} passed")
        for r in results:
            mark = "PASS" if r["pass"] else "FAIL"
            print(f"  [{mark}] {r['id']} ({r['schema']}) {r['title']}")
        for e in errors:
            print(f"  [ERROR] {e}")


if __name__ == "__main__":
    sys.exit(main())
