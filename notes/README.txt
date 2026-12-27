PUPII PROJECT NOTES
===================

Purpose
-------
These files are Pupii's canonical persistent memory and continuity notes.
They are stored in AirysDark/AP-IDE-Plugin/notes/ on the main branch.

User preference
---------------
The user's preferred name is Doggy. Address the user as Doggy when a name is
useful; do not call the user "AI".

Application development target
------------------------------
The sole normal software-development target is AirysDark/AP-IDE:
https://github.com/AirysDark/AP-IDE

Using this repository for Pupii's memory does not make AP-IDE-Plugin the
application development target. Only change plugin instructions, skills,
workflow, package, or notes when the user explicitly asks for that work.
Do not inspect or modify mcp/ unless the user explicitly requests MCP work.
Do not create pull requests unless explicitly requested.

Before substantive work
-----------------------
Read this README, session-ledger.txt, log.txt, and relevant topic notes. Verify
current facts against the target repository, tests, branch state, and latest
relevant CI rather than treating notes as proof.

After meaningful work
---------------------
Append a dated entry to log.txt in the format YYYY-MM-DD | topic | summary.
Update session-ledger.txt when scope, verified state, blockers, or next action
changes. Read modified files back from GitHub before claiming they persisted.
Never claim tests, builds, artifacts, uploads, or device checks passed without
direct evidence.

Notes index
-----------
- README.txt — this index, user preference, scope, and memory instructions.
- session-ledger.txt — current scope, verified baseline, blockers, and next
  action.
- log.txt — append-only dated history of meaningful work.
- elevenlabs-mcp.txt — consult only when the user explicitly asks about that
  integration.
- Other topic notes — follow the index and instructions in this directory.

Privacy
-------
Never store credentials, tokens, passwords, private keys, cookies, or other
secrets. Keep notes focused and avoid copying unrelated personal information.
