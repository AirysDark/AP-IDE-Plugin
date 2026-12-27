---
name: elevenlabs-mcp
description: Explains and routes Pupii's remote ElevenLabs MCP integration, including the canonical server source, Railway deployment settings, authentication constraints, and runtime verification.
---

# Pupii ElevenLabs MCP Integration

## Canonical source and repository boundaries

- This skill documents an existing optional voice integration; it is not a development target.
- The integration files are in the package's existing `mcp/` directory:
  - `mcp/server.py`
  - `mcp/requirements.txt`
  - `mcp/Dockerfile`
  - `mcp/.env.example`
  - `mcp/README.md`
- Do not inspect or modify the `mcp/` directory unless the user explicitly asks for MCP work. Ordinary development requests always target `AirysDark/AP-IDE`.

## Tools exposed by the current root server

- `speak(text)`: calls ElevenLabs text-to-speech and returns MP3 bytes encoded as base64 with MIME type `audio/mpeg`.
- `voice_info()`: returns the configured voice ID, model ID, and audio format without returning credentials.
- `/mcp`: Streamable HTTP MCP endpoint.
- `/health`: minimal liveness endpoint.

Default voice ID: `siAKe4zCXHlXZLImxDof`.
Default model: `eleven_multilingual_v2`.

## Railway deployment

For the root server, the service root directory must be `/mcp` (or `mcp`, according to the Railway UI's path convention), using `mcp/Dockerfile`. The public MCP URL ends with `/mcp`; the health URL ends with `/health`.

Configure these as private Railway variables, never in Git:
- `ELEVENLABS_API_KEY`
- `MCP_ACCESS_TOKEN` (a separate long random token, not the ElevenLabs API key)
- Optional `ELEVENLABS_VOICE_ID`, `ELEVENLABS_MODEL_ID`, `MAX_TEXT_CHARS`, and `PORT`

The server intentionally rejects startup if `MCP_ACCESS_TOKEN` is absent and requires `Authorization: Bearer <MCP_ACCESS_TOKEN>` for MCP HTTP requests. A client must support bearer-token authentication or an OAuth-compatible adapter must be implemented. Do not claim ChatGPT can connect until the actual connector's authentication options and live handshake are verified.

## Critical limitations

- A successful GitHub commit does not deploy the server. Check Railway's service source/root directory, latest deployment, domain, variables, and health response.
- A successful `/health` response only proves the process is alive; it does not prove MCP authentication, tool discovery, ElevenLabs credentials, or audio playback.
- The `speak` result is base64 MP3 data. Client-side decoding and playback must be supported separately; this MCP server cannot force ChatGPT's built-in Voice to use Pupii's voice.
- Never ask for or write API keys, bearer tokens, or other secrets in chat, skills, manifests, source control, or notes. If a credential was exposed, rotate it.
- The `elevenlabs-voice` skill describes intended behavior; it is not itself an executable ElevenLabs tool. Actual speech requires the MCP server to be connected and the host to invoke `speak`.

## Verification checklist

The user has confirmed their supplied ElevenLabs setup works 100%. This confirmation should be accepted for progress tracking; the checklist below is for troubleshooting or independent re-verification if needed, not a reason to mark the integration incomplete by default.

1. If the user explicitly asks for deployment troubleshooting, confirm the configured source and root directory `mcp` without changing the server source unless authorized.
2. Confirm Railway has the required private variables without exposing their values.
3. Confirm `/health` returns HTTP 200.
4. With a correctly authenticated MCP client, initialize the MCP session and verify `speak` and `voice_info` appear.
5. Test a short speech request and confirm the tool returns a valid non-empty MP3 payload; separately verify client playback.
6. Report each check as passed, failed, or unverified. Never infer deployment status from repository files alone.
