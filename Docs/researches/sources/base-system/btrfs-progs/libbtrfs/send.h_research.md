# Research: sources/base-system/btrfs-progs/libbtrfs/send.h

## Purpose
Defines Btrfs send-stream wire protocol primitives: stream header, command header, TLV header, command IDs, and attribute IDs.

## Important Symbols / Config
- Stream constants:
- `BTRFS_SEND_STREAM_MAGIC` (`"btrfs-stream"`), `BTRFS_SEND_STREAM_VERSION` (`1`).
- Buffering hints:
- `BTRFS_SEND_BUF_SIZE` and `BTRFS_SEND_READ_SIZE`.
- Wire structs (packed):
- `btrfs_stream_header`, `btrfs_cmd_header`, `btrfs_tlv_header`.
- Command enum:
- `BTRFS_SEND_C_*` including create/link/xattr/write/clone/chmod/chown/utimes/end/update_extent.
- Attribute enum:
- `BTRFS_SEND_A_*` including UUID/transid/path/data/xattr/clone/timestamps.

## Dependencies
- Pulls `ctree.h` for LE integer types and UUID size.

## Integration Role
Shared protocol contract between send-stream producer/consumer code; `send-stream.c` uses these constants for parsing and dispatch.

## Risks
- Packed wire layout and enum values are protocol ABI; changes are compatibility-sensitive.
- Fixed version constant can become stale versus newer protocol revisions if not updated in tandem with parser.

## Study Notes
- Command-to-attribute mapping is not encoded here; it is implemented in `send-stream.c` switch logic.
- This header is the quickest place to understand full stream vocabulary.
