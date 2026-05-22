# Research: sources/base-system/bluez/tools/3dsp.c

## Purpose
`3dsp` is a BlueZ profile test tool for Bluetooth 3D Synchronization Profile roles: `display` and `glasses`. It drives controller behavior directly through HCI commands/events.

## Important Symbols and Config
- Role switches: `-D/--display`, `-G/--glasses`, optional raw mode `-r`.
- Key constants: `LT_ADDR`, `PKT_TYPE`, `SERVICE_DATA`.
- Core flows: `start_display()`, `start_glasses()`, `start_inquiry()`, `start_sync_train()`.
- Shutdown model: `shutdown_device()` with optional reset timeout path.

## Dependencies
- BlueZ shared layers: `src/shared/hci.h`, `mainloop.h`, `timeout.h`, `util.h`.
- HCI event/command definitions from `monitor/bt.h`.

## Integration Role
- Test-only userspace controller exerciser for 3DSP procedures (inquiry, truncated page, sync train, peripheral broadcast transmit/receive).
- Useful for vendor interoperability checks (special Broadcom sync-train parsing path).

## Risks
- Heavy reliance on exact event ordering; failures can loop inquiries continuously.
- Uses hardcoded timing/interval values and packet type; portability across controllers is limited.
- Optional user-channel mode changes controller reset behavior and can affect host stack state.

## Study Notes
- Event registration is role-specific and done before command launch.
- Display mode configures class/inquiry response and broadcast payload from local clock.
- Glasses mode scans for specific CoD and then binds to broadcast receiver parameters.
