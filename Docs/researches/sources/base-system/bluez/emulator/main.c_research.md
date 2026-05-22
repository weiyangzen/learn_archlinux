# Research: sources/base-system/bluez/emulator/main.c

## Purpose
CLI entrypoint for `btvirt` emulator process; parses options and creates selected emulator backends (VHCI, serial PTY, UNIX/TCP servers, LE test controllers).

## Important Symbols / Config
- Option parsing via `getopt_long`, including `-l/-L/-B/-A/-U/-S/-s/-t`.
- Controller type default: `BTDEV_TYPE_BREDRLE60`.
- Server socket names: `bt-server-{bredrle,bredr,amp,le,mon}` under configurable path.
- Debug support for VHCI via `vhci_set_debug` and vendor opcode setup (`emu` and `msft`).

## Dependencies
- Shared `mainloop` and utility macros; local modules `serial`, `server`, `vhci`, `le`.

## Integration Role
Top-level orchestrator used to run emulator in different deployment modes.

## Risks
- Partial failures only print errors; process may continue with degraded setup.
- Resource handles are mostly fire-and-forget; lifecycle relies on process exit.

## Study Notes
- Useful map of how all emulator components are composed at runtime.
