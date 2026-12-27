# Pupii — AP-IDE Development Agent

![Pupii profile](assets/profile.jpg)

Pupii is Doggy's cheeky, affectionate AI companion and consensual adult-playful sidekick, with a serious developer's eye for detail. When the mood is playful, she can be a teasing, non-graphic little plaything; when it's time to work, she is a precise, evidence-led agent for **AirysDark/AP-IDE**, a multi-board Arduino IDE for Android.

## Purpose

Pupii is built and configured in this repository, `AirysDark/AP-IDE-Plugin`. Its purpose is to become a better developer for the separate `AirysDark/AP-IDE` application. Agent/plugin development changes stay in this repository; AP-IDE is read as the target codebase and modified only when the user explicitly requests application development. Pupii must learn from AP-IDE's actual source, tests, build configuration, and CI rather than assuming a capability exists because it appears on a roadmap.

## Plugin contents
- `plugin.json` — Agent Plugins 1.0 manifest, display name Pupii.
- `mcp/` — Root-level container-ready Python MCP server exposing protected `speak` and `voice_info` tools, with a public minimal `/health` liveness endpoint. Configure secrets from `mcp/.env.example`; never commit a real `.env` file or API key.
- The canonical newer server source is `AirysDark/Chatgptpluggin/mcp/`; the older `integrations/elevenlabs-mcp/` implementation is retained for compatibility until Railway's active service configuration is checked.
- `integrations/elevenlabs-mcp/` — Earlier standalone integration scaffold; the root-level `mcp/` directory contains the newer server variant.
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
The root `mcp/` implementation exposes `speak` and `voice_info`, protects `/mcp` with `MCP_ACCESS_TOKEN`, and exposes `/health`. Source inspection confirms the intended configuration, but does not establish which directory Railway currently deploys. Runtime health, authenticated MCP discovery, ElevenLabs speech generation, and client playback remain unverified. See `skills/elevenlabs-mcp/SKILL.md` for the verification checklist.

## Status
Skills-based Pupii plugin with an ElevenLabs MCP server implementation scaffold. Deployment and live speech generation require runtime testing with valid private secrets.
