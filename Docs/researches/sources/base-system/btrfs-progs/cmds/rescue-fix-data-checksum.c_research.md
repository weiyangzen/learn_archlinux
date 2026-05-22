# rescue-fix-data-checksum.c Research

## Purpose
Implements `btrfs rescue fix-data-checksum`: scans csum tree against all mirrors, reports corrupted logical blocks and affected files, and optionally repairs checksum items using selected mirror data.

## Important Symbols / Config
- Corruption tracking:
  - `struct corrupted_block` (logical, mirror bitmap, mirror count)
  - global list `corrupted_blocks`.
- Scan/verify pipeline:
  - `iterate_csum_root` -> `iterate_one_csum_item` -> `verify_one_data_block`
  - detects IO/read and csum mismatches per mirror.
- Repair actions:
  - readonly/interactive/update-csum modes from `enum btrfs_fix_data_checksum_mode`
  - interactive prompt `ask_action`
  - `update_csum_item` writes new checksum in transaction.
- Reporting and inode path mapping:
  - `iterate_inodes_from_logical` callback `print_filenames`.
- Entry point: `btrfs_recover_fix_data_checksum(path, mode, mirror)`.

## Dependencies
- ctree and csum helpers (`btrfs_csum_root`, `btrfs_lookup_csum`, `read_data_from_disk`)
- backref/path resolution (`paths_from_inode`, `iterate_inodes_from_logical`)
- transaction APIs and mount-state checks.

## Integration Role
- Targeted rescue tool for data-vs-csum mismatches, distinct from metadata tree recovery.
- Provides both audit and repair workflows under CLI options in `rescue.c`.

## Risks
- Repair strategy updates checksum to match chosen mirror; if wrong mirror selected, can legitimize bad data.
- Global mutable list and interactive stdin mode reduce suitability for non-interactive automation.
- Contains minor quality issues (typos in messages and one `%m` typo path) that can hinder diagnostics.

## Study Notes
- Use readonly mode first to collect impact before any repair action.
- Mirror-aware behavior is critical; verify RAID profile and mirror health before `update-csum` mode.
