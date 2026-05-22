# Research: sources/base-system/btrfs-progs/kernel-shared/tree-mod-log.h

## Purpose
Provides tree modification log types/API stubs required by shared code, with userspace no-op implementations.

## Important Symbols / Config
- Sequence tracking type: `struct btrfs_seq_list`, `BTRFS_SEQ_LIST_INIT`, `BTRFS_SEQ_LAST`.
- Op enum: `enum btrfs_mod_log_op` (key add/remove/move/root replace variants).
- Stub APIs returning neutral values:
  - seq get/put, insert root/key, free eb, rewind, old root lookup, eb copy move-log hooks, lowest seq query.

## Dependencies
- `kerncompat.h`, `list.h`, `ctree.h`.

## Integration Role
Compatibility shim so callers compiled from kernel code can invoke tree-mod-log hooks without implementing full time-travel/tree rewind machinery in btrfs-progs.

## Risks
- Functional absence: callers expecting historical rewinds or sequence semantics receive no-op behavior.
- Can mask logical dependency on mod-log in paths ported from kernel unless explicitly audited.

## Study Notes
- `btrfs_old_root_level()` falls back to current root node level, reinforcing that historic snapshotting is not provided here.
