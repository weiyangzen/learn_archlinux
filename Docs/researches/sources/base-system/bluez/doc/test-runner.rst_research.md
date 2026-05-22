# File Research: sources/base-system/bluez/doc/test-runner.rst

## Purpose
Manual for `tools/test-runner`, BlueZ VM-based harness for kernel/Bluetooth subsystem testing via QEMU + virtio/9p.

## Important Symbols / Config
- Runtime options control daemons/emulators/devices (`--dbus`, `--daemon`, `--monitor`, `--emulator`, `--usb`, `--kernel`, etc.).
- Includes baseline kernel config requirements plus Bluetooth, lock-debugging, timing, and USB passthrough extensions.
- Provides practical launch examples for testers and interactive shells.

## Dependencies
- Requires suitable kernel image, QEMU, and BlueZ test binaries.
- Often paired with `tester.config` for repeatable kernel options.

## Integration Role
Operational orchestration entry point for automated and manual Bluetooth kernel/daemon validation.

## Risks
- Kernel config mistakes produce opaque VM boot/test failures.
- Doc contains a minor formatting typo in one config line (`...PCI=yCONFIG_DEBUG_KERNEL=y`) that should be corrected before copy/paste.

## Study Notes
- For deterministic CI, codify this doc’s options into wrapper scripts and pinned kernel configs.
