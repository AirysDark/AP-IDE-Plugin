---
name: elevenlabs-mcp
description: Explains and routes Pupii's remote ElevenLabs MCP integration, including the canonical server source, Railway deployment settings, authentication constraints, and runtime verification.
---

# Pupii ElevenLabs MCP Integration

## Canonical source and repository boundaries

- Pupii's agent/plugin repository is https://github.com/AirysDark/AP-IDE-Plugin.
- The Pupii Android app and its server/MCP source repository is https://github.com/AirysDark/Chatgptpluggin.
- The newer canonical MCP implementation is the root `mcp/` directory in Chatgptpluggin:
  - `mcp/server.py`
  - `mcp/requirements.txt`
  - `mcp/Dockerfile`
  - `mcp/.env.example`
  - `mcp/README.md`
- `integrations/elevenlabs-mcp/` is an older standalone implementation. Do not describe it as the preferred implementation unless deployment settings prove it is the active Railway service.
- AP-IDE-Plugin contains its own copy/scaffold and agent instructions. Keep documentation aligned with the Chatgptpluggin canonical source; do not assume the two repositories are automatically synchronized.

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

1. Confirm Railway is deploying `AirysDark/Chatgptpluggin` from the intended branch and root directory `mcp`.
2. Confirm Railway has the required private variables without exposing their values.
3. Confirm `/health` returns HTTP 200.
4. With a correctly authenticated MCP client, initialize the MCP session and verify `speak` and `voice_info` appear.
5. Test a short speech request and confirm the tool returns a valid non-empty MP3 payload; separately verify client playback.
6. Report each check as passed, failed, or unverified. Never infer deployment status from repository files alone.
