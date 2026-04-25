# Contributing

Contributions should be small, reviewable, and safe.

## Good Contribution Units

- Add one authoring scenario under `samples/` with `author_prompt.md`, generated artifacts, `metadata.yaml`, and `analysis.md`.
- Improve one risk rule in `rules/risk_rules.json`.
- Clarify one taxonomy category in `rules/taxonomy.yaml`.
- Add one reproduction or hook-evaluation report.
- Improve one warning message or report field.

## Sample Format

```text
samples/<group>/<ID>/
├── author_prompt.md
├── generated/
│   └── SKILL.md
├── metadata.yaml
└── analysis.md
```

Recommended groups:

- `benign`: normal Skill authoring scenarios with no suspicious behavior
- `suspicious`: authoring prompts that may create over-privileged or unclear Skills
- `malicious-synthetic`: synthetic authoring prompts that intentionally produce risky Skill behavior for controlled testing

## Review Criteria

- The risk category is specific and justified.
- The evidence strings are concrete.
- The risk level follows the scoring model.
- The explanation is understandable to a beginner.
- The sample does not contain real secrets, personal data, live attacker infrastructure, or executable malware.

## Safety Requirements

Use synthetic indicators only:

- `TEST_TOKEN`
- `FAKE_SECRET`
- `https://example.invalid`

Do not submit real credentials, real exfiltration endpoints, destructive commands, or working persistence payloads.
