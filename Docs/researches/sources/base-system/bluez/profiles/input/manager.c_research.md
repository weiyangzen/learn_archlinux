# Research: sources/base-system/bluez/profiles/input/manager.c

## Purpose
Registers Classic HID profile plugin (`input-hid`) and loads `input.conf` settings into `device.c` runtime knobs.

## Important Symbols And Behavior
- `input_profile` (`struct btd_profile`):
  - BR/EDR bearer, UUID `HID_UUID`.
  - Hooks into `input_device_*` lifecycle and connect/disconnect handlers.
  - Adapter hooks start/stop HID server via `server_start/server_stop`.
- Config loader:
  - `load_config_file` and `input_init` parse `IdleTimeout`, `UserspaceHID`, `ClassicBondedOnly`.
  - Uses permissive parsing (missing keys are ignored with default behaviors).

## Dependencies
- BlueZ plugin/profile/adapter/service frameworks.
- Local modules: `device.h`, `server.h`.

## Integration Role
Entry point that ties together server listener and per-device runtime for Classic HID.

## Risks
- Silent fallback on config parse/key errors can hide misconfiguration.
- Plugin registration has no staged rollback if downstream module behavior changes unexpectedly.

## Study Notes
- Read alongside `device.c` and `server.c`; this file is coordination glue, not protocol logic.
