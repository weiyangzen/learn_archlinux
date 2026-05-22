# Research: sources/base-system/btrfs-progs/btrfs-corrupt-block.c

## Purpose
Implements a destructive test utility to intentionally corrupt Btrfs on-disk structures for validation/recovery testing.

## Important Symbols/Config
- Main operation switches: extent/chunk record corruption, full extent/chunk tree corruption, inode/file-extent metadata edits, key/item/dir-item/block-group corruption, checksum deletion.
- Core helpers: `debug_corrupt_sector`, `corrupt_extent`, `btrfs_corrupt_extent_tree`, `corrupt_inode`, `corrupt_file_extent`, `corrupt_metadata_block`, `corrupt_key`, `delete_item`, `delete_csum`.
- Uses field-conversion enums (`convert_*_field`) to map CLI `--field` strings to mutable metadata members.
- Some paths explicitly disable COW (`corrupt_item_nocow`) to ensure chunk-recover testing sees overwritten originals.

## Dependencies
- Deeply coupled to internal Btrfs tree structures and transactional APIs from `kernel-shared/*`, `common/*`, and `check/repair.h`.
- Requires write-capable open (`OPEN_CTREE_WRITES`) and typically privileged device access.

## Integration Role
Serves QA/fuzz/recovery workflows by generating controlled corruption scenarios that `btrfs check`, rescue tools, and kernel mount code must handle.

## Risks
- By design can irreversibly damage filesystems.
- Multiple modes alter live tree metadata; misuse outside disposable images is high impact.
- Option combinations rely on strict preconditions (required root/key/field/logical args).

## Study Notes
The CLI supports both randomized corruption and targeted value injection (`--value`, `--offset`), enabling reproducible corruption cases for regression tests.
