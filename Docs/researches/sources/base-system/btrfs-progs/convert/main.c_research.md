# Research: sources/base-system/btrfs-progs/convert/main.c

## Purpose
Top-level `btrfs-convert` command implementation: CLI handling, source-fs probing, used-space planning, conversion execution, rollback, and finalization.

## Important Symbols / Flow
- Backend registry/probing:
  - `convert_operations[]`, `convert_open_fs()` chooses ext2/reiserfs handler.
- Planning and image creation:
  - `calculate_available_space()`: derives data-chunk candidates + free regions, excludes reserved ranges.
  - `create_image(...)`: builds `<source>_saved/image` inode mapping old fs bytes (including reserved-range relocation).
- Reserved-range handling:
  - `migrate_reserved_ranges()` / `wipe_reserved_ranges()` to protect/move superblock zones.
- Conversion orchestration:
  - `do_convert(...)` sequence:
    1. open+validate source fs
    2. read used space
    3. construct temp btrfs (`make_convert_btrfs`)
    4. open temporary ctree and init roots/chunks/subvols
    5. create image file
    6. copy inodes (with optional progress thread)
    7. link saved subvolume
    8. rebuild uuid tree, set label
    9. migrate temporary super to canonical location
    10. optional free-space-tree creation and finalize on close
- Rollback path:
  - `do_rollback(...)` validates convert image extent mapping, reads reserved-zone bytes from image, writes them back to on-disk reserved ranges.
- CLI:
  - `BOX_MAIN(convert)` parses flags (`--rollback`, `--checksum`, `--uuid`, `-O`, label/copy-label, no-xattr/no-inline/no-datasum, progress toggles).

## Dependencies
- Almost all major common and kernel-shared btrfs utilities, plus threading/task helpers and feature parsers.
- `common.c` and backend ops via `source-fs.h` contracts.

## Integration Role
Single executable control plane coordinating conversion safety, metadata generation, and user-facing behavior.

## Risks
- Multi-stage flow has partial-commit boundary: after super migration, failures may leave a non-finalized non-mountable btrfs (explicitly warned).
- Complex reserved-range and chunk-layout math is sensitive to alignment and corner cases.
- Rollback depends on strict 1:1 extent mapping invariants outside reserved ranges.

## Study Notes
- The large design comment at file start is accurate and worth keeping as mental model for both convert and rollback directions.
