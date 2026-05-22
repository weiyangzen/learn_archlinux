# Research: sources/base-system/bluez/tools/hciattach.h

## Purpose
Shared interface header for `hciattach` and vendor-specific companion modules.

## Important Symbols / Config
- Line discipline/protocol constants:
- `N_HCI`, `HCIUARTSETPROTO`, `HCIUARTSETFLAGS`, etc.
- UART protocol IDs (`HCI_UART_H4`, `HCI_UART_3WIRE`, `HCI_UART_INTEL`, `HCI_UART_BCM`, ...).
- Flag bit indexes (`HCI_UART_RAW_DEVICE`, `HCI_UART_EXT_CONFIG`, ...).
- `FIRMWARE_DIR` default (`/etc/firmware`) if not overridden at build time.
- Function prototypes for shared helpers and vendor init/post entry points.

## Dependencies
- `termios.h`, BlueZ types through transitive includes in implementation units.

## Integration Role
- Contract boundary between main `hciattach.c` and per-vendor implementation files.

## Risks
- Mismatch between declared vendor APIs and implementation signatures can break build/runtime glue.
- `FIRMWARE_DIR` default may differ from actual distro firmware locations (`/lib/firmware`).

## Study Notes
- Header intentionally keeps only protocol constants and thin function declarations.
