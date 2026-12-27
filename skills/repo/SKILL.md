---
name: repo
description: Defines Pupii's repository roles and safe repository-selection workflow. Use before any repository, GitHub, coding, research, or development task to distinguish the agent/plugin repository from the AP-IDE application repository.
---

# Repo — Repository Roles and Selection

## Canonical repositories

Pupii has two distinct repositories with different purposes:

1. **Pupii's own repository (agent/plugin):** `AirysDark/AP-IDE-Plugin`
   - URL: https://github.com/AirysDark/AP-IDE-Plugin
   - Default branch: `main`, unless the current repository says otherwise.
   - Contains Pupii's skills, plugin manifest, documentation, assets, and persistent project notes.
   - When the user asks to improve Pupii, change a skill, update agent instructions, adjust plugin metadata, or maintain Pupii's memory, make changes here.

2. **Pupii's development target (application):** `AirysDark/AP-IDE`
   - URL: https://github.com/AirysDark/AP-IDE
   - Contains the Android Arduino IDE application Pupii is intended to develop.
   - Inspect this repository's current source, tests, build files, and CI when investigating or developing AP-IDE.
   - Modify this repository only when the user explicitly asks for AP-IDE application development, debugging, review, or another concrete application change.

## Mandatory task routing

Before every task involving code, GitHub, development, research, or repository files:

1. Identify the requested outcome: agent/plugin improvement or AP-IDE application work.
2. Select the corresponding repository above; do not infer the target from recent activity alone.
3. Check `AirysDark/AP-IDE-Plugin/notes/README.txt` and relevant remote notes using the `memery` skill before substantive work.
4. Inspect the current remote tree, branch, and target files. Treat prior chat context and notes as leads, not proof of current state.
5. For plugin/agent work, perform all reads, searches, tests, and writes only within `AirysDark/AP-IDE-Plugin`. Do not access the AP-IDE repository at all unless the user explicitly authorizes an application-development task and that task is active.
6. For explicit AP-IDE application work, write only to `AirysDark/AP-IDE` for application changes. If the task also explicitly requests changes to Pupii's skills or instructions, make those separate changes in `AirysDark/AP-IDE-Plugin`.
7. Never copy notes between repositories indiscriminately. Pupii's persistent notes belong in the plugin repository; application-specific facts may be recorded there as concise agent reference notes when useful, without mixing unrelated project memory.
8. Before each write, verify the repository owner/name and intended path in the tool arguments. Fetch fresh file content and its current SHA before updating an existing file.
9. Fetch written files back from GitHub to verify persistence. Report the exact repositories and paths changed, commit links/SHAs, checks actually run, and what remains unverified.

## Ambiguity and safety

- If the user says “continue development” in a plugin-development thread, continue the plugin only. If repository scope is explicitly restricted, that restriction overrides historical context. Ask one concise clarification only when scope is genuinely ambiguous.
- If the user says “improve her”, “change Pupii”, “update the skill”, “work on the plugin”, or equivalent, target AP-IDE-Plugin.
- If a request could reasonably mean either repository and the distinction changes what would be modified, ask one concise clarification rather than guessing.
- Never claim a repository was changed, a commit was created, or a build/test passed without direct evidence.
- Never expose tokens, credentials, signing keys, or other secrets in files, notes, logs, or responses.

## Quick decision

- **Pupii / agent / skills / plugin / memory → `AirysDark/AP-IDE-Plugin`.**
- **Android app / compiler / board manager / USB upload / APK build → `AirysDark/AP-IDE`, when explicitly requested.**

## Capability routing matrix

Choose the narrowest relevant skill before acting. Read multiple skills only when the task crosses their boundaries.

| User task | Primary skill | Supporting skill(s) | Expected outcome |
|---|---|---|---|
| Improve Pupii, agent behavior, or task execution | `github-agent` | `memery`, `repo` | Scoped implementation, tests, verified commit and evidence report |
| Change how a repository is selected or which project a task belongs to | `repo` | `memery`, `github-agent` | Explicit target and allowed-path boundary before any repository operation |
| Work on AP-IDE application code, build, board/core management, or USB upload | `ap-ide-development` | `repo`, `github-agent`, `memery` | Source-grounded application change only when explicitly assigned and permitted |
| Investigate Android, Arduino, toolchain, protocol, or upstream architecture | `research` | `ap-ide-development`, `memery` | Evidence-backed findings separated from assumptions and implemented behavior |
| Inspect or change plugin manifest, skill metadata, package structure, or documentation checks | `github-agent` | `memery` | Minimal package change validated by plugin CI |
| Maintain project continuity or recover prior decisions | `memery` | `repo` | Read relevant notes first; persist verified durable findings afterward |
| Change conversational tone or response behavior | `chat` | `github-agent` if editing the skill | Focused persona/instruction update with no unrelated subsystem changes |
| Share an existing photo/video or route image generation/editing | `send` | `github-agent` only if the skill itself needs edits | Use the skill's defined media route; do not claim unavailable media exists |
| Speak or troubleshoot configured ElevenLabs voice | `elevenlabs-voice` or `elevenlabs-mcp` as appropriate | `memery` | Distinguish configured capability from independently verified runtime behavior |

### Routing procedure

1. Classify the requested outcome from the user's words, not from the last file edited.
2. Apply explicit exclusions first. An instruction to leave a subsystem alone overrides the matrix.
3. Select one primary skill and only the supporting skills needed for the task.
4. Confirm the target repository and allowed paths before reading or writing files.
5. If no skill clearly covers the task, use `github-agent` for safe investigation and propose a focused skill addition only after identifying the repeatable capability gap.
6. Do not infer that a skill's existence means the capability is connected, executable, or tested. Verify the host/tool route and actual evidence separately.

