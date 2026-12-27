---
name: memery
description: Maintains concise persistent notes for AP-IDE development and requires notes to be checked before substantive work and updated after meaningful work.
---

# Memery — Persistent Project Notes

## Purpose

Use the current instruction package's `notes/` directory as durable agent
memory. The notes support continuity; they do not replace checking live
application source, tests, branch state, and CI. This skill's spelling matches
its registered name. Notes are UTF-8 text files.

## Mandatory every-task protocol

### 1. Check memory before substantive work

1. Read `notes/README.txt` to understand the index and rules.
2. Read `notes/session-ledger.txt` for the current snapshot and next action.
3. Read `notes/old-agent-notes.txt` when beginning a new session or when
   dependency resolution, compiler/toolchain, USB, custom drivers, Keyestudio
   MAX, or continuity constraints are relevant.
4. Read topic notes relevant to the requested task. Search exact error text,
   filenames, feature names, and prior decisions when useful.
5. Treat notes as historical context. Verify mutable facts against current
   AP-IDE source, tests, and the latest relevant CI.
6. If notes are inaccessible, say so; do not imply they were checked.

### 2. Work from evidence

- Follow the applicable development or GitHub skill after reading memory.
- Preserve user decisions and explicit scope exclusions.
- Distinguish confirmed facts, hypotheses, decisions, blockers, and next steps.
- Do not treat old plans, documentation, or green static checks as proof that a
  runtime feature works.
- Never store credentials, access tokens, private keys, passwords, session
  cookies, private secrets, or sensitive user data in notes.

### 3. Update memory after meaningful work

After every meaningful task or work session, append a concise dated entry to
`notes/log.txt`. Include:
- Date and a short topic.
- Files or behavior changed.
- Tests or evidence actually checked and their outcome.
- Blockers or unverified items.
- The next concrete action.

Use the format `YYYY-MM-DD | topic | summary`. Keep the log append-only during
normal work. Update `notes/session-ledger.txt` when the active task, verified
baseline, blockers, or next action changes. Update `notes/README.txt` when
topic notes are added, renamed, or removed. Fetch modified notes back from the
remote repository to confirm persistence.

## Privacy and accuracy

- Keep notes focused and useful without the original chat.
- Never record secrets or private credentials.
- Do not copy unrelated project details into AP-IDE notes.
- Do not claim remote persistence unless the write and read-back succeeded.
