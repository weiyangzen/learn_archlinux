# Research: sources/base-system/btrfs-progs/libbtrfs/send-stream.h

## Purpose
Public API header for parsing/processing Btrfs send streams via callback-driven operations.

## Important Symbols / Config
- `struct btrfs_send_ops`: callback vtable covering subvol/snapshot create, inode operations, writes/clones, xattrs, ownership/times, and extent updates.
- `btrfs_read_and_process_send_stream(...)`: entrypoint consuming stream fd with options:
- `honor_end_cmd`: whether `END` terminator is meaningful.
- `max_errors`: error budget before aborting.
- Public API note in header explicitly marks compatibility expectations.

## Dependencies
- `kerncompat.h` (types) and `<time.h>`.
- Protocol definitions consumed indirectly through implementation (`send.h`).

## Integration Role
Defines the stable extension point for external consumers to interpret a send stream without reimplementing protocol decoding.

## Risks
- API requires caller to provide coherent callback set; no compile-time enforcement of non-null callbacks.
- Any incompatible signature/behavior change requires library version update (as noted in header).

## Study Notes
- Pair this header with `send-stream.c` switch dispatch to see exact callback invocation order and argument extraction rules.
