# Research: `sources/base-system/btrfs-progs/kernel-shared/disk-io.c`

## Purpose
Implements core Btrfs disk and metadata tree I/O in userspace tools: tree block verification/checksum, root loading, filesystem open/close orchestration, superblock read/write/backup handling, global root management, and tree creation/deletion helpers.

## Important symbols and flow
- Tree block validation path:
  - `check_tree_block()` validates bytenr, level, nritems, fsid/metadata_uuid matching.
  - `csum_tree_block*()` and `btrfs_csum_data()` provide checksum compute/verify.
  - `verify_parent_transid()` enforces generation linkage (optionally tolerant).
  - `btrfs_read_extent_buffer()` reads mirror copies, validates each, picks best/candidate mirror, and supports transid-mismatch fallback when allowed.
- Block access helpers:
  - `read_whole_eb()`, `read_tree_block()`, `write_tree_block()`, `readahead_tree_block()`.
- Root/object lifecycle:
  - `btrfs_setup_root()`, `read_root_node()`, `btrfs_find_and_setup_root()`.
  - root cache/trees for fs roots and global roots (`btrfs_global_root_insert`, comparators, lookup helpers).
- FS open/close orchestration:
  - `__open_ctree_fd()` handles flag translation, device scan/open, super read, feature checks, chunk/root setup, zoned initialization.
  - `open_ctree_fs_info()`, `open_ctree()`, `open_ctree_fd()` wrappers.
  - `close_ctree_fs_info()` handles commit/finalize/write-super and full cleanup.
- Superblock validation/write:
  - `btrfs_check_super()` performs structural and checksum checks.
  - `btrfs_read_dev_super()` selects one/newest mirror depending on flags.
  - `backup_super_roots()`, `write_dev_supers()`, `write_all_supers()`, `write_ctree_super()`.
- Tree mutators:
  - `btrfs_clear_tree()`, `btrfs_delete_and_free_root()`, `btrfs_create_tree()`.

## Dependencies
- Pulls in broad Btrfs internals: chunk/device mapping, transaction engine, tree checker, zoned mode, crypto hashes, extent buffer cache, device scan/utilities.
- Works tightly with structures from `ctree.h`, `accessors.h`, and extent I/O primitives.

## Integration role
- This is one of the highest-impact integration modules for btrfs-progs runtime behavior.
- Nearly all tool operations that open a filesystem image/device rely on these code paths and flags.
- Provides safety gates (checksums/tree checker/super checks) while also exposing recovery-oriented leniency options for repair/restore workflows.

## Risks and caveats
- Recovery flags (`IGNORE_*`, `PARTIAL`, `SKIP_*`) can trade correctness guarantees for accessibility; misuse can propagate corrupted state.
- Error paths are complex and multi-stage; cleanup order correctness is critical to avoid leaks/stale extent-buffer cache entries.
- Transid mismatch handling and mirror selection logic are subtle; incorrect assumptions can select stale-but-valid-looking blocks.
- Several paths still use hard assertions/BUG-style checks, suitable for tooling internals but brittle for adversarial images.

## Study notes
- Follow `__open_ctree_fd()` step-by-step; it is the control plane for most behavior toggles.
- Track how EXTENT_TREE_V2 changes global root indexing via `btrfs_global_root_id()`.
- Compare `btrfs_check_super()` constraints with mkfs guarantees to understand what corruption classes are detected early.
- Super write path includes flush semantics approximating kernel pre/post flush around primary mirror writes.
