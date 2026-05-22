# Research: sources/base-system/bluez/tools/btattach.c

## Purpose
`btattach` attaches serial Bluetooth controllers (Primary/AMP) to kernel HCI UART line discipline with selectable protocol and baud rate.

## Important Symbols and Config
- Serial setup: `open_serial()` configures raw termios and `N_HCI` line discipline.
- Attach flow: `attach_proto()` sets `HCIUARTSETFLAGS`, `HCIUARTSETPROTO`, reads device index.
- Protocol table: `h4`, `3wire`, `intel`, `bcm`, `qca`, etc.
- Options: `-B`, `-A`, `-P`, `-S`, `-N`, `-R` (raw device flag).

## Dependencies
- Kernel HCI UART ioctls from `hciattach.h`.
- BlueZ shared mainloop/hci/tty helpers.

## Integration Role
- Bridge tool between UART transports and BlueZ HCI control plane in embedded/bring-up scenarios.

## Risks
- Incorrect protocol/baud/flow settings can wedge controller communication.
- Raw-device path relies on user channel open retries and may fail on timing.

## Study Notes
- Registers attached file descriptors in BlueZ mainloop but UART callback is placeholder.
- Supports simultaneous primary and AMP attach in one run.
