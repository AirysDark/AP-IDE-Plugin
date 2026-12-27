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
