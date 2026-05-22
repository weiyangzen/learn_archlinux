# Research: sources/base-system/bluez/src/shared/hci.c

## Purpose
Implements BlueZ shared HCI transport abstraction: command/data send queues, event dispatch, callback registration, request cancellation/flush, socket setup (user/raw channels), and raw-socket event BPF filtering.

## Important symbols/config
- Core object: `bt_hci` with queues `cmd_queue`, `rsp_queue`, `evt_list`, `subevt_list`, `data_queue`.
- Packet workers: `send_command`, `send_data`, `io_write_callback`, `io_read_callback`, `process_event`.
- Event response matching by opcode (`match_cmd_opcode`), command IDs (`match_cmd_id`), event IDs.
- Dynamic BPF filter builder in `update_evt_filter()` for raw sockets.

## Key behavior
- Maintains controller command-credit (`num_cmds`) from `CMD_COMPLETE`/`CMD_STATUS` events.
- Outgoing commands enter `rsp_queue` until matching response event arrives.
- Supports LE meta subevent callbacks (`bt_hci_register_subevent`).
- Can open user-channel or raw-device sockets with appropriate bind/filter setup.

## Dependencies
- Linux Bluetooth socket/ioctl APIs, BlueZ `io`, `mainloop`, `queue`, and monitor HCI structures.

## Integration role
Foundational asynchronous transport layer used by modules like `hci-crypto.c` and any component needing low-level HCI command/event access.

## Risks / edge cases
- Response matching uses opcode, so concurrent same-opcode commands can create ambiguity if controller ordering is unexpected.
- BPF filter generation complexity can drop events if indices/jumps regress.
- `bt_hci_get_conn_handle` uses fixed-size conn list buffer (10 entries), which may miss entries on busy adapters.

## Study notes
- Start with queue flow (`bt_hci_send` -> write callback -> response event -> callback).
- Inspect raw vs stream mode differences (`is_stream`) to understand when kernel-level filtering applies.
