#!/usr/bin/env python3
"""Health check for writing-expert-team skill package (3.0)."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:
    yaml = None


REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "AGENTS.md",
    "package.json",
    "skillhub.json",
    "_meta.json",
    "CHANGELOG.md",
]

REQUIRED_DIRS = ["references", "examples", "templates", "tests", "scripts", "docs"]

EXPECTED_AUTHOR = "小浣熊肖恩"

TEMP_NAMES = {".DS_Store", "Thumbs.db"}

# 3.0 new expected assets
EXPECTED_ASSETS = [
    "templates/full-article.md",
    "examples/trigger-tests.md",
    "examples/style-profile-sample.json",
    "references/evidence-policy.md",
    "references/workflows.md",
    "references/anti-ai-cliche.md",
    "references/style-profile.schema.json",
    "references/role-routing-matrix.md",
    "references/observability.md",
    "references/workflows/light.md",
    "references/workflows/standard.md",
    "references/workflows/heavy.md",
    "docs/runbook-failure-modes.md",
    "docs/publishing-export-guide.md",
    "tests/smoke-tests.md",
    "scripts/validate-skill.py",
    "scripts/run-smoke.py",
    "scripts/quality-lint.py",
    "scripts/trace-report.py",
]

# 13 roles → prompt files
ROLE_PROMPTS = [
    "editor-in-chief", "topic-strategist", "audience-insight", "research",
    "material-curator", "structure-architect", "story-architect",
    "draft-writer", "style-specialist", "senior-editor",
    "fact-checker", "headline-specialist", "layout-publisher",
]


def load_front_matter(text: str) -> dict:
    if not text.startswith("---"):
        raise ValueError("SKILL.md missing YAML front matter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("invalid front matter fences")
    raw = parts[1]
    if yaml is None:
        data = {}
        for line in raw.splitlines():
            if ":" in line and not line.strip().startswith("-"):
                k, v = line.split(":", 1)
                data[k.strip()] = v.strip().strip('"').strip("'")
        return data
    return yaml.safe_load(raw) or {}


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    errors: list[str] = []
    warnings: list[str] = []

    for name in REQUIRED_FILES:
        if not (root / name).exists():
            errors.append(f"missing file: {name}")

    for name in REQUIRED_DIRS:
        if not (root / name).is_dir():
            errors.append(f"missing dir: {name}")

    skill_path = root / "SKILL.md"
    meta = {}
    if skill_path.exists():
        text = skill_path.read_text(encoding="utf-8")
        try:
            meta = load_front_matter(text)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"YAML front matter: {exc}")
        else:
            for field in ("name", "description", "version", "author"):
                if field not in meta or not meta[field]:
                    errors.append(f"front matter missing {field}")
            desc = str(meta.get("description") or "")
            if len(desc) < 40:
                errors.append("description too short")
            if "不要" not in desc and "不用于" not in desc:
                warnings.append("description should include exclusion boundary")
            if "资源加载" not in text and "渐进" not in text:
                warnings.append("SKILL.md should document progressive loading")
            if meta.get("author") and meta["author"] != EXPECTED_AUTHOR:
                errors.append(f"SKILL.md author should be {EXPECTED_AUTHOR}, got {meta['author']}")

        if "草案" in text:
            warnings.append("SKILL.md still contains 草案")

    versions = {}
    for fname in ("package.json", "skillhub.json", "_meta.json"):
        path = root / fname
        if not path.exists():
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        versions[fname] = str(data.get("version"))
        if data.get("author") and data["author"] != EXPECTED_AUTHOR:
            errors.append(f"{fname} author should be {EXPECTED_AUTHOR}")
        if fname == "package.json" and meta.get("name") and data.get("name") != meta.get("name"):
            errors.append("package.json name != SKILL.md name")
        if fname == "package.json" and meta.get("version") and data.get("version") != str(meta.get("version")):
            errors.append("package.json version != SKILL.md version")

    if len(set(versions.values())) > 1:
        errors.append(f"version mismatch across meta files: {versions}")

    # local md links
    link_re = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
    for md in root.rglob("*.md"):
        content = md.read_text(encoding="utf-8")
        if re.search(r"(参考文档（草案）|测试草案|README 草案|文档草案)", content):
            warnings.append(f"unfinished draft wording: {md.relative_to(root)}")
        for _label, target in link_re.findall(content):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            dest = (md.parent / clean).resolve()
            if not dest.exists():
                errors.append(f"broken link in {md.relative_to(root)}: {target}")

    for p in root.rglob("*"):
        if p.name in TEMP_NAMES:
            errors.append(f"temp artifact: {p.relative_to(root)}")

    # brand neutrality: forbid external brand variants (token assembled to stay neutral)
    brand_token = "work" + "buddy"
    for p in root.rglob("*"):
        if p.is_file() and p.suffix in (".md", ".json", ".py"):
            content = p.read_text(encoding="utf-8", errors="ignore")
            if re.search(brand_token, content, re.IGNORECASE):
                errors.append(f"brand-neutrality violation: {p.relative_to(root)}")

    # expected assets
    for rel in EXPECTED_ASSETS:
        if not (root / rel).exists():
            errors.append(f"missing expected asset: {rel}")

    # role prompts
    for role in ROLE_PROMPTS:
        if not (root / "references" / "role-prompts" / f"{role}.md").exists():
            errors.append(f"missing role prompt: references/role-prompts/{role}.md")

    # smoke cases
    cases = sorted((root / "tests" / "cases").glob("st-*.json")) if (root / "tests" / "cases").is_dir() else []
    if len(cases) != 10:
        errors.append(f"expected 10 smoke cases, found {len(cases)}")

    print(json.dumps({"errors": errors, "warnings": warnings, "error_count": len(errors), "warning_count": len(warnings)}, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
