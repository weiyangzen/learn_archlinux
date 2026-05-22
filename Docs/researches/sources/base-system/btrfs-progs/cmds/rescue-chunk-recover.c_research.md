# rescue-chunk-recover.c Research

## Purpose
Implements low-level chunk-tree recovery (`btrfs rescue chunk-recover`) by scanning raw devices, rebuilding metadata records/chunk layout in memory, validating/reordering stripes, and writing rebuilt chunk/sys/block-group metadata back to disk.

## Important Symbols / Config
- Recovery state container: `struct recover_control` (fs geometry, caches, chunk lists, locking).
- Metadata record types/caches:
  - `extent_record`, block-group/chunk/device-extent trees (via shared cache utilities).
- Scan pipeline:
  - `scan_devices` spawns threads (`scan_one_device`) per device
  - collects valid tree blocks and extracts key metadata records.
- Chunk validation/reconstruction:
  - `check_chunks`, `btrfs_recover_chunks`, `validate_rebuild_chunks`
  - stripe reconstruction helpers for ordered/unordered and RAID cases.
- Rebuild/writeback path:
  - `open_ctree_with_broken_chunk`
  - transaction flow: `remove_chunk_extent_item`, `rebuild_chunk_tree`, `rebuild_sys_array`, `rebuild_block_group`.
- Main entry: `int btrfs_recover_chunk_tree(const char *path, int yes)`.

## Dependencies
- Extensive kernel-shared internals (`ctree`, `extent_io`, `volumes`, transactions, mapping trees).
- threading (`pthread`) and cache-tree helpers.
- check/common helpers for chunk graph consistency.

## Integration Role
- One of the most invasive rescue tools; intended for severely damaged metadata situations where normal mount/check workflows fail.
- Operates as specialized reconstruction engine rather than generic filesystem repair.

## Risks
- Extremely high risk: can overwrite crucial metadata and make state worse if assumptions are wrong.
- RAID stripe-order inference is complex and includes unsupported/error branches.
- Multiple `BUG_ON`/assert paths indicate fail-fast behavior under unexpected states.
- Some checksum helper paths are unfinished/asserting (`check_one_csum` has `UASSERT(0)`).

## Study Notes
- Read in phases: scan/extract -> chunk classification -> stripe recovery -> transaction rewrite.
- For practical debugging, instrument chunk list transitions (`good`, `bad`, `rebuild`, `unrepaired`).
- Treat as last-resort tooling and pair with offline image backups.
