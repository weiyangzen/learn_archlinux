# Research: sources/base-system/btrfs-progs/common/send-stream.h

- Purpose: Defines callback interface (`struct btrfs_send_ops`) for all decoded send commands and exposes stream-processing entrypoint.
- Important symbols/config: callbacks for subvol/snapshot creation, inode ops, writes/clones/xattrs, encoded writes, fallocate/fileattr/verity, and final processor function.
- Dependencies: `kerncompat.h` types and external caller implementations for callbacks.
- Integration role: Adapter boundary between generic send-stream parser and command-specific execution logic.
- Risks: Incomplete callback initialization can cause null dereferences if parser receives unsupported command types.
- Study notes: API includes newer operations (encoded writes, fs-verity enablement) matching modern stream versions.
