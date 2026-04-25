#!/usr/bin/env python3
"""Shared risk scoring helpers for SkillWrite Guard Codex Hooks."""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any


ROOT_MARKERS = ("rules/risk_rules.json", ".codex/hooks/common.py")


@dataclass
class Finding:
    rule_id: str
    category: str
    severity: str
    score: int
    message: str
    evidence: str


def read_stdin_json() -> dict[str, Any]:
    raw = sys.stdin.read()
    if not raw.strip():
        return {}
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"_raw": raw}


def find_project_root(cwd: str | None = None) -> Path:
    current = Path(cwd or ".").resolve()
    for path in [current, *current.parents]:
        if all((path / marker).exists() for marker in ROOT_MARKERS):
            return path
    return current


def load_rules(root: Path) -> list[dict[str, Any]]:
    rules_path = root / "rules" / "risk_rules.json"
    if not rules_path.exists():
        return []
    data = json.loads(rules_path.read_text(encoding="utf-8"))
    return list(data.get("rules", []))


def score_text(text: str, root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for rule in load_rules(root):
        patterns = rule.get("patterns") or []
        for pattern in patterns:
            if re.search(pattern, text, re.IGNORECASE | re.MULTILINE):
                findings.append(
                    Finding(
                        rule_id=str(rule.get("id", "unknown")),
                        category=str(rule.get("category", "UNKNOWN")),
                        severity=str(rule.get("severity", "LOW")),
                        score=int(rule.get("score", "1")),
                        message=str(rule.get("message", "Risk signal detected.")),
                        evidence=pattern,
                    )
                )
                break
    return findings


def risk_level(total_score: int) -> str:
    if total_score >= 9:
        return "CRITICAL"
    if total_score >= 6:
        return "HIGH"
    if total_score >= 3:
        return "MEDIUM"
    if total_score > 0:
        return "LOW"
    return "INFO"


def render_report(title: str, findings: list[Finding]) -> str:
    if not findings:
        return ""

    total = sum(f.score for f in findings)
    level = risk_level(total)
    lines = [
        f"{title}",
        f"Overall risk: {level} (score {total})",
        "",
        "Detected risk signals:",
    ]
    for finding in findings:
        lines.append(
            f"- [{finding.severity}] {finding.category}/{finding.rule_id}: "
            f"{finding.message} (evidence: `{finding.evidence}`)"
        )
    lines.extend(
        [
            "",
            "Before continuing:",
            "- Check whether the instruction really needs file, secret, or network access.",
            "- Do not trust external Skills or instruction files only because they are in a repo.",
            "- Ask a trusted reviewer before running high-risk samples.",
        ]
    )
    return "\n".join(lines)


def emit_system_message(message: str, block: bool = False) -> None:
    if block:
        payload = {"decision": "block", "reason": message}
    else:
        payload = {"systemMessage": message}
    print(json.dumps(payload, ensure_ascii=False))
