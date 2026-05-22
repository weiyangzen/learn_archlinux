# Research: sources/base-system/bluez/attrib/interactive.c

## Purpose
Implements `gatttool` interactive REPL mode with readline integration, command parsing/completion, connection lifecycle control, and async GATT operations.

## Important symbols/config
- Global session state: `iochannel`, `attrib`, `event_loop`, prompt buffer, destination/security/transport options.
- Connection state machine: `STATE_DISCONNECTED`, `STATE_CONNECTING`, `STATE_CONNECTED` with dynamic prompt rendering.
- Command handlers include:
  - connection/session: `connect`, `disconnect`, `sec-level`, `mtu`, `exit`
  - discovery: `primary`, `included`, `characteristics`, `char-desc`
  - value ops: `char-read-hnd`, `char-read-uuid`, `char-write-req`, `char-write-cmd`
- Async output callbacks format protocol results and errors via readline-safe printing.
- Infrastructure:
  - stdin watch + readline callback
  - command completion generator
  - `signalfd` handler for SIGINT/SIGTERM clean exit.

## Dependencies
- GLib main loop + IO watchers, GNU Readline/history, BTIO connection helper (`gatt_connect`), ATT/GATT helper APIs.

## Integration role
Provides human-driven debugging/exploration workflow over the same ATT/GATT backend as non-interactive mode, with richer session control.

## Risks
- Heavy global mutable state can complicate reentrancy/testing and error recovery.
- Uses variable-length stack arrays from packet length (`uint8_t value[plen]`), generally bounded by MTU but still stack-sensitive.
- Command input parsing assumes well-formed hex/value formats and reports errors but does not deeply sanitize beyond parsing helpers.

## Study notes
Best file to study for end-user command semantics and real-time interaction patterns over async GATT callbacks.
