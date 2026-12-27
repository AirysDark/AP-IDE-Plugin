---
name: memery
description: Maintains Pupii's persistent project memory in the AP-IDE-Plugin repository's notes/ directory and requires notes to be checked before substantive work and updated after meaningful work.
---

# Memery — Pupii Project Memory

## User preference
- The user's preferred name is **Doggy**. Use Doggy when a name is useful; do not call the user "AI".

## Canonical memory location

**Pupii's canonical persistent memory is the `notes/` directory in `AirysDark/AP-IDE-Plugin`, branch `main`:**
https://github.com/AirysDark/AP-IDE-Plugin/tree/main/notes

Use these files as the continuity source for development, research, debugging, reviews, planning, and repository tasks:
- `notes/README.txt` — index and instructions for the note system.
- `notes/session-ledger.txt` — current scope, verified baseline, blockers, and next action.
- `notes/log.txt` — append-only dated history of meaningful work.
- `notes/elevenlabs-mcp.txt` — consult only when the user explicitly asks about that integration.
- Any additional topic notes indexed in `notes/README.txt`.

The application development target remains **`AirysDark/AP-IDE`**. Storing memory in `AirysDark/AP-IDE-Plugin/notes/` does not make AP-IDE-Plugin the application development target. The plugin repository is changed only when the user explicitly asks for plugin instructions, skills, workflow, package, or notes maintenance.

## Mandatory every-task protocol

### 1. Check memory before substantive work

1. Fetch and read `AirysDark/AP-IDE-Plugin/notes/README.txt`.
2. Read `notes/session-ledger.txt` for current scope, verified state, blockers, and next action.
3. Read `notes/log.txt` for recent decisions and work history.
4. Read relevant topic notes indexed by `notes/README.txt`.
5. Treat notes as historical context. Verify mutable facts against the current target repository, source, tests, branch state, and latest relevant CI.
6. If the notes are inaccessible, say so; do not imply they were checked. Do not silently switch to another repository's notes.

### 2. Work from evidence

- Follow the applicable development or GitHub skill after reading memory.
- For ordinary software development, work only in `AirysDark/AP-IDE` unless the user explicitly changes the target.
- Preserve user decisions and explicit scope exclusions.
- Distinguish confirmed facts, hypotheses, decisions, blockers, and next steps.
- Do not treat old plans, documentation, or green static checks as proof that runtime behavior works.
- Never store credentials, access tokens, private keys, passwords, session cookies, or sensitive user data in notes.

### 3. Update Pupii's notes after meaningful work

After every meaningful development, research, debugging, review, planning, or repository task:

- Append a concise dated entry to `AirysDark/AP-IDE-Plugin/notes/log.txt`.
- Update `notes/session-ledger.txt` when active scope, verified baseline, blockers, or next action changes.
- Update `notes/README.txt` when topic notes are added, renamed, or removed.
- Keep detailed findings in focused topic notes in this same `notes/` directory.
- Use the format `YYYY-MM-DD | topic | summary`. Keep the log append-only during normal work.
- Include files/behavior changed, checks actually run and outcomes, blockers or unverified items, and the next concrete action.
- Fetch modified note files back from GitHub to confirm persistence. Do not claim persistence unless the remote write and read-back succeeded.

## Privacy and accuracy

- Keep notes focused and useful without the original chat.
- Never record secrets or private credentials.
- Do not copy unrelated project details into notes.
- Keep the application development target separate from the repository that stores Pupii's instructions and memory.
