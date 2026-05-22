# Research: sources/base-system/bluez/profiles/input/hog.c

## Purpose
BlueZ plugin entry for LE HID-over-GATT profile (`input-hog`). It binds `btd_profile` hooks to `bt_hog` library instances and applies policy/config.

## Important Symbols And Config
- `struct hog_device`: holds `btd_device` and attached `bt_hog` instance.
- Global policy flags:
  - `auto_sec` (from `input.conf: LEAutoSecurity`, default true).
  - `uhid_state_persist` (from `UserspaceHID=persist`).
  - `suspend_supported` controlled by `suspend_init`.
- Key lifecycle functions:
  - `hog_probe`/`hog_remove` allocate and free per-device state.
  - `hog_accept` enforces bonding/security upgrade then attaches `bt_hog`.
  - `hog_disconnect` detaches with force depending on persist mode.
- Suspend integration:
  - `suspend_callback`/`resume_callback` call `bt_hog_set_control_point` across tracked devices.

## Dependencies
- BlueZ profile/device/service APIs, shared UHID helpers, ATT/GATT client, queue util.
- `hog-lib.h` for protocol handling.
- `suspend.h` abstraction (real plugin or `suspend-none.c` fallback).

## Integration Role
Policy/control shim around `hog-lib.c`: security decisions, profile registration (`HOG_UUID`, LE bearer), and system suspend interaction.

## Risks
- If `LEAutoSecurity=false`, non-bonded devices may fail connect (expected but can look like regressions).
- Queue-based global `devices` list must remain consistent; cleanup bugs would impact suspend broadcast.
- Persist behavior can keep UHID nodes alive longer than expected by callers.

## Study Notes
- For connection failures, inspect `hog_accept` branch that upgrades ATT security and returns `-ECONNREFUSED`.
- Config parsing is tolerant (missing keys ignored), so defaults matter operationally.
