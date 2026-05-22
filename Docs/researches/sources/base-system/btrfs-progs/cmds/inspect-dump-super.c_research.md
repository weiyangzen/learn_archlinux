# Research: sources/base-system/btrfs-progs/cmds/inspect-dump-super.c

## Purpose
Implements `btrfs inspect-internal dump-super` to read and print one or more superblock mirrors from devices/files.

## Important Symbols / Config
- `load_and_dump_sb(...)`:
  - validates readable range with `fstat` + `lseek`
  - reads with `sbread`
  - validates magic unless `--force`
  - outputs via `btrfs_print_superblock(full)`.
- CLI options:
  - `-f/--full`, `-a/--all`, `-s/--super`, `--bytenr`, `-F/--force`
  - deprecated compatibility: `-i` and old `-s <bytenr>` behavior.

## Dependencies
- superblock and print helpers from `kernel-shared/*`
- parse helpers and command infra from common/cmd layers.

## Integration Role
Low-level forensic/diagnostic command in `inspect-internal` suite.

## Risks / Edge Cases
- Reads beyond file end are silently skipped in some paths (returns 0 for absent mirrors).
- `--force` can print corrupted/non-Btrfs blocks; output may mislead without context.
- Deprecated option semantics are still accepted, increasing parser complexity.

## Study Notes
- Good reference for mirror offset handling via `btrfs_sb_offset(idx)` and fallback bytenr paths.
