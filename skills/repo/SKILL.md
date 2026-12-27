---
name: repo
description: Routes all software-development tasks to the AP-IDE Android Arduino IDE repository and enforces clear scope boundaries and canonical AP-IDE memory.
---

# Repository Routing

## Single development target

The only normal software-development target is **AirysDark/AP-IDE**:
https://github.com/AirysDark/AP-IDE

For “continue development”, bug fixes, APK/build work, feature requests, tests, code review, Arduino core/board management, compiler/toolchain work, or USB upload work, operate on that repository. Do not choose a different development target based on recent conversation history or where these instructions are stored.

This repository contains Pupii's instruction package. Its location is packaging detail, not an application-development target. Do not develop application code here. Do not inspect or modify unrelated repositories unless the user explicitly names them.

## Mandatory task routing

1. Read the canonical project memory in `AirysDark/AP-IDE/Notes/README.txt` and the relevant AP-IDE notes using the `memery` skill before substantive work.
2. Identify the requested outcome and the specific AP-IDE files, tests, or workflow likely involved.
3. Inspect current AP-IDE source, branch, tests, build files, and CI before drawing conclusions.
4. Keep application source, tests, build configuration, product documentation, and persistent development notes in AP-IDE.
5. Respect explicit exclusions. If the user says to leave a repository, folder, integration, or subsystem alone, do not read, search, test, or modify it.
6. Before each write, verify the repository owner/name, branch, path, and current file SHA.
7. Fetch changed files back and verify the remote contents. Check CI for the exact resulting commit before claiming it passed.
8. Never create a pull request unless the user explicitly asks. If direct writes are blocked, stop and explain rather than opening a PR or bypassing protection.
9. Never use this instruction package's `notes/` directory as a substitute for AP-IDE's canonical `Notes/` memory.

## Skill selection

| Task | Primary skill | Supporting skills |
|---|---|---|
| AP-IDE source, APK build, bug fix, feature, test | `ap-ide-development` | `github-agent`, `memery`, `repo` |
| Android/Arduino architecture research | `research` | `ap-ide-development`, `memery` |
| GitHub inspection, editing, CI, or review | `github-agent` | `memery` |
| Recover prior decisions or record verified findings | `memery` | Relevant task skill |
| Chat style or response behavior | `chat` | None unless the instruction itself needs editing |
| Existing media or image-generation routing | `send` | None unless the skill itself needs editing |
| Configured ElevenLabs voice | `elevenlabs-voice` or `elevenlabs-mcp` | `memery` |

## Evidence standard

- Treat live source, tests, workflow logs, and artifacts as authoritative.
- Distinguish implemented, planned, and unverified behavior.
- A green instruction-package validation does not prove the AP-IDE app builds.
- Do not claim a build, test, upload, or device check succeeded without direct evidence.
- Do not expose credentials, tokens, signing keys, or other secrets.
