PUPII PACKAGE-MAINTENANCE NOTES
================================

Purpose
-------
These files record maintenance and validation history for the instruction
package in AirysDark/AP-IDE-Plugin. They are NOT Pupii's AP-IDE development
memory and must not be consulted as a substitute for the canonical notes.

Canonical AP-IDE project memory
-------------------------------
Use AirysDark/AP-IDE, branch main, directory Notes/:
https://github.com/AirysDark/AP-IDE/tree/main/Notes

Before substantive AP-IDE work, read Notes/README.txt, Notes/session-ledger.txt,
the old-agent handover when relevant, and task-specific notes from that repo.
After meaningful AP-IDE work, append to AP-IDE's Notes/log.txt and update its
session ledger as needed. Verify all remote writes by reading the files back.

Package-maintenance rules
-------------------------
- Keep these local package records focused on package validation/maintenance.
- Never store credentials, tokens, passwords, private keys, cookies, or secrets.
- Do not copy AP-IDE project decisions or session state here.
- Update this index when package-maintenance note files are added, renamed, or
  removed.

Package note index
------------------
- log.txt — Dated instruction-package maintenance and validation entries.
- session-ledger.txt — Historical package-maintenance state only; not the
  AP-IDE development handover.
- elevenlabs-mcp.txt — Package-side integration maintenance reference only;
  consult only when the user explicitly asks about that integration.
