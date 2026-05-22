# hci.c research

## Purpose
Implements `hci` submenu for low-level HCI channel operations: open/close channel, send commands/data, and register event callbacks.

## Important symbols and config
- Global state: `struct bt_hci *hci`, event registry queue `events`.
- Commands:
  - `open <index> <raw|user>`
  - `cmd <opcode> [params...]`
  - `send <acl|sco|iso> <handle> [data...]`
  - `register/unregister <event>`
  - `close`
- Data parser: `str2bytearray` converts whitespace-delimited bytes.
- Event tracking: `struct hci_event { event, id }` with queue lookup/remove.

## Dependencies
- Shared BlueZ helpers: `src/shared/hci.h`, `src/shared/queue.h`, `src/shared/util.h`, `src/shared/shell.h`.
- Packet type constants from `monitor/bt.h`.

## Integration role
Provides direct controller/debug interaction path in bt-shell independent of higher-level DBus profiles.

## Risks and caveats
- Command payload parser assumes decimal/hex tokens separated by spaces/tabs only.
- Event queue cleanup in `hci_remove_submenu` destroys queue entries but only if submenu teardown happens; manual close does not clear queue objects.
- Errors route through noninteractive quit semantics, which can terminate scripted flows quickly.

## Study notes
- Useful reference for `bt_hci_send`, `bt_hci_send_data`, and callback registration patterns.
- Supports both raw and user HCI channels.
