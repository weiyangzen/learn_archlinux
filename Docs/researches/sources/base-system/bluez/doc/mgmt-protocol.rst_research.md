# Research: sources/base-system/bluez/doc/mgmt-protocol.rst

## Purpose
Defines the Linux Bluetooth Management (`mgmt`) control-plane protocol used over HCI control sockets (`HCI_CHANNEL_CONTROL`) between user space and kernel.

## Important symbols/config
- Socket setup requires raw HCI socket bound to `HCI_DEV_NONE` + `HCI_CHANNEL_CONTROL`.
- Privilege requirement: `CAP_NET_ADMIN`.
- Packet headers:
  - Commands: `Command Code`, `Controller Index`, `Parameter Length`.
  - Events: `Event Code`, `Controller Index`, `Parameter Length`.
- Byte order: little-endian for all protocol fields.
- Special controller index: `0xFFFF` means non-controller scope.
- Error code map (success, invalid params, not powered, invalid index, permission denied, etc.) is normative for `Command Status`/`Command Complete`.
- API evolution table tracks mgmt protocol versions `1.1` through `1.21` and kernel introductions.
- Command surface is extensive (`0x0001`..`0x005B`), including controller settings, pairing/auth flows, key loading, advertising (legacy + extended), PHY, experimental features, default configs, monitor APIs, mesh TX/RX, and HCI passthrough-wait.
- Event surface includes base lifecycle and extended feature events (`0x0001`..`0x0032`).

## Dependencies and relations
- Depends on Linux kernel mgmt API implementation (kernel version-sensitive semantics).
- Underpins behavior surfaced later via `bluetoothd` and D-Bus APIs (Adapter, Device, LE advertising, monitor, mesh-related control).
- Closely tied to HCI controller capabilities and state machines (powered, discoverable, connectable, privacy, PHY support).

## Integration role
Canonical low-level contract for BlueZ host-stack orchestration. User-space daemons and advanced tools rely on this protocol for deterministic controller programming and asynchronous event handling.

## Risks and edge cases
- Version drift: commands/events appear conditionally by kernel+mgmt version.
- State-coupling: many commands require powered state; others persist across power cycles.
- Controller-index scoping mistakes (`controller` vs `non-controller`) trigger status failures.
- Address identity semantics (public/random/identity/resolvable random) are nuanced and easy to mishandle.
- Advertising instance precedence and legacy-vs-extended interactions can cause surprising runtime behavior.
- Event-driven races require robust correlation between command completion and later change events.

## Study notes
- Build a quick-reference matrix: command code -> required power state -> persistence behavior -> related events.
- Treat feature probing (`Read Management Supported Commands`, capability reads) as mandatory startup logic.
- For portability, branch by supported commands/events rather than kernel version string.
