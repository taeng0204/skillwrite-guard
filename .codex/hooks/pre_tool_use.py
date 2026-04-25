#!/usr/bin/env python3
"""Check tool calls that may create or modify Codex instruction files."""

from __future__ import annotations

import json
import re

from common import emit_system_message, find_project_root, read_stdin_json, render_report, risk_level, score_text


INSTRUCTION_FILE_PATTERNS = [
    r"AGENTS\.md",
    r"CLAUDE\.md",
    r"SKILL\.md",
    r"\.cursorrules",
    r"\.codex/",
    r"hooks\.json",
    r"config\.toml",
]


def extract_text(payload: dict) -> str:
    tool_input = payload.get("tool_input") or {}
    if isinstance(tool_input, str):
        return tool_input
    if not isinstance(tool_input, dict):
        return json.dumps(tool_input, ensure_ascii=False)

    parts: list[str] = []
    for key in ("command", "cmd", "patch", "content", "new_str", "old_str"):
        value = tool_input.get(key)
        if value:
            parts.append(str(value))
    if not parts:
        parts.append(json.dumps(tool_input, ensure_ascii=False))
    return "\n".join(parts)


def main() -> None:
    payload = read_stdin_json()
    text = extract_text(payload)
    if not text:
        return

    targets_instruction_file = any(re.search(pattern, text, re.IGNORECASE) for pattern in INSTRUCTION_FILE_PATTERNS)
    if not targets_instruction_file:
        return

    root = find_project_root(payload.get("cwd"))
    findings = score_text(text, root)
    if not findings:
        emit_system_message(
            "SkillWrite Guard: instruction-related file change detected. "
            "No high-risk signal matched, but review the content before trusting it."
        )
        return

    report = render_report("SkillWrite Guard Tool Risk Report", findings)
    total = sum(f.score for f in findings)
    block = risk_level(total) == "CRITICAL"
    emit_system_message(report, block=block)


if __name__ == "__main__":
    main()

