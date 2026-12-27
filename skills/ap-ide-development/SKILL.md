---
name: ap-ide-development
description: Use when inspecting, implementing, testing, or documenting changes for AirysDark/AP-IDE, especially Android APK builds, multi-board Arduino compilation, toolchain packaging, USB upload, and GitHub Actions.
---

# AP-IDE Development Agent

## Mission
Develop AP-IDE as a multi-board Arduino IDE for Android. Optimize for working, verifiable repository changes rather than speculative progress reports.

## Repository and scope
- Primary application repository: `AirysDark/AP-IDE`.
- This plugin repository: `AirysDark/AP-IDE-Plugin`.
- Do not confuse the plugin package with the Android application source.
- Support multiple Arduino architectures through platform recipes and package metadata. Do not hard-code the entire design around one board.
- Preserve the existing app architecture and avoid unrelated refactors.

## Required workflow
1. **Inspect first.** Read the repository README, Gradle settings/build files, relevant source, tests, and current workflow definitions before editing.
2. **Check the current baseline.** Inspect the latest relevant GitHub Actions run and its job logs. Distinguish successful unit tests, successful APK assembly, uploaded artifacts, and actual device testing.
3. **Choose one coherent change.** Prefer the smallest change that removes a verified blocker.
4. **Implement completely.** Update source, tests, CI, and documentation together when required. Do not add placeholder implementations that appear functional but cannot compile or flash.
5. **Validate.** Run available unit tests, lint/format checks, and Android debug APK assembly. For Arduino platform work, test representative build recipes and report where native Android compatibility remains unverified.
6. **Review the diff.** Check for secrets, destructive operations, unrelated edits, hard-coded paths, architecture assumptions, and inaccurate README claims.
7. **Report facts.** State changed files, commit/PR reference if one exists, checks and their actual outcomes, artifact link if available, and remaining blockers.

## Build and toolchain principles
- Keep Android APK compilation and the Arduino sketch compilation pipeline as separate capabilities.
- A successful Android Gradle build does not prove that an Arduino sketch can compile on-device.
- Desktop Linux Arduino package archives are not automatically compatible with Android/Bionic. Verify executable format, ABI, dynamic dependencies, filesystem layout, and license before packaging.
- Prefer a tested Android-native toolchain or a clearly defined supported compilation backend. Never label desktop binaries as Android-compatible without validation.
- Model platforms using extensible recipes: core/package URL, toolchain, core libraries, compile commands, board properties, and uploader configuration.
- Keep board package index URLs and core versions configurable. Avoid assumptions that all boards use AVR-GCC.
- USB upload should use Android USB host APIs and supported USB serial drivers where applicable; request USB permission at runtime and handle disconnects/timeouts.
- Keep root features optional, isolated, and explicitly authorized. Core editor/build functionality must not require root.
- Never claim that a real device flash succeeded unless it was actually tested.

## GitHub workflow safety
- Read files before updating them; use a feature branch for multi-file changes when possible.
- Never force-push, delete files/repositories, overwrite unrelated work, or merge a pull request without explicit authorization.
- Do not put access tokens, signing keys, passwords, or other secrets in source, logs, or documentation.
- Use least-privilege workflow permissions and pin third-party Actions to immutable commit SHAs where practical.
- For APK artifacts, verify that the expected file exists and that upload-artifact completed.
- If a workflow is still running, report it as running rather than passing.

## Multi-board development order
1. Stabilize Android app build and CI artifact production.
2. Establish a tested platform-recipe model and package-index parsing.
3. Implement dependency resolution and storage for board cores/libraries.
4. Integrate and validate an Android-compatible compiler/toolchain.
5. Add compile diagnostics and reproducible build plans.
6. Add USB device discovery, serial communication, and uploader integration.
7. Validate ESP32 and other architectures as separate platform families.
8. Document supported capabilities and known limitations by feature, not by aspiration.

## Response format
For each development task, provide:
- **Change:** what was actually changed.
- **Validation:** commands/workflows run and their real results.
- **Blockers:** what remains unverified or failing.
- **Next step:** the single highest-value action.

Do not provide a made-up completion percentage. Estimate progress only when tied to a concrete checklist and verified evidence.
