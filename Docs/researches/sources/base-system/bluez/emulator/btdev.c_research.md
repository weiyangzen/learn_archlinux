# Research: sources/base-system/bluez/emulator/btdev.c

## Purpose
Core BlueZ emulator controller engine. Implements a virtual HCI controller with BR/EDR, LE, extended advertising, periodic advertising, ISO/CIS/BIS/BIG flows, and vendor opcodes. It parses incoming H4 packets, executes command handlers, synthesizes HCI events, and routes ACL/SCO/ISO data between linked virtual devices.

## Architecture and Key Components
- Global registry:
  - `btdev_list[MAX_BTDEV_ENTRIES]` stores active virtual controllers for discovery and inter-device linking.
- Main state object `struct btdev`:
  - identity/capabilities (`features`, `commands`, `le_features`, `version`, `manufacturer`)
  - dynamic link state (`conns`, `pending_conn`, advertising/sync structures)
  - reset-scoped state grouped under `reset_group`
  - handlers (`command_handler`, `send_handler`, debug, hooks)
- Command dispatch model:
  - command tables (`struct btdev_cmd`) grouped by feature/version (`CMD_COMMON_*`, `CMD_LE*`, `CMD_BREDR`, `CMD_MSFT`, `CMD_EMU`)
  - `process_cmd()` -> `default_cmd()`/vendor subdispatch -> `run_cmd()`
  - optional `complete` callbacks emit follow-up async events.
- Event/data output:
  - `send_event`, `le_meta_event`, `cmd_complete`, `cmd_status`, `send_packet`.

## Major Functional Areas
- BR/EDR classic flows: inquiry, connection request/accept/reject, auth/link-key/PIN/SSP, remote info reads, SCO/eSCO setup.
- LE legacy flows: advertising/scanning, connection create/update, encrypt/rand/LTK procedures, accept/resolving list management.
- LE 5.0+: extended advertising sets, periodic advertising enable/data/sync lifecycle, extended scanning and connection creation.
- LE 5.2+: PAST, CIG/CIS management, BIG create/sync/terminate, ISO path setup/removal, codec capability query stubs.
- LE 6.0 additions: all-local/all-remote feature page reads.
- Vendor support:
  - Microsoft monitor extensions via programmable vendor opcode.
  - Emulator vendor command for synthetic event injection.

## Dependencies
- BlueZ shared libs/utilities: `queue`, `timeout`, `util`, `crypto`, `ecc`.
- HCI data structures/constants from `bluetooth/hci.h` and monitor headers (`monitor/bt.h`, `monitor/msft.h`, `monitor/emulator.h`).
- Uses crypto helpers for LE primitives and RPA generation paths.

## Integration Role
- Central emulated-controller backend consumed by emulator frontends (`hciemu`, virtual transport tools).
- Provides both default-spec behavior and test-oriented override points (`btdev_set_command_handler`, hooks, vendor opcodes).
- Facilitates multi-device topology simulation by linking per-device connection objects and relaying data/events across peers.

## Risks and Notable Gaps
- Large surface area with many partially implemented commands (`-ENOTSUP`, TODOs), especially test/advanced ISO paths.
- Some command registrations look suspicious (e.g., duplicate/incorrect constant usage in passkey-related entries) and merit targeted validation.
- Mutable global registry (`btdev_list`) and many shared mutable states imply limited thread-safety assumptions.
- Error-to-status mapping in `run_cmd()` is generic; nuanced spec outcomes may be lost in edge cases.
- Complexity of connection/advertising/sync cleanup paths raises risk of lifetime bugs if extended further.

## Study Notes
- Type/version gates (`BTDEV_TYPE_*`) drive both supported command bitmaps and behavior paths; this is key for reproducing controller-version-specific interoperability issues.
- Hooks are powerful for instrumentation: pre/post command/event interception without modifying main logic.
- `btdev_receive_h4()` is the primary ingress and best starting point when tracing emulator behavior end-to-end.
