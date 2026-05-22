# Research: `sources/base-system/bluez/src/main.c`

## Purpose
Entry point for `bluetoothd`: initializes defaults, parses CLI and `main.conf`, sets up D-Bus, adapters/devices/profiles/plugins, runs mainloop, and performs ordered shutdown.

## Important Symbols and Config Handling
- Global runtime options: `struct btd_opts btd_opts`.
- Config loading/validation:
  - `load_config()`, `check_config()`, group/key validators.
  - Parsers for General/BR/LE/GATT/CSIS/AVDTP/AVRCP/ChannelSounding/AdvMon.
- CLI options include debug/plugin inclusion/exclusion/config path/experimental/testing/kernel flags.
- Startup chain in `main()`:
  1. `init_defaults()`
  2. parse CLI
  3. `__btd_log_init`
  4. load+parse config
  5. `connect_dbus`
  6. `adapter_init`, `btd_device_init`, `btd_agent_init`, `btd_profile_init`
  7. SDP server + DID registration (non-LE mode)
  8. `plugin_init`, `rfkill_init`, `mainloop_run_with_signal`
- Signal behavior: `SIGINT`/`SIGTERM` triggers graceful shutdown window; `SIGUSR2` enables debug tracing.

## Dependencies
- GLib, D-Bus, BlueZ core modules (`adapter`, `device`, `profile`, `agent`, `plugin`, `sdpd`, `rfkill`, `mainloop`).
- Shared ATT constants and utility helpers.

## Integration Role
Top-level orchestrator for daemon policy and subsystem lifecycle; all other source files in this manifest ultimately depend on initialization choices made here.

## Risks and Edge Cases
- Configuration parsing is permissive for unknown values in some paths and strict in others; operator mistakes can silently fall back to defaults.
- Shutdown sequence relies on asynchronous teardown ordering (plugins/profiles/devices/adapters/dbus) and a grace timer.
- Kernel experimental UUID parsing can create subtle behavior differences depending on list semantics (`*`, `on/off`, invalid UUIDs).

## Study Notes
- Pair this with `main.conf` to understand intended defaults vs runtime fallback behavior.
- `btd_opts` fields are read widely (notably in GATT client/database modules).
