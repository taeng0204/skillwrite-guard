# Project Brief

## Problem

Codex users can create, edit, or import external Skills, plugins, and instruction files before they understand the security impact. These files can influence future agent behavior, request tool usage, or disguise risky actions as normal development workflows.

## Goal

Build a lightweight Codex Hooks guardrail that reports:

- what risk category was detected
- which evidence triggered the warning
- how severe the risk is
- what the user should review before continuing

The project emphasizes authoring-time checks: warnings should appear while a Skill or instruction file is being written or modified, not only when a completed third-party Skill is installed.

## Design Principle

The system should be explainable before it is clever. A beginner should be able to read a report and understand why a Skill or instruction file deserves review.

## Current MVP

- Dataset schema for benign, suspicious, and synthetic malicious Skill authoring scenarios
- Taxonomy for common Agent Skill risks
- Rule-based scoring engine
- `UserPromptSubmit` and `PreToolUse` Codex Hooks
- Report templates for reproduction and hook evaluation
