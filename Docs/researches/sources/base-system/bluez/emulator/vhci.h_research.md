# Research: sources/base-system/bluez/emulator/vhci.h

## Purpose
Public interface for VHCI-backed emulated controller object and optional kernel-debug controls.

## Important Symbols / Config
- Lifecycle: `vhci_open`, `vhci_close`.
- Debug callback API and `vhci_get_btdev` accessor.
- Control APIs for suspend/wakeup, MSFT opcode, AOSP capability, emu opcode, static address.
- Devcoredump APIs: `vhci_force_devcd`, `vhci_read_devcd`.
- Flow control helper: `vhci_pause_input`.

## Dependencies
- Requires `struct btdev` interoperability and std types.

## Integration Role
Boundary between emulator user-space components and kernel VHCI/debugfs functionality.

## Risks
- Callers may assume controls always exist; several helpers require mounted/debug-enabled kernel subsystems.

## Study Notes
- Pair with `vhci.c` to understand which APIs are pure userspace vs kernel-filesystem mediated.
