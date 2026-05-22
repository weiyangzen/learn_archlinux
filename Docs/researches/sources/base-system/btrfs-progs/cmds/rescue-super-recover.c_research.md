# rescue-super-recover.c Research

## Purpose
Implements superblock rescue (`btrfs rescue super-recover`): scans superblock mirrors across filesystem devices, classifies good/bad copies, and rewrites bad ones from a chosen good source.

## Important Symbols / Config
- Recovery context: `struct btrfs_recover_superblock` with good/bad lists and `max_generation`.
- Record type: `struct super_block_record` (device, bytenr, super copy).
- Core flow:
  - `read_dev_supers` / `read_fs_supers`
  - generation-based good/bad partitioning
  - optional confirmation prompt (`ask_user`) unless `-y`
  - open ctree in recover-super mode and `write_all_supers`.
- Return-code mapping printed by `recover_err_str`.

## Dependencies
- device scan helpers (`btrfs_scan_fs_devices`)
- super read/write helpers and ctree open/close functions.

## Integration Role
- Focused rescue command for superblock corruption incidents.
- Shares command entry integration through `rescue.c`.

## Risks
- Writes superblocks directly; wrong device/path can destroy non-Btrfs content.
- Good/bad determination depends heavily on generation heuristics; edge cases may still require manual validation.

## Study Notes
- Review generated good/bad super listing in verbose mode before approving writeback.
- Return code semantics are intentionally non-POSIX-like (2/3/4 carry outcome categories).
