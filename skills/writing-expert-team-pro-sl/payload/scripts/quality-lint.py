#!/usr/bin/env python3
"""Quality lint: readability + anti-AI-cliche scan for a single article.

Scans 12 high-risk patterns defined in references/anti-ai-cliche.md
and reports counts + density against adjustable thresholds.

Usage:
    python3 scripts/quality-lint.py <article.md> [--json]

Exit code 0 when within thresholds, 1 when any hard threshold exceeded.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

THRESHOLDS = {
    "dash_density_per_500": 1,       # 「——」 per 500 chars
    "contrast_not_but_per_doc": 1,   # 不是...而是... per doc
    "template_closer_per_doc": 0,    # 综上所述 / 总的来说 etc.
    "self_ref_as_ai_per_doc": 0,     # 作为一个 AI (hard)
    "absolute_per_doc": 2,           # 最 / 第一 / 唯一
}

PATTERNS = {
    "dash": "——",
    "contrast": r"不是.{0,12}而是",
    "template_closer": r"综上所述|总而言之|总的来说|综上|不难发现|值得一提的是",
    "self_ref_ai": r"作为一个\s*AI|作为语言模型|作为一个大模型",
    "absolute": r"最|第一|唯一|公认|众所周知|毋庸置疑|无与伦比",
    "personify": r"数据.{0,6}说话|时间.{0,6}回答|.{0,4}(赋能|抓手|闭环)",
}


def count(pattern: str, text: str) -> int:
    return len(re.findall(pattern, text))


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: python3 scripts/quality-lint.py <article.md> [--json]")
        return 2

    path = Path(sys.argv[1])
    if not path.exists():
        print(f"file not found: {path}")
        return 2

    text = path.read_text(encoding="utf-8")
    total_chars = len(text)

    counts = {name: count(pat, text) for name, pat in PATTERNS.items()}
    dash_density = counts["dash"] / max(total_chars, 1) * 500

    metrics = {
        "total_chars": total_chars,
        "dash_count": counts["dash"],
        "dash_density_per_500": round(dash_density, 2),
        "contrast_count": counts["contrast"],
        "template_closer_count": counts["template_closer"],
        "self_ref_ai_count": counts["self_ref_ai"],
        "absolute_count": counts["absolute"],
        "personify_count": counts["personify"],
    }

    violations: list[str] = []
    if dash_density > THRESHOLDS["dash_density_per_500"]:
        violations.append(f"dash density {dash_density:.2f} > {THRESHOLDS['dash_density_per_500']}")
    if counts["contrast"] > THRESHOLDS["contrast_not_but_per_doc"]:
        violations.append(f"contrast '不是...而是' {counts['contrast']} > {THRESHOLDS['contrast_not_but_per_doc']}")
    if counts["template_closer"] > THRESHOLDS["template_closer_per_doc"]:
        violations.append(f"template closer {counts['template_closer']} > {THRESHOLDS['template_closer_per_doc']}")
    if counts["self_ref_ai"] > THRESHOLDS["self_ref_as_ai_per_doc"]:
        violations.append(f"self-ref '作为AI' {counts['self_ref_ai']} > 0 (hard)")
    if counts["absolute"] > THRESHOLDS["absolute_per_doc"]:
        violations.append(f"absolute terms {counts['absolute']} > {THRESHOLDS['absolute_per_doc']}")

    result = {
        "file": str(path),
        "metrics": metrics,
        "thresholds": THRESHOLDS,
        "violations": violations,
        "pass": len(violations) == 0,
    }

    if "--json" in sys.argv:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"quality-lint: {path.name}")
        print(f"  chars={total_chars} dash_density={dash_density:.2f}/500")
        print(f"  contrast={counts['contrast']} closer={counts['template_closer']} "
              f"self_ref={counts['self_ref_ai']} absolute={counts['absolute']} "
              f"personify={counts['personify']}")
        if violations:
            print("  VIOLATIONS:")
            for v in violations:
                print(f"    - {v}")
        else:
            print("  PASS: within thresholds")

    return 0 if not violations else 1


if __name__ == "__main__":
    sys.exit(main())
