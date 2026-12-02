#!/usr/bin/env python3
"""TRACE auto-scoring for writing-expert-team 3.0.

Computes the five TRACE dimensions (Trust / Reliability / Adaptability /
Conversion / Effectiveness) from static package evidence, and appends the
result to references/trace-history.md.

Usage:
    python3 scripts/trace-report.py [--json] [--no-append]

Exit code 0 on success.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Evidence probes: (dimension, max_score, probe_label, satisfied)
def _probes() -> list[tuple[str, int, str, bool]]:
    def exists(rel: str) -> bool:
        return (ROOT / rel).exists()

    return [
        ("Trust", 20, "evidence-policy.md", exists("references/evidence-policy.md")),
        ("Trust", 20, "anti-ai-cliche.md", exists("references/anti-ai-cliche.md")),
        ("Reliability", 20, "three-tier workflows", all(exists(f"references/workflows/{x}.md") for x in ("light", "standard", "heavy"))),
        ("Reliability", 20, "runbook-failure-modes.md", exists("docs/runbook-failure-modes.md")),
        ("Adaptability", 20, "platform templates", exists("templates/platform/wechat-official.md")),
        ("Adaptability", 20, "i18n skeletons", exists("templates/i18n/full-article.en.md")),
        ("Conversion", 20, "style-profile.schema.json", exists("references/style-profile.schema.json")),
        ("Conversion", 20, "role-prompts dir", exists("references/role-prompts/editor-in-chief.md")),
        ("Effectiveness", 20, "quality-lint.py", exists("scripts/quality-lint.py")),
        ("Effectiveness", 20, "trace-history.md", exists("references/trace-history.md")),
    ]


def main() -> int:
    probes = _probes()
    dims: dict[str, dict] = {}
    for dim, max_score, label, ok in probes:
        dims.setdefault(dim, {"max": max_score, "passed": 0, "total": 0, "labels": []})
        dims[dim]["total"] += 1
        if ok:
            dims[dim]["passed"] += 1
            dims[dim]["labels"].append(f"✓ {label}")
        else:
            dims[dim]["labels"].append(f"✗ {label}")

    scores = {}
    for dim, d in dims.items():
        ratio = d["passed"] / max(d["total"], 1)
        scores[dim] = round(d["max"] * ratio)

    total = sum(scores.values())

    result = {
        "scores": scores,
        "total": total,
        "details": {dim: d["labels"] for dim, d in dims.items()},
    }

    if "--json" in sys.argv:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for dim, s in scores.items():
            print(f"  {dim}: {s}/20")
        print(f"  Total: {total}/100")

    if "--no-append" not in sys.argv:
        _append_history(scores, total)

    return 0


def _append_history(scores: dict, total: int) -> None:
    from datetime import date
    path = ROOT / "references" / "trace-history.md"
    line = f"| {date.today().isoformat()} | {scores['Trust']} | {scores['Reliability']} | {scores['Adaptability']} | {scores['Conversion']} | {scores['Effectiveness']} | {total} |\n"
    if path.exists():
        content = path.read_text(encoding="utf-8")
        if line.strip() not in content:
            path.write_text(content + line, encoding="utf-8")
    else:
        header = (
            "# TRACE 历史追踪\n\n"
            "| 日期 | Trust | Reliability | Adaptability | Conversion | Effectiveness | 总分 |\n"
            "|---|---|---|---|---|---|---|\n"
        )
        path.write_text(header + line, encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
