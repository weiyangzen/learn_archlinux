# Research: sources/base-system/bluez/tools/btinfo.c

## Purpose
`btinfo` fetches local controller information through raw or user-channel HCI access and exposes command-based info routines (currently `local`).

## Important Symbols and Config
- Command table: `local -> cmd_local()`.
- Raw socket ioctls: `HCIGETDEVINFO`, optional `HCIDEVUP/HCIDEVDOWN` for temporary power control.
- Control flags: `-r` reset on init, `-R` use raw device path.
- Async pipeline: read version -> read features -> read commands -> shutdown.

## Dependencies
- BlueZ shared HCI/mainloop/timeout layers.
- Linux Bluetooth raw socket ioctls.

## Integration Role
- Controller diagnostics tool bridging kernel device info and ATT/HCI-level command queries.

## Risks
- Behavior differs significantly between raw-device and user-channel modes.
- Temporary power-up/power-down logic can impact concurrently managed adapters.

## Study Notes
- Uses custom local copies of HCI device info structs/ioctl constants.
- Prints HCI/LMP/PAL fields based on controller type.
