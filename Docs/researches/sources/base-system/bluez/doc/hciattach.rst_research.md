# Research: sources/base-system/bluez/doc/hciattach.rst

## Purpose
Manual for attaching UART-based Bluetooth controllers to the kernel HCI stack.

## Important symbols/config
- Invocation pattern: `hciattach [opts] <tty> <type|id> [speed] [flow] [sleep] [bdaddr]`.
- Operational flags: send break (`-i`), non-detach (`-n`), raw mode (`-r`), init timeout (`-t`), initial speed (`-s`), list configs (`-l`).
- Vendor/type support list includes CSR/BCSP/Intel/Atheros/etc.
- Optional address upload path for devices lacking programmed BD_ADDR.

## Dependencies
- Serial TTY device access and line settings.
- Vendor-specific init scripts/firmware behavior for high baud rates.
- Kernel HCI UART drivers.

## Integration role
Bridge utility for bringing non-USB Bluetooth silicon online, especially embedded/legacy hardware.

## Risks
- Incorrect type/speed/flow parameters can prevent controller bring-up.
- Raw mode can isolate device from kernel/daemon management unexpectedly.
- Documentation age (2002) suggests potential drift from modern UART controller behavior.

## Study notes
- Clear distinction between flow control defaults and forced overrides.
- `sleep|nosleep` is hardware-dependent and not universally meaningful.
