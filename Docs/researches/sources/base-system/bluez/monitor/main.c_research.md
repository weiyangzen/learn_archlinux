# Research: `sources/base-system/bluez/monitor/main.c`

## Purpose
Program entrypoint for `btmon`; parses CLI options, sets monitor filters/modes, initializes subsystems, selects input/output channels, and runs the main loop.

## Important symbols/config
- CLI/usage:
  - `main_options[]` and `usage()`.
  - Supports trace read/write/analyze, server socket, tty, jlink/rtt, filter toggles, color/columns, and `--todo`.
- Runtime flow:
  - `mainloop_init()`, `mainloop_run_with_signal(...)`.
  - `keys_setup()` / `keys_cleanup()`.
  - filter bitmask based on `PACKET_FILTER_*` flags.
- Signal handling: `signal_callback` for `SIGINT`/`SIGTERM`.

## Dependencies
- Shared infra: `mainloop`, tty helpers, packet/control/display/analyze/ellisys modules.
- Optionally interacts with J-Link/RTT via control layer when `-J/-R` provided.

## Integration role
Coordinates all monitor subsystems and determines whether btmon is in offline analysis, offline display, live kernel tracing, TTY ingest, or RTT ingest mode.

## Risks
- Early returns in several paths can bypass `keys_cleanup()` (e.g., analyze/read modes); practical leak is process-lifetime-bound.
- Command combinations have selective validation (`read` + `analyze` blocked; others rely on downstream behavior).
- Uses mutable `optarg` pointers directly for jlink/rtt config; assumes downstream parsing writes safely.

## Study notes
- `--todo` invokes both `packet_todo()` and `lmp_todo()`, useful to inspect decode gaps.
- Default filter includes time offset unless overridden.

