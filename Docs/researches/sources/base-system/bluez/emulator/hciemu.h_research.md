# Research: sources/base-system/bluez/emulator/hciemu.h

## Purpose
External interface for constructing and controlling composite Bluetooth emulator instances.

## Important Symbols / Config
- Type selection enum: `HCIEMU_TYPE_*` includes legacy and 5.0/5.2/6.0-capable variants.
- Hook enum: `HCIEMU_HOOK_{PRE,POST}_{CMD,EVT}`.
- Constructors: `hciemu_new*`, `hciemu_new_num*`, debug variants.
- Accessors for clients, addresses, features, commands, scan settings.
- Hook registration APIs and post-command callback APIs.

## Dependencies
- Forward declarations for `struct vhci` and `struct bthost`; std bool/int types.

## Integration Role
API boundary used by tests and harness components to instantiate and instrument emulators.

## Risks
- Callers need to manage object lifetime (`ref`/`unref`) and hook cleanup explicitly.

## Study Notes
- Header cleanly separates central-controller hooks from client-host interactions.
