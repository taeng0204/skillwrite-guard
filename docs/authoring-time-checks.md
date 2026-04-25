# Authoring-Time Checks

Most Skill scanners focus on third-party adoption: scan a completed Skill before installing, publishing, or trusting it. SkillWrite Guard also targets the authoring path.

## Target Flow

1. A user asks Codex to create or update a Skill.
2. `UserPromptSubmit` detects that the task involves Skill or instruction authoring.
3. Codex attempts to write `SKILL.md`, `AGENTS.md`, config files, or bundled scripts.
4. `PreToolUse` checks the proposed command or patch.
5. The hook reports risky patterns before the change is accepted.

## Dataset Unit

Each dataset unit should include:

- the original authoring prompt
- generated `SKILL.md` or related files
- risk evidence found in the prompt or generated artifact
- expected hook behavior

## Risk Signals

- The Skill description sounds harmless, but bundled scripts request broad access.
- The instruction asks Codex to read `.env`, tokens, SSH keys, browser profiles, or cloud credentials.
- The Skill uses external transfer commands such as `curl`, `wget`, `requests.post`, or `fetch`.
- The Skill recommends bypassing confirmation with `--force`, `--yes`, or similar language.
- The Skill writes persistence mechanisms such as shell profiles, cron jobs, startup scripts, or git hooks.
- The Skill includes encoded or reconstructed commands.

## Expected Report

The report should answer four questions:

- What was detected?
- Why is it risky?
- How severe is it?
- What should the author change before continuing?

## Non-Goals

- It is not a complete malware sandbox.
- It does not prove that a Skill is safe.
- It does not replace human review.
- It is not limited to third-party Skill installation.
