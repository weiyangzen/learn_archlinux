# Research: sources/base-system/bluez/profiles/input/server.h

## Purpose
Declares adapter-scoped Classic HID server control API.

## Important Symbols
- `server_start(const bdaddr_t *src, bool device_cable_pairing)`
- `server_set_cable_pairing(const bdaddr_t *src, bool device_cable_pairing)`
- `server_stop(const bdaddr_t *src)`

## Dependencies
- Consumed by `manager.c`; implemented in `server.c`.

## Integration Role
Minimal control surface that lets profile manager start/stop listeners and adjust security posture based on cable-pairing state.

## Risks
- Return-value semantics are coarse (`-1` on many failures), so callers get limited diagnostics.

## Study Notes
- Behavior details (authorization, channel handling) are entirely in `server.c`.
