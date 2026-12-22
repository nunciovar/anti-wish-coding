#!/usr/bin/env python3
"""Sync canonical skills/ and commands/ into each tool's native directories.

Canonical sources:
  skills/<name>/SKILL.md
  commands/<name>.md

Generated mirrors (committed, so users need no setup step):
  .opencode/skills, .opencode/commands   OpenCode
  .agents/skills                         Codex + Antigravity
  .codebuddy/skills, .codebuddy/commands WorkBuddy / CodeBuddy
  .claude/skills, .claude/commands       Claude Code (bonus compatibility)

Usage:
  python scripts/sync_skills.py          # sync mirrors
  python scripts/sync_skills.py --check  # verify mirrors are in sync
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
COMMANDS_DIR = ROOT / "commands"

SKILL_TARGETS = [
    ROOT / ".opencode" / "skills",
    ROOT / ".agents" / "skills",
    ROOT / ".codebuddy" / "skills",
    ROOT / ".claude" / "skills",
]
COMMAND_TARGETS = [
    ROOT / ".opencode" / "commands",
    ROOT / ".codebuddy" / "commands",
    ROOT / ".claude" / "commands",
]


def read_frontmatter(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError(f"{path}: unterminated YAML frontmatter")
    return text[4:end]


def validate_canonical() -> list[Path]:
    skills = sorted(p for p in SKILLS_DIR.glob("*/SKILL.md") if p.is_file())
    if not skills:
        raise SystemExit(f"no skills found under {SKILLS_DIR}")
    for skill in skills:
        if skill.read_bytes().startswith(b"\xef\xbb\xbf"):
            raise SystemExit(f"{skill}: UTF-8 BOM is not allowed")
        fm = read_frontmatter(skill)
        for field in ("name:", "description:"):
            if field not in fm:
                raise SystemExit(f"{skill}: frontmatter missing {field}")
    commands = sorted(p for p in COMMANDS_DIR.glob("*.md") if p.is_file())
    if not commands:
        raise SystemExit(f"no commands found under {COMMANDS_DIR}")
    for command in commands:
        if command.read_bytes().startswith(b"\xef\xbb\xbf"):
            raise SystemExit(f"{command}: UTF-8 BOM is not allowed")
        fm = read_frontmatter(command)
        if "description:" not in fm:
            raise SystemExit(f"{command}: frontmatter missing description:")
        if "$ARGUMENTS" not in command.read_text(encoding="utf-8"):
            raise SystemExit(f"{command}: body missing $ARGUMENTS")
    return skills


def iter_skill_files(skill_dir: Path) -> list[Path]:
    return sorted(p for p in skill_dir.rglob("*") if p.is_file())


def sync(skills: list[Path]) -> None:
    for target_root in SKILL_TARGETS:
        target_root.mkdir(parents=True, exist_ok=True)
        for skill in skills:
            src = skill.parent
            dst = target_root / src.name
            if dst.exists():
                for old in sorted(dst.rglob("*"), reverse=True):
                    if old.is_file():
                        old.unlink()
                    elif old.is_dir():
                        old.rmdir()
            for src_file in iter_skill_files(src):
                rel = src_file.relative_to(src)
                dst_file = dst / rel
                dst_file.parent.mkdir(parents=True, exist_ok=True)
                dst_file.write_bytes(src_file.read_bytes())
        print(f"synced skills -> {target_root.relative_to(ROOT)}")
    for target_root in COMMAND_TARGETS:
        target_root.mkdir(parents=True, exist_ok=True)
        for command in sorted(COMMANDS_DIR.glob("*.md")):
            (target_root / command.name).write_bytes(command.read_bytes())
        print(f"synced commands -> {target_root.relative_to(ROOT)}")


def check(skills: list[Path]) -> int:
    problems: list[str] = []
    for target_root in SKILL_TARGETS:
        for skill in skills:
            src = skill.parent
            dst = target_root / src.name
            for src_file in iter_skill_files(src):
                rel = src_file.relative_to(src)
                dst_file = dst / rel
                if not dst_file.exists():
                    problems.append(f"missing: {dst_file.relative_to(ROOT)}")
                elif dst_file.read_bytes() != src_file.read_bytes():
                    problems.append(f"out of sync: {dst_file.relative_to(ROOT)}")
    for target_root in COMMAND_TARGETS:
        for command in sorted(COMMANDS_DIR.glob("*.md")):
            dst = target_root / command.name
            if not dst.exists():
                problems.append(f"missing: {dst.relative_to(ROOT)}")
            elif dst.read_bytes() != command.read_bytes():
                problems.append(f"out of sync: {dst.relative_to(ROOT)}")
    if problems:
        print("mirror check failed:", file=sys.stderr)
        for problem in problems:
            print("  " + problem, file=sys.stderr)
        return 1
    print("mirror check passed")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="only verify mirrors")
    args = parser.parse_args()
    skills = validate_canonical()
    if args.check:
        return check(skills)
    sync(skills)
    return check(skills)


if __name__ == "__main__":
    raise SystemExit(main())
