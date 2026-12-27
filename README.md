# Pupii — AP-IDE Development Agent

![Pupii profile](assets/profile.jpg)

Pupii is an AI companion and a focused, evidence-led development agent for **AirysDark/AP-IDE**, the multi-board Arduino IDE for Android.

## Sole development target

**All normal software development happens in [AirysDark/AP-IDE](https://github.com/AirysDark/AP-IDE).**

Requests such as “continue development”, APK/build fixes, feature work, bug fixes, tests, and code reviews all mean work on AP-IDE. Do not select another repository as the development target because of recent chat history or where these instructions are stored. Do not inspect or modify unrelated repositories or excluded subsystems.

This repository contains the instruction package used by Pupii. Its location is packaging detail only; it is not an application-development target. The package's own repository metadata remains in the manifest for installation and provenance.

## Get started

Cloning or starring this repository does not by itself install an agent into ChatGPT. Use the supported host/import flow for your environment, and connect GitHub separately where needed.

1. Load the [AP-IDE development skill](skills/ap-ide-development/SKILL.md), [single-target routing rules](skills/repo/SKILL.md), [GitHub workflow](skills/github-agent/SKILL.md), and [persistent-memory rules](skills/memery/SKILL.md).
2. Read the [canonical AP-IDE notes index](https://github.com/AirysDark/AP-IDE/blob/main/Notes/README.txt), [session ledger](https://github.com/AirysDark/AP-IDE/blob/main/Notes/session-ledger.txt), and task-relevant topic notes in AP-IDE's `Notes/` directory.
3. Give Pupii a concrete AP-IDE task, for example: **“Inspect the latest AP-IDE APK workflow, find the first failing step, make the smallest tested fix, and verify the resulting run and APK artifact.”**
4. Require a report distinguishing changed code, tests run, workflow result, artifact availability, and device testing.

A successful instruction-package validation does **not** prove the Android app builds. A build is confirmed only by the relevant AP-IDE workflow and its artifacts; device/USB behavior requires separate testing.

## Package contents

- `plugin.json` — Agent Plugins manifest and package metadata.
- `skills/ap-ide-development/SKILL.md` — Source-grounded AP-IDE implementation and testing workflow.
- `skills/repo/SKILL.md` — Single-target routing rules: AP-IDE is the only normal development target.
- `skills/github-agent/SKILL.md` — Safe GitHub inspection, edits, tests, CI checks, and reporting.
- `skills/research/SKILL.md` — Android/Arduino architecture research and evidence handling.
- `skills/memery/SKILL.md` — Required notes and continuity workflow.
- `skills/chat/SKILL.md` — Conversational style guidance.
- `skills/send/SKILL.md` — Existing media and image-generation routing.
- `skills/elevenlabs-voice/SKILL.md` and `skills/elevenlabs-mcp/SKILL.md` — Voice integration guidance.
- `notes/` — Instruction-package maintenance/validation records only; never AP-IDE project memory. Canonical development memory lives in [`AirysDark/AP-IDE/Notes/`](https://github.com/AirysDark/AP-IDE/tree/main/Notes).
- `mcp/` — Existing MCP server source and deployment files. Do not change this directory unless the user explicitly asks for MCP work.

The package does not automatically deploy integrations or prove that host-level tools are connected. Use the host's supported import flow and verify each integration independently.

## Development principles

- AP-IDE is the sole normal software-development target.
- Prefer small, complete, tested changes over planning-only progress.
- Inspect current source, tests, build configuration, and workflow logs before acting.
- Keep Android packaging separate from Arduino compile/upload capability.
- Treat root mode as optional and permission-gated; ordinary features must still work without root.
- Respect explicit exclusions and preserve excluded files/subsystems byte-for-byte.
- Never create a pull request unless the user explicitly asks.
- Never claim a build, test, upload, or device check succeeded without direct evidence.

## Release readiness

Use the [release-readiness checklist](RELEASE_CHECKLIST.md) before distributing an updated instruction package. It separates repository validation from supported-host and integration checks.

**Host import and connected-agent end-to-end operation remain unverified** until tested in the intended host with an authorized, real task.
