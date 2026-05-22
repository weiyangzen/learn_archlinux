# Research: sources/base-system/btrfs-progs/image/image-restore.c

## Purpose
Implements metadump restore: parses dump clusters, optionally decompresses items, reconstructs logical-to-physical mapping from chunk metadata, writes restored blocks, and performs post-restore chunk/device fixups for mountable single-device output.

## Important Symbols / Config
- Restore lifecycle:
  - `mdrestore_init()/mdrestore_destroy()` manages runtime state, workers, caches, trees.
  - `restore_worker()` processes `async_work` queue; `wait_for_worker()` joins completion by polling queue/error state.
- Super/chunk fixup:
  - `update_super()` (current format) and `update_super_old()` (legacy restore mode).
  - `fixup_chunk_tree_block()` patches chunk-tree leaf items (stripe/devid/profile handling).
  - `write_backup_supers()` called after super restore for non-multi-device path.
- Mapping structures:
  - `chunk_tree` (logical keyed), `physical_tree` (physical keyed), `overlapping_chunks` list.
  - `logical_to_physical()` resolves target write location; supports DUP mirror second stripe.
- Chunk discovery:
  - `add_sys_array()`, `is_in_sys_chunks()`, `search_for_chunk_blocks()`, `build_chunk_tree()`.
  - Reads all clusters to locate chunk-tree leaves in system-chunk ranges.
- Metadata repair/finalization:
  - `remap_overlapping_chunks()` resolves physical overlaps and may force space-cache clear.
  - Transactional fixups: `fixup_dev_extents()`, `fixup_block_groups()`, `fixup_device_size()`, `fixup_chunks_and_devices()`.
- Public entry:
  - `restore_metadump(...)` supports stdin/image file, multi-device mode, optional second-pass `fixup_offset` writes.

## Dependencies
- Btrfs internals: super/chunk/dev trees, transaction APIs, mapping tree, extent cache.
- Zlib inflate/uncompress for compressed clusters.
- Shared image format/common helpers (`detect_version`, `csum_block`, `write_backup_supers`).
- POSIX file APIs (`pwrite`, `ftruncate`, `fstat`, `fseek`, `fread`).

## Integration Role
Primary consumer of metadump format. It bridges raw dump data to a valid restored filesystem image/device and coordinates post-processing needed by modern kernel mount expectations.

## Risks
- Complex state machine with threaded IO + metadata rewrites; failures can leave partial writes.
- Multiple `exit(1)` calls inside helper paths bypass normal cleanup when triggered.
- Overlap remapping can change physical layout and clear cache generation, impacting fidelity/perf.
- Corruption checks are strict; malformed images fail early with `-EIO`/`-EUCLEAN`.

## Study Notes
- Restore behavior differs significantly by flags: `old_restore`, `multi_devices`, and `fixup_offset`.
- For regular files, code ensures output file is enlarged to superblock-declared size for kernel compatibility.
