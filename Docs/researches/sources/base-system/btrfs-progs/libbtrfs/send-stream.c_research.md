# Research: sources/base-system/btrfs-progs/libbtrfs/send-stream.c

## Purpose
Implements send-stream reader/parser that consumes kernel `btrfs send` protocol records, validates framing/CRC/TLV attributes, and dispatches decoded operations to user-provided callbacks.

## Important Symbols / Config
- Context:
- `struct btrfs_send_stream` with read buffer, current command header, attribute index table, callback table and stream position.
- Read path:
- `read_buf(...)` guarantees full read or reports EOF/error with stream position tracking.
- Command decode:
- `read_cmd(...)` reads command header+payload, validates length and CRC32C, parses TLVs into `cmd_attrs[]`.
- TLV extraction helpers/macros:
- `tlv_get`, `TLV_GET_*`, `tlv_get_string`, `tlv_get_uuid`, `tlv_get_timespec`.
- Dispatch:
- `read_and_process_cmd(...)` maps `BTRFS_SEND_C_*` commands to `btrfs_send_ops` callbacks.
- Public API:
- `btrfs_read_and_process_send_stream(...)` validates stream header (`magic` + version) and loops with error budget control (`max_errors`).

## Dependencies
- `send.h` protocol structs/constants.
- `send-stream.h` callback interface.
- `ctree.h` for UUID/time constants and LE helpers.
- `crc32c.h` for command integrity verification.
- POSIX I/O (`read`, `errno`, `unistd`).

## Integration Role
Bridge between low-level serialized send stream and higher-level replay logic implemented by callback consumers.

## Risks
- Callback table is assumed fully populated; missing function pointers will crash on matching command.
- Duplicate TLV attributes overwrite previous pointers silently.
- Parser accepts commands based on `cmd` switch; unknown/unsupported command handling is limited.
- Error-handling semantics (`max_errors==0` means continue forever while recording last error) require caller awareness.

## Study Notes
- For protocol troubleshooting: inspect `read_cmd()` CRC/length checks first.
- For semantic replay issues: inspect per-command argument extraction in `read_and_process_cmd()`.
