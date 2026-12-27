# Pupii plugin release-readiness checklist

Use this checklist before calling a plugin snapshot release-ready. A green validation workflow is necessary, but it is not proof that a host has imported the plugin or that external integrations work.

## Package integrity

- [ ] `plugin.json` validates against the Agent Plugins 1.0 schema.
- [ ] The manifest version is intentionally chosen and updated for this release.
- [ ] The manifest logo exists inside the repository and is a normalized relative path.
- [ ] Every skill has valid YAML frontmatter, a matching directory/name, and a non-empty description.
- [ ] Every skill is listed in `README.md`; all local Markdown targets resolve.
- [ ] Required notes are present and the notes index includes each topic note.
- [ ] No credentials, API keys, bearer tokens, private keys, or real environment files are included.

## Automated validation

- [ ] Run the latest [Validate Pupii Plugin workflow](https://github.com/AirysDark/AP-IDE-Plugin/actions/workflows/validate-plugin.yml) on the exact commit intended for release.
- [ ] Confirm the run concludes `success`; inspect all job steps if it fails.
- [ ] Review the final diff and verify the repository, branch, commit, and changed-file list.
- [ ] Confirm all required files and assets are tracked in the repository.
- [ ] Confirm the task did not create or open a pull request unless the user explicitly requested one.
- [ ] Confirm `notes/log.txt` contains a concise dated entry for the meaningful work being released.

## Host and integration checks

- [ ] Import/load `plugin.json` using a host's documented, supported Agent Plugins 1.0 workflow, if available.
- [ ] If the host does not support that manifest, load the skills using its supported instruction mechanism instead.
- [ ] Verify GitHub authorization and repository access from the intended host; do not infer connection from repository presence.
- [ ] Test a small read-only task first and verify the agent reports its repository and evidence.
- [ ] Confirm the agent stays within the assigned repository and leaves excluded subsystems untouched.
- [ ] Test any configured external integration separately. A source file or successful package check does not prove deployment or host compatibility.
- [ ] Do not claim end-to-end AP-IDE development, APK generation, device installation, or USB upload unless each relevant result has been independently verified.

## Release record

Record the release tag/version, exact commit SHA, validation run URL, host/import method tested, integration checks performed, known limitations, and date. If host import or integration testing was not possible, mark it **not verified** rather than implying success.

Use this copyable record for each release candidate:

```text
Release tag/version:
Repository: AirysDark/AP-IDE-Plugin
Branch:
Exact commit SHA:
Validation workflow run URL:
Workflow conclusion:
Host and import method:
GitHub authorization/read-only task result:
Pull request created? (must be no unless explicitly requested):
Persistent log entry verified:
External integrations tested and results:
Known limitations / items not verified:
Release date (UTC):
Reviewer:
```
