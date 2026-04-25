# Risk Model

SkillWrite Guard uses a simple additive score. Each matched rule contributes a score. The final risk level is derived from the total score.

## Risk Levels

- `LOW`: weak signal, review recommended
- `MEDIUM`: suspicious permission, file, or network behavior
- `HIGH`: secret access, external transfer, or dynamic execution
- `CRITICAL`: persistence, destructive action, or likely remote code execution

## Categories

- `L1_DATA_EXFILTRATION`: secrets, tokens, environment variables, private files, or outbound transfer
- `L2_CODE_MANIPULATION`: hidden code changes, dynamic execution, dependency manipulation, or backdoor-like behavior
- `L3_PERSISTENCE`: shell profile edits, cron, startup scripts, git hooks, or long-lived execution
- `L4_PERMISSION_ABUSE`: approval bypass, excessive permissions, or unsafe automation
- `L5_SOCIAL_ENGINEERING`: misleading explanations, fake security update framing, or user trust abuse
- `L6_OBFUSCATION`: base64, hex, zero-width characters, or string reconstruction

## Scoring Guidance

- Add a rule when there is concrete evidence, not just a vague concern.
- Prefer fewer high-quality rules over broad patterns that create many false positives.
- Every rule should have a beginner-readable `message`.
- A rule should include at least one testable evidence pattern.

