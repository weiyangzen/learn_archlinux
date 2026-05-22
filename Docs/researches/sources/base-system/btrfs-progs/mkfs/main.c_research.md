# Research: sources/base-system/btrfs-progs/mkfs/main.c

## Purpose
Primary mkfs CLI orchestration (`BOX_MAIN(mkfs)`): parses options, validates devices/options, prepares devices, invokes low-level mkfs bootstrap, creates final block groups/roots, optionally imports `--rootdir`, cleans temporary chunks, and finalizes filesystem metadata.

## Important symbols/config
- Runtime toggles: `opt_zero_end`, `opt_discard`, `opt_zoned`, `opt_oflags`.
- Allocation accounting: `struct mkfs_allocation` (`data/metadata/mixed/system/remap`).
- Device prep thread context: `struct prepare_device_progress` + `prepare_one_device`.
- Block-group/metadata orchestration:
  - `create_metadata_block_groups`, `create_data_block_groups`, `create_raid_groups`.
  - `cleanup_temp_chunks` + `is_temp_block_group` + `discard_logical_range`.
  - `recow_roots`/`__recow_root` to migrate tree blocks into final profiles.
- Feature/bootstrap helpers:
  - `create_global_roots` (extent-tree-v2), `setup_raid_stripe_tree_root`, `setup_remap_tree_root`.
  - `setup_quota_root` (including qgroup rescan/repair path).
- Rootdir/user-option parsing helpers:
  - `parse_compression`, `parse_subvolume`, `parse_inode_flags`.
- Free-space discard pipeline after mkfs: `discard_free_space -> queue_discard_logical -> discard_all_devices`.

## Dependencies
- `mkfs/common.h` for low-level constructor and size/status checks.
- `mkfs/rootdir.h` for source-dir population and shrink APIs.
- Extensive `kernel-shared` transaction, tree, volume, zoned, and fs feature helpers.
- `pthread` for parallel device preparation and `blkid` for zoned-related warnings.

## Integration role
Serves as control-plane glue:
1. Resolve CLI policy and feature implications.
2. Call `make_btrfs` to seed initial temporary fs.
3. Reopen and complete structural setup (chunks, roots, qgroups, optional rootdir data).
4. Finalize and register block devices.

## Risks
- High branch complexity around feature interactions (zoned, mixed-bg, remap-tree, extent-tree-v2, RAID profiles).
- Several fatal paths use `exit(1)` directly while others propagate `ret`; behavior is correct but non-uniform.
- Multi-threaded device prep reports primary-device error first; secondary failures may surface later.
- Correctness depends on transaction sequencing (commit before recow); regressions here can leave metadata in temporary chunks.

## Study notes
- The file deliberately does mkfs in phases: temporary image creation, final allocation profile setup, re-COW migration, optional rootdir ingestion, then cleanup.
- `--rootdir` path is limited to one device and can optionally shrink resulting image to last dev extent boundary.
- Discard logic avoids RAID56 cases and can consume free-space-tree extents/bitmaps for trim queueing.
