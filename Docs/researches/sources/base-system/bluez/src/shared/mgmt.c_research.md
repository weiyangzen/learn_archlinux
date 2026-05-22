# Research: sources/base-system/bluez/src/shared/mgmt.c

## Purpose
BlueZ Management socket transaction engine: command send/reply queues, timeout handling, event dispatch, notifier registration, and TLV helpers.

## Important symbols/config
- `struct mgmt`: fd, io wrapper, request/reply/pending/notify queues, MTU, debug hooks.
- `struct mgmt_request` and `request_timeout` for async lifecycle.
- Writer scheduling: `wakeup_writer` + `can_write_data` prioritizes reply queue.
- Reader dispatch: `can_read_data` parses `MGMT_EV_CMD_COMPLETE`, `MGMT_EV_CMD_STATUS`, and other events.
- TLV API: `mgmt_tlv_list_*`, `mgmt_send_tlv`.

## Dependencies
- Bluetooth mgmt/hci protocol headers.
- Shared `io`, `queue`, `timeout`, `util` modules.

## Integration role
Core control-plane transport used by adapter/device management logic across BlueZ.

## Risks
- Read buffer fixed at 512 bytes while MTU can be raised (`mgmt_set_mtu`), creating potential truncation/partial-read behavior for larger events.
- `create_request` prints directly to stdout on MTU failure (`printf`), inconsistent with debug callback path.
- Complex notify cleanup semantics (`in_notify`, `need_notify_cleanup`) are easy to break during refactors.

## Study notes
- Uses weak `mgmt` pointer in requests intentionally so final `mgmt_unref` can cancel and destroy pending work.
- Supports immediate send (`mgmt_send_nowait`) and queued send with optional timeout.
