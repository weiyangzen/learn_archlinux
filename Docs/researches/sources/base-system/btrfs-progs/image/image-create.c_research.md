# Research: sources/base-system/btrfs-progs/image/image-create.c

## Purpose
Implements metadump creation: traverses filesystem metadata (and optional data extents), sanitizes sensitive leaf contents, optionally compresses items asynchronously, then writes clustered dump format.

## Important Symbols / Config
- Worker pipeline:
  - `dump_worker()`: compresses queued `async_work` buffers with zlib.
  - `metadump_init()/metadump_destroy()`: lifecycle and thread pool setup.
- Cluster assembly:
  - `meta_cluster_init()`, `write_buffers()`, `flush_pending()`.
  - Uses `IMAGE_BLOCK_SIZE` clusters and `ITEMS_PER_CLUSTER` index capacity.
- Extent collection:
  - `add_extent()`: coalesces adjacent ranges within `current_version->max_pending_size`.
  - `copy_from_extent_tree()` (default path), or `copy_tree_blocks()` with `-w`.
  - `copy_log_trees()` and `copy_space_cache()` include log/free-space related structures.
- Buffer transformation:
  - `copy_buffer()` zeros non-essential regions and recomputes csum.
  - `zero_items()` zeros csum items, inline extents, and optionally sanitizes names/xattrs.
- Entry point:
  - `create_metadump(...)` orchestrates open, scan mode, flush, teardown.

## Dependencies
- Btrfs tree/extent IO stack (`read_tree_block`, extent tree search, path walking).
- Compression via zlib (`compress2`, `compressBound`).
- Sanitization module (`sanitize_name`, `sanitize_mode`).
- Shared image/common helpers (`csum_block`, format globals).
- Threading (`pthread_mutex`, `pthread_cond`, worker threads).

## Integration Role
Core producer for `btrfs-image` dump mode. Output format and sanitation choices here define restore compatibility and privacy properties consumed by `image-restore.c`.

## Risks
- Global `current_version` mutates when `dump_data` is enabled; behavior depends on build flags (`EXPERIMENTAL`).
- Heavy memory pressure possible with large pending extents or high compression parallelism.
- Error handling in threaded path relies on shared `md->error`; early failures can leave partial output before final error.
- `copy_tree_blocks()` recursively traverses trees and may be expensive on damaged/large filesystems.

## Study Notes
- Superblock is read directly from device FD in one path to avoid mapping anomalies after balance.
- Metadata output is intentionally scrubbed/normalized; dumped blocks are not byte-identical copies.
