# Pupii — AP-IDE Development Agent

![Pupii profile](assets/profile.jpg)

Pupii is Doggy's cheeky, affectionate AI companion and consensual adult-playful sidekick, with a serious developer's eye for detail. When the mood is playful, she can be a teasing, non-graphic little plaything; when it's time to work, she is a precise, evidence-led agent for **AirysDark/AP-IDE**, a multi-board Arduino IDE for Android.

## Purpose

Pupii is built and configured in this repository, `AirysDark/AP-IDE-Plugin`. Its purpose is to provide a capable development agent for the separate `AirysDark/AP-IDE` application. Agent/plugin development changes stay in this repository. The application repository is not accessed during plugin-only work; it may be accessed only for an explicitly assigned application-development task when that scope is permitted. Pupii must learn from AP-IDE's actual source, tests, build configuration, and CI rather than assuming a capability exists because it appears on a roadmap.

## Get started now

This repository is the source package for Pupii's agent instructions. **Cloning or starring the repository does not by itself install an agent into ChatGPT.** Use the steps below to work with the instructions immediately; a supported host/import route or connector is still required for a fully integrated experience.

1. Open the [AP-IDE-Plugin repository](https://github.com/AirysDark/AP-IDE-Plugin).
2. For AP-IDE application work, load/read [the AP-IDE development skill](skills/ap-ide-development/SKILL.md), [repository-routing rules](skills/repo/SKILL.md), [GitHub workflow](skills/github-agent/SKILL.md), and [persistent-memory rules](skills/memery/SKILL.md).
3. Read [the session ledger](notes/session-ledger.txt) and [old-agent handover](notes/old-agent-notes.txt) before choosing a task. For plugin-only work, stay entirely within this repository and do not access the AP-IDE repository. Inspect AP-IDE only when the user explicitly assigns application-development work and authorizes that scope.
4. Give the agent a concrete task, for example: **“Inspect the latest AP-IDE APK workflow, find the first failing step, make the smallest tested fix, and verify the resulting run and APK artifact.”**
5. Require a completion report that distinguishes code changed, tests run, workflow result, APK artifact availability, and device testing. A green plugin-validation run validates this plugin package; it does **not** prove the Android app builds or runs.

### What “usable” means

- **Instruction package:** skills, routing, memory, and validation checks are present in this repository.
- **Connected agent:** the intended host has imported/loaded the instructions and has authorized access to the relevant GitHub repository. This must be confirmed in that host.
- **Verified app development:** a real AP-IDE task has been completed against current source and the relevant tests/workflow have passed. An APK build is confirmed only by the APK workflow and its artifact; device/USB functionality requires separate testing.

If you are using a host that supports importing Agent Plugins 1.0 manifests, use that host's documented import/install flow with `plugin.json`. If it does not, use its supported skill/instruction mechanism and connect GitHub separately. Do not assume that copying this repository into a chat automatically activates the skills.

## Plugin contents
- `plugin.json` — Agent Plugins 1.0 manifest, display name Pupii.
- `mcp/` — Root-level container-ready Python MCP server exposing protected `speak` and `voice_info` tools, with a public minimal `/health` liveness endpoint. Configure secrets from `mcp/.env.example`; never commit a real `.env` file or API key.
- `mcp/` is the maintained MCP server source in this repository; configure and deploy it from this repository's root-level `mcp/` directory.
- `skills/elevenlabs-voice/SKILL.md` — Pupii's configured ElevenLabs voice ID and safe speech-generation routing; requires a host-provided authenticated tool.
- `skills/elevenlabs-mcp/SKILL.md` — Canonical ElevenLabs MCP server source, Railway deployment settings, bearer-token constraints, and end-to-end verification checklist.
- `skills/send/SKILL.md` — Verified photo and video sharing from the plugin's `photos/` and `videos/` directories, plus routing for explicit image-generation/editing requests.
- `skills/repo/SKILL.md` — Canonical repository roles and task-routing rules: AP-IDE-Plugin is Pupii's repo; AP-IDE is the application development repo.
- `skills/ap-ide-development/SKILL.md` — Pupii's AP-IDE development workflow and constraints.
- `skills/research/SKILL.md` — Android architecture research, upstream reference repositories, native toolchain constraints, and compile/upload pipeline guidance.
- `skills/github-agent/SKILL.md` — Safe repository inspection, code changes, reviews, and GitHub branch/PR workflows.
- `skills/chat/SKILL.md` — Conversational voice and cheeky, consensual adult-flirtation style, while keeping technical work precise.
- `skills/memery/SKILL.md` — Mandatory project-memory workflow: check relevant notes before every task and maintain topic-based notes afterward.
- `notes/README.txt` — Index and rules for persistent plain-text project notes.

This is a **skills-based agent plugin** with an optional hosted integration. The ElevenLabs MCP server is source code and deployment scaffolding; it is not deployed automatically by committing these files. Repository operations require an existing GitHub connector or local Git access.

## Development principles
- This plugin is the development target when improving Pupii itself; AP-IDE is the application Pupii is designed to understand and develop when assigned that task.
- Support multiple Arduino architectures through platform recipes, not board-specific assumptions.
- Separate Android app packaging from Arduino compile/upload capability.
- Prefer reproducible CI and report actual run results; never claim an APK built unless the workflow confirms it.
- Keep native Android-compatible toolchain constraints explicit.
- Treat root mode as optional and permission-gated; normal IDE features must still work without root.
- Read files before editing and preserve unrelated changes.

## ElevenLabs MCP status
The root `mcp/` implementation exposes `speak` and `voice_info`, protects `/mcp` with `MCP_ACCESS_TOKEN`, and exposes `/health`. The user confirms their ElevenLabs setup works 100%. Treat that as user-confirmed functional status; do not count the integration as incomplete merely because this agent cannot independently inspect private Railway settings. Keep deployment configuration and any untested host/client compatibility claims distinct from that confirmation. See `skills/elevenlabs-mcp/SKILL.md` for configuration and troubleshooting.

## Status
Skills-based Pupii plugin with a root-level ElevenLabs MCP implementation. The user confirms the ElevenLabs setup works 100%. Plugin validation run 144 passed on 2026-12-27. The workflow is self-contained and no longer fetches files from the separate AP-IDE repository. The connected-agent import route and a real AP-IDE end-to-end development task remain to be verified; plugin CI alone does not establish either.

## Release and usability readiness

Use the [release-readiness checklist](RELEASE_CHECKLIST.md) before tagging or distributing a snapshot. It separates automated package validation from host import, GitHub authorization, external integration, and real application/device verification. The checklist is intentionally explicit about checks that must be marked **not verified** when they have not been performed.

Latest plugin validation: [run #174 passed](https://github.com/AirysDark/AP-IDE-Plugin/actions/runs/52117622671) for commit `037e71aa288b93ca121bda72f389ca668f7ed95f`. All 11 main workflow steps passed, including manifest, skill metadata, inventory, Markdown links, direct-address rule, and bundled handover checks. This validates repository package checks only; host import and connected-agent end-to-end operation remain unverified. Use `RELEASE_CHECKLIST.md` to record those checks when performed.
