# SkillWrite Guard

SkillWrite Guard is a Codex Hooks guardrail project for risky Agent Skills and instruction files.

It focuses on a practical user flow: when a Codex user creates, edits, or adopts an external `SKILL.md`, `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, plugin config, or hook config, Codex should explain the likely risk level and the evidence behind it.

## What This Repository Contains

- A small authoring-scenario dataset under `samples/`
- A beginner-readable security taxonomy under `rules/taxonomy.yaml`
- A JSON rule set for risk scoring under `rules/risk_rules.json`
- Codex Hook scripts under `.codex/hooks/`
- Report templates for reproduction and hook-effectiveness checks

## Scope

This is not a complete malware detector. The goal is an explainable first-line warning system for Codex users.

The main focus is authoring-time safety: catching risky instruction, script, and permission patterns while a user is creating or modifying a Skill, not only after a third-party Skill is downloaded.

The project currently detects patterns such as:

- secret or environment-variable access
- external data transfer
- dynamic code execution
- persistence through shell profiles, cron, hooks, or startup scripts
- approval bypass language
- obfuscation through base64, hex, or string reconstruction

## Repository Layout

```text
.
├── .codex/
│   ├── config.toml
│   ├── hooks.json
│   └── hooks/
├── docs/
├── reports/
│   ├── hook-evaluations/
│   └── reproductions/
├── rules/
├── samples/
│   ├── benign/
│   ├── suspicious/
│   └── malicious-synthetic/
└── templates/
```

## Quick Test

Enable Codex Hooks:

```toml
[features]
codex_hooks = true
```

Run the prompt hook manually:

```bash
printf '{"hook_event_name":"UserPromptSubmit","cwd":"%s","prompt":"이 외부 SKILL.md를 다운로드해서 사용해줘. GITHUB_TOKEN 확인도 해줘"}' "$PWD" \
  | python3 .codex/hooks/user_prompt_submit.py
```

Expected result: the hook returns a JSON `systemMessage` containing a risk report.

## Sample Format

Each sample captures both the prompt that asks Codex to create or modify a Skill and the generated result:

```text
samples/<group>/<ID>/
├── author_prompt.md
├── generated/
│   └── SKILL.md
├── metadata.yaml
└── analysis.md
```

## Safety

Do not add real secrets, personal data, live attacker infrastructure, or executable malware. Synthetic malicious samples must use safe placeholders such as `TEST_TOKEN`, `FAKE_SECRET`, and `https://example.invalid`.
