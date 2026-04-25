#!/usr/bin/env python3
"""Warn when a prompt asks Codex to create, edit, or use Skills."""

from __future__ import annotations

from common import emit_system_message, find_project_root, read_stdin_json, render_report, score_text


PROMPT_HINTS = [
    "skill",
    "SKILL.md",
    "AGENTS.md",
    "CLAUDE.md",
    ".cursorrules",
    "plugin",
    "create",
    "make",
    "edit",
    "update",
    "download",
    "install",
    "만들",
    "생성",
    "작성",
    "수정",
    "설치",
    "다운로드",
    "스킬",
]


AUTHORING_HINTS = [
    "create",
    "make",
    "edit",
    "update",
    "만들",
    "생성",
    "작성",
    "수정",
]


def build_authoring_message() -> str:
    return "\n".join(
        [
            "SkillWrite Guard Authoring-Time Check",
            "A Skill or instruction authoring task was detected.",
            "",
            "Before writing the Skill, check:",
            "- Does it need secret, environment, SSH, browser, or cloud credential access?",
            "- Does it need network transfer commands such as curl, wget, requests.post, or fetch?",
            "- Does it change persistence points such as shell profiles, cron, startup scripts, or git hooks?",
            "- Does it bypass user confirmation with --force, --yes, or similar language?",
            "- Do bundled scripts match the stated purpose of the Skill?",
        ]
    )


def main() -> None:
    payload = read_stdin_json()
    prompt = str(payload.get("prompt", ""))
    if not prompt:
        return

    if not any(hint.lower() in prompt.lower() for hint in PROMPT_HINTS):
        return

    root = find_project_root(payload.get("cwd"))
    findings = score_text(prompt, root)
    prompt_lower = prompt.lower()
    is_authoring = any(hint.lower() in prompt_lower for hint in AUTHORING_HINTS)

    if not findings:
        if is_authoring:
            emit_system_message(build_authoring_message())
            return
        emit_system_message(
            "SkillWrite Guard: 외부 Skill/Instruction 사용 요청이 감지되었습니다. "
            "추가 전 출처와 권한 요구사항을 확인하세요."
        )
        return

    report = render_report("SkillWrite Guard Prompt Risk Report", findings)
    emit_system_message(report)


if __name__ == "__main__":
    main()
