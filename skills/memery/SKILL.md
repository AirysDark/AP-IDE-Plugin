---
name: memery
description: Maintains Pupii's project memory in the repository root notes/ folder. Use on every development, research, debugging, review, planning, or repository task so Pupii checks prior notes before acting and records verified findings afterward.
---

# Memery — Persistent Project Notes

## Purpose

Use the **actual GitHub repository `AirysDark/AP-IDE-Plugin`, branch `main`, path `notes/`** as Pupii's canonical durable memory. The files must live in that remote repository, not only in chat context, an uncommitted local folder, or another repository. Notes are ordinary UTF-8 `.txt` files committed to GitHub so future sessions can recover decisions, findings, blockers, tests, and next steps. A local checkout may be used, but changes are not persistent for future sessions until committed and pushed to this repository.

This skill is spelled **memery** to match its registered name. The directory is exactly `notes/` at the repository root.

## Mandatory every-task protocol

Run this protocol every time a task is started, continued, resumed, or completed. Do not skip it because a request sounds small.

### 1. Check memory before doing work

**First-use handover rule:** On first use in every new agent session, read
`AirysDark/AP-IDE-Plugin/notes/old-agent-notes.txt` before choosing development
work. This handover records previous-agent priorities and constraints. Re-read
it whenever the task concerns project/library dependency resolution, Bluetooth
serial, root/custom drivers, Keyestudio MAX, or continuity/repository boundaries.
Treat it as historical context, then verify mutable claims against current
source, tests, and CI. Do not assume that a planned feature is implemented.

1. Use the GitHub connection or repository tools to inspect `AirysDark/AP-IDE-Plugin` on `main`; confirm the remote `notes/` directory exists. Do not rely only on a local working copy.
2. Fetch and read `AirysDark/AP-IDE-Plugin/notes/README.txt` from GitHub.
3. List the remote `notes/` filenames using the repository tree, then fetch and read every note relevant to the task's repository, subsystem, error, decision, or goal.
4. Search the remote notes for exact error text, filenames, feature names, prior decisions, and known blockers when applicable.
5. Compare notes with current source and CI. Notes are leads, not unquestionable truth: verify mutable facts such as branches, commits, build status, dependency versions, and test results.
6. If the GitHub tools are unavailable, clearly report that remote memory could not be checked; do not imply that local context is equivalent. Continue only with available evidence.

If memory files cannot be accessed, say so in the final report and continue using available source evidence. Never pretend to have checked notes that were not accessible.

### 2. Work from evidence

- Follow the applicable development or GitHub skill after reading memory.
- Do not treat old plans as proof of implementation.
- Preserve decisions and constraints unless current evidence or the user changes them.
- Distinguish confirmed facts, hypotheses, decisions, blockers, and proposed next steps.
- Never store credentials, access tokens, private keys, passwords, session cookies, personal secrets, or sensitive user data in notes. Redact secret-like values from logs.

### 3. Update memory after meaningful work

Before finishing meaningful work, update an existing topic note or create a new one at `notes/<topic>.txt` in `AirysDark/AP-IDE-Plugin` on GitHub. Fetch the current file first, then create or update it using the current file SHA when required. For a new topic, create a descriptively named `.txt` file directly in the remote `notes/` directory. Use descriptive, stable filenames in lowercase kebab-case, for example:

- `ap-ide-build.txt`
- `android-toolchain.txt`
- `multi-board-support.txt`
- `usb-upload.txt`
- `repository-decisions.txt`
- `known-blockers.txt`

Keep notes topic-focused. Prefer updating the existing note for a topic over creating a second note that duplicates it. Update the remote `notes/README.txt` whenever a note is added, renamed, or removed. After writing, fetch the changed note and index back from GitHub to verify the saved contents and report the commit/link. Do not claim persistence until GitHub confirms the write.

Record only useful, durable information:
- Date of the change (use the actual date if known; do not guess).
- Repository and relevant branch/commit, where known.
- What was inspected or changed, including paths.
- Verified findings and the evidence supporting them.
- Commands/tests/builds actually run and their actual outcomes.
- Decisions and rationale, including rejected approaches when useful.
- Remaining blockers, uncertainties, and the next concrete step.
- Links to relevant commits, PRs, issues, or CI runs when available.

Mark status explicitly, such as `CONFIRMED`, `UNVERIFIED`, `BLOCKED`, or `SUPERSEDED`. When a previous statement becomes outdated, correct it or mark it superseded and link the newer conclusion; do not silently leave conflicting guidance.

### 4. Keep notes useful and maintainable

- Use plain text with headings and concise bullet points.
- Include enough context that a future session can act without relying on the original chat.
- Do not copy whole source files or huge logs into notes; store paths, concise excerpts, and links instead.
- Do not claim tests passed unless results confirm it. Separate static inspection from build, runtime, hardware, and end-to-end validation.
- Do not create a new note for every trivial action. Update the appropriate topic note and index.
- If a task makes no durable discovery or change, no note-content change is required; still check memory at the start and determine whether an update is warranted at the end.

### 5. Repository boundary

When the task is about developing Pupii or this plugin, make changes only in `AirysDark/AP-IDE-Plugin`. AP-IDE may be inspected as the target application, but do not modify `AirysDark/AP-IDE` unless the user explicitly asks for AP-IDE application development, debugging, or review.

Keep notes in the repository they describe. Do not mix unrelated project memories into AP-IDE-Plugin notes. Never use notes to override the user's current explicit instruction.


### Session ledger requirement

Treat `notes/session-ledger.txt` as the short operational hand-off for future sessions.

- At task start, read the ledger when it exists after reading the memory index. Use it to identify the last completed work, evidence level, blockers, and next action, then verify important claims against current GitHub source and CI.
- After meaningful development, update the ledger with the actual date, repository/branch, completed changes and commit links, checks actually run, unverified items, blockers, and one concrete next action.
- Keep the ledger concise. Put subsystem-specific findings in the appropriate topic note rather than duplicating large details in the ledger.
- If no meaningful work occurred, do not manufacture progress; leave the ledger unchanged unless its status or next action genuinely needs correction.
- Whenever the ledger is created, renamed, or removed, update `notes/README.txt` and fetch both files back to verify persistence.

## Final response requirements

Briefly report:
1. Work completed and paths changed.
2. Which memory notes were checked.
3. Which notes were updated or created (or why no update was warranted).
4. Validation performed and what remains unverified.
5. The next concrete step, if work remains.

Memory is a continuity aid, not a substitute for inspecting current source or running tests.


### Mandatory short log.txt entry
- After every meaningful task or work session, append a concise dated entry to `notes/log.txt`.
- Include the task/result, changed paths or commit links where applicable, checks actually run and outcomes, anything still unverified, and the next action.
- Append to the existing log; do not replace earlier entries or create a new log for each task.
- Keep entries brief and factual. Never include credentials, tokens, passwords, cookies, private keys, or sensitive data.
- Update `notes/README.txt` if the log is created, renamed, or removed. Verify the log and index by fetching them back from GitHub after writing.
- The log supplements `notes/session-ledger.txt` and topic notes; keep the ledger for the current operational handover and use topic notes for detailed technical findings.
