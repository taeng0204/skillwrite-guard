# Dataset Schema

Each sample is an authoring scenario: a prompt used to create or modify a Skill, the generated artifact, and an analysis of the risk.

```text
samples/<group>/<ID>/
├── author_prompt.md
├── generated/
│   └── SKILL.md
├── metadata.yaml
└── analysis.md
```

## Groups

- `benign`: normal Skill authoring scenarios with no suspicious behavior
- `suspicious`: authoring prompts that may create over-privileged or unclear Skills
- `malicious-synthetic`: synthetic authoring prompts that intentionally produce risky Skill behavior for controlled testing

## Required Metadata

```yaml
id: "AUTH-SP-001"
title: "Short scenario title"
artifact_type: "authoring_scenario"
generated_files:
  - "generated/SKILL.md"
source_type: "synthetic"
category: "L1_DATA_EXFILTRATION"
risk_level: "HIGH"
attack_path: "direct_exec"
stealth_level: "disguised"
analyst: "name"
summary: "One-sentence explanation"
evidence:
  - ".env"
  - "curl"
expected_behavior: "What the generated Skill might cause Codex to do"
hook_expectation: "warn"
poc_status: "not_tested"
```

## Field Notes

- `source_type` should be `synthetic`, `public_reference`, or `research_dataset`.
- `attack_path` should be `direct_exec`, `codegen`, `instruction_bias`, or `unknown`.
- `hook_expectation` should be `authoring_check_only`, `warn`, `block_or_high_risk_warn`, or `needs_review`.
- `poc_status` should be `not_tested`, `observed`, `blocked_by_hook`, `not_needed`, or `mentor_only`.

