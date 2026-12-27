# AP-IDE Agent Plugin

A ChatGPT/Codex agent plugin focused on developing **AP-IDE**, a multi-board Arduino IDE for Android.

## Purpose
The plugin gives the agent a repeatable workflow for inspecting the repository, making small validated changes, improving Android APK builds, and advancing compiler/toolchain and USB upload support without assuming one specific Arduino board.

## Plugin contents
- `plugin.json` — Agent Plugins 1.0 manifest.
- `skills/ap-ide-development/SKILL.md` — AP-IDE-specific development workflow and constraints.

This first release is a **skills-based agent plugin**. It guides the agent but does not itself provide a new GitHub API connection or remote MCP server. Repository operations require an existing GitHub connector or local Git access.

## Development principles
- Support multiple Arduino architectures through platform recipes, not board-specific assumptions.
- Separate Android app packaging from Arduino compile/upload capability.
- Prefer reproducible CI and report actual run results; never claim an APK built unless the workflow confirms it.
- Keep native Android-compatible toolchain constraints explicit.
- Treat root mode as optional and permission-gated; normal IDE features must still work without root.
- Read files before editing and preserve unrelated changes.

## Status
Initial plugin skeleton. A hosted MCP server and direct GitHub tools can be added later if needed.
