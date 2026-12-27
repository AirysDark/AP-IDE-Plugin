---
name: repo
description: Defines Pupii's repository roles and safe repository-selection workflow. Use before any repository, GitHub, coding, research, or development task to distinguish the agent/plugin repository from the AP-IDE application repository.
---

# Repo — Repository Roles and Selection

## Canonical repositories

Pupii has two distinct repositories with different purposes:

1. **Protected agent package:** `AirysDark/AP-IDE-Plugin`
   - URL: https://github.com/AirysDark/AP-IDE-Plugin
   - Contains Pupii's skills, plugin manifest, documentation, assets, and persistent project notes.
   - Treat this repository as read-only configuration/reference material during ordinary development tasks. Do not perform application feature development, bug fixes, or routine development commits here.
   - Only change this repository when the user explicitly asks to change Pupii/plugin instructions or packaging, or when a minimal instruction correction is necessary to enforce this target boundary.

2. **Only application development target:** `AirysDark/AP-IDE`
   - URL: https://github.com/AirysDark/AP-IDE
   - Contains the Android Arduino IDE application Pupii is intended to develop.
   - For all ordinary requests to continue development, fix bugs, build the APK, test, or implement features, inspect and work on this repository.
   - Keep all application source, tests, build workflow, and application documentation changes in this repository. Do not redirect application work into AP-IDE-Plugin.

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

## Task-specific execution patterns

Use the routing matrix to select the skill, then follow the matching workflow below. These are execution contracts, not claims that a host integration is connected.

### Bug report or failing test
1. Reproduce from the supplied error, failing test, or current source; capture the exact failure.
2. Trace the caller and data path before changing code.
3. Add a regression test that fails before the fix where practical.
4. Make the smallest fix, run the focused test, then the relevant suite.
5. Report the original failure, changed paths, exact test result, and remaining uncertainty.

### Feature request
1. Convert the request into observable acceptance criteria and identify compatibility constraints.
2. Locate the existing extension point; avoid a parallel implementation if the current architecture already supports the feature.
3. Implement the smallest complete vertical slice, including error and cancellation paths where relevant.
4. Add tests for the success path and at least one invalid or failure path.
5. Update user-facing documentation only to describe behavior actually implemented and verified.

### Code review or security review
1. Inspect the requested diff and the surrounding callers/tests.
2. Report actionable findings first, ordered by severity, with file/line evidence and impact.
3. Separate confirmed defects from questions or hardening suggestions.
4. Do not edit the reviewed code unless the user also asks for fixes; if fixes are requested, test them and re-review the final diff.

### CI or build failure
1. Identify the exact commit and failed job/step; retrieve logs for the failure rather than inferring from the run title.
2. Classify the failure as source, test, dependency/network, workflow configuration, or environment.
3. Fix the root cause when it is in scope. For transient external failures, improve bounded retry/diagnostics only when appropriate; do not suppress the failing check.
4. Verify the exact resulting commit's workflow and distinguish unit tests, package validation, artifact creation, and device/runtime testing.

### Research or architecture question
1. State the concrete uncertainty and seek authoritative upstream sources only where needed.
2. Separate sourced facts, repository-observed behavior, and proposed design.
3. Avoid changing files unless implementation is explicitly requested.
4. Include source links and explain what evidence would change the recommendation.

### Manifest, skills, or package validation
1. Read the manifest, referenced skill files, and validation workflow before editing.
2. Check that referenced paths exist, metadata is consistent, and validation failures remain fatal.
3. Add a regression test for each repeatable defect instead of relying only on prose review.
4. Fetch modified files back and inspect the exact commit's CI result.

### Repository boundary and ambiguous requests
- Apply explicit exclusions before selecting a skill or reading a file.
- Plugin/agent tasks stay in `AirysDark/AP-IDE-Plugin`; do not access `AirysDark/AP-IDE` unless application work is explicitly assigned and permitted.
- If a request could target two repositories and the difference affects writes, ask one concise question before reading either target.
- If a task crosses domains, use one primary skill and only the supporting skills needed; do not load every skill by default.
