# agent.c research

## Purpose
Implements an `org.bluez.Agent1` object for pairing/authorization workflows in bt-shell, including interactive and auto-approval modes.

## Important symbols and config
- Constants:
  - `AGENT_PATH` = `/org/bluez/agent`
  - `AGENT_INTERFACE` = `org.bluez.Agent1`
- Global state: `agent_registered`, `agent_capability`, `pending_message`.
- Method tables:
  - `agent_methods` (interactive confirmation/authorization)
  - `auto_methods` (auto-accept for testing)
- Key flows:
  - Prompt handlers: pincode/passkey/confirm.
  - `agent_register`, `agent_unregister`, `agent_default`.
  - `agent_completion` signals if an agent prompt is pending.

## Dependencies
- `src/shared/shell.h` prompt/print APIs.
- `gdbus/gdbus.h` interface registration and DBus replies.
- GLib utilities for formatted prompt strings.

## Integration role
Provides the shell’s pairing-agent endpoint and mediates BlueZ daemon requests to human input (or auto responses for automation).

## Risks and caveats
- Single global `pending_message` means concurrent agent requests are not handled independently.
- Auto mode is intentionally insecure; file warns it bypasses user approval.
- Prompt/reply lifecycle relies on correct cancellation and release paths to avoid stale pending state.

## Study notes
- Async DBus methods return `NULL` while waiting for prompt input, then send explicit reply/error later.
- Useful template for interactive DBus agent implementations.
