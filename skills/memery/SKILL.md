---
name: memery
description: Maintains persistent AP-IDE development memory in AirysDark/AP-IDE/Notes and requires notes to be checked before substantive work and updated after meaningful work.
---

# Memery — AP-IDE Project Memory

## Canonical memory location

**The only canonical persistent memory for AP-IDE development is the `Notes/` directory in `AirysDark/AP-IDE`, branch `main`:**
https://github.com/AirysDark/AP-IDE/tree/main/Notes

The `notes/` directory in this instruction-package repository is not AP-IDE project memory. Do not use it for application decisions, handover context, development logs, or session state. The instruction package's own notes, if retained, are only for package-maintenance/validation history.

## Mandatory every-task protocol

### 1. Check memory before substantive work

1. Fetch and read `AirysDark/AP-IDE/Notes/README.txt`.
2. Read `AirysDark/AP-IDE/Notes/session-ledger.txt` for the verified snapshot, blockers, and next action.
3. Read `AirysDark/AP-IDE/Notes/old-agent-notes.txt` when beginning a new session or when dependency resolution, compiler/toolchain, USB, custom drivers, Keyestudio MAX, or continuity constraints are relevant.
4. Read topic notes in that same AP-IDE `Notes/` directory that are relevant to the task.
5. Treat notes as historical context. Verify mutable facts against current AP-IDE source, tests, branch state, and the latest relevant CI.
6. If AP-IDE notes are inaccessible, say so; do not imply they were checked. Do not silently fall back to the instruction-package repository's `notes/` directory.

### 2. Work from evidence

- Follow the applicable development or GitHub skill after reading memory.
- Preserve user decisions and explicit scope exclusions.
- Distinguish confirmed facts, hypotheses, decisions, blockers, and next steps.
- Do not treat old plans, documentation, or green static checks as proof that a runtime feature works.
- Never store credentials, access tokens, private keys, passwords, session cookies, or sensitive user data in notes.

### 3. Update AP-IDE memory after meaningful work

After every meaningful AP-IDE development task or work session:

- Append a concise dated entry to `AirysDark/AP-IDE/Notes/log.txt`.
- Update `AirysDark/AP-IDE/Notes/session-ledger.txt` when the active task, verified baseline, blockers, or next action changes.
- Update `AirysDark/AP-IDE/Notes/README.txt` when AP-IDE topic notes are added, renamed, or removed.
- Keep detailed findings in focused topic notes within AP-IDE's `Notes/` directory.
- Use the format `YYYY-MM-DD | topic | summary`. Keep the log append-only during normal work.
- Include files/behavior changed, checks actually run and their outcomes, blockers or unverified items, and the next concrete action.
- Fetch modified AP-IDE notes back from GitHub to confirm persistence. Do not claim persistence unless the remote write and read-back succeeded.

## Privacy and accuracy

- Keep notes focused and useful without the original chat.
- Never record secrets or private credentials.
- Do not copy unrelated project details into AP-IDE notes.
- Keep agent-package maintenance separate from AP-IDE application-development memory.
