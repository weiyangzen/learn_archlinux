# Research: sources/base-system/bluez/src/shared/log.c

## Purpose
Sends structured log messages over Bluetooth HCI logging channel (`HCI_CHANNEL_LOGGING`) for btmon/diagnostic consumers.

## Important symbols/config
- Packet headers: `struct log_hdr`, `struct log_l2cap_hdr`.
- Singleton fd: `static int log_fd` with lazy open.
- Core API: `bt_log_sendmsg`, `bt_log_vprintf`, `bt_log_printf`, `bt_log_open`, `bt_log_close`.
- Uses `opcode=0x0000`, includes label string and optional payload iovecs.

## Dependencies
- Bluetooth sockets (`PF_BLUETOOTH`, `BTPROTO_HCI`, `sockaddr_hci`).
- Internal endian helpers from `util.h`.

## Integration role
Shared logging sink for BlueZ modules wanting low-level HCI-side tracing.

## Risks
- Global fd with cached error path (`static int err`) can suppress future retries after initial failures.
- No locking around `log_fd`; thread safety is not guaranteed.

## Study notes
- Trims trailing newline from formatted strings because btmon adds its own newline.
