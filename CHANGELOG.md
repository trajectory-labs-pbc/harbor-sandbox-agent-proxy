# Changelog

## Unreleased

- Adds the relay setting `presented_models`: the name an installed agent is told in place of its own declared model. In its turn the agent may call that name alone, the relay sends the declared model upstream, and answers carry the shown name, and an error that is not about the request itself reaches the agent as its status and codes only. An agent without an entry is then refused at start. Records and the verifier's phase keep the declared names.
- Keeps one payload-free terminal receipt per phase when the recorded-byte cap refuses a call, including when payload recording is exhausted, and includes it in the JSON outcome.

## 0.1.2

- Records each installed agent caller key before setup and preserves it through relay shutdown so host redaction covers setup-only trials.

## 0.1.1

- The wheel ships a `py.typed` marker, so type checkers read the package's own annotations instead of reporting missing stubs.
- `uv.lock` records the package's own version.

## 0.1.0

- Adds a Harbor relay that keeps model API keys in the host process while an agent runs in a sandbox.
- Provides `RelayAgent` and `RelayEnvironment`, including host methods for routing calls, protecting values, opening an event sink, and selecting bridged MCP tool servers.
- Adds the in-sandbox model proxy, which suspends task tools after the agent turn and records relay activity.
- Adds the `sandbox-agent-proxy` Harbor observer plugin for redacted per-trial outcomes.
- Supports Harbor 0.23.0 through 0.24.x and Inspect AI 0.3.278 or later.
