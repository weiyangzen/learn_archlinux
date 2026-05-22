# Research: sources/base-system/btrfs-progs/common/clear-cache.c

- Purpose: Implements free-space cache/tree validation, cleanup, repair helpers, and inode-cache cleanup for btrfs check/maintenance workflows.
- Important symbols/config: `btrfs_clear_v1_cache`, `do_clear_free_space_cache`, `validate_free_space_cache`, `truncate_free_ino_items`, `clear_ino_cache_items`; repair helpers like `remove_free_space_entries`; transaction batching via `NR_BLOCK_GROUP_CLUSTER`.
- Dependencies: Heavy integration with kernel-shared btrfs internals (`ctree`, `free-space-cache/tree`, `transaction`, `volumes`, `extent-io-tree`) plus `check/repair.h` and global `opt_check_repair` policy.
- Integration role: Bridges integrity checks and mutation paths: detects stale/orphan free-space metadata, optionally fixes it, and coordinates transaction-safe deletion/rebuild.
- Risks: Complex tree walking + transactional delete paths are corruption-sensitive; wrong key/range handling can cause metadata loss; repair behavior depends on runtime mode flags.
- Study notes: Key safety guards include replace/balance activity checks, explicit generation checks, and abort-on-error transaction paths.
