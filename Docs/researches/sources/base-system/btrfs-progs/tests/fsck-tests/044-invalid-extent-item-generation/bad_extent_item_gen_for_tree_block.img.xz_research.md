# Research: `bad_extent_item_gen_for_tree_block.img.xz`

## Source
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/044-invalid-extent-item-generation/bad_extent_item_gen_for_tree_block.img.xz`
- File kind: binary (`XZ compressed data`, CRC64)
- Size: 1,804 bytes (compressed)
- SHA-256: `195fa3cfc0eb04b1e5dd1edcae82b6fe5b8c0f11512435198c03962a8e7c4545`

## Purpose
This binary fixture supports fsck test case `044-invalid-extent-item-generation` and appears to represent a tree-block variant of invalid extent-item generation corruption. It is used to validate that `btrfs check` catches the corruption and can repair it.

## Important Symbols / Config / Encoded Properties
- Container format: XZ stream, single stream/single block, CRC64 integrity check.
- `xz -lv` metadata:
  - Uncompressed size: 3,072 bytes
  - Compressed size: 1,804 bytes
- Executed under common fsck harness settings:
  - `extract_image()` path for `.img.xz` + `btrfs-image -r` restoration.
  - `check_image()` sequence: expected initial check failure, forced repair, post-repair successful check.
  - `BTRFS_PROGS_DEBUG_STRICT_CHUNK_ALIGNMENT=y` set during test checks.

## Dependencies
- Toolchain: `btrfs`, `btrfs-image`, `btrfs-corrupt-block`, `btrfstune`, `xz`.
- Framework scripts: `tests/fsck-tests.sh` and helper functions in `tests/common`.

## Integration Role
- Type-1 fsck fixture (no local `test.sh` in case directory).
- Auto-picked by `check_all_images()` via `*.img.xz` discovery in `044-invalid-extent-item-generation`.
- Complements the paired `...for_data...` image to cover another extent-item-generation corruption path (tree block context).

## Risks
- Fixture intent depends on naming convention and upstream test harness semantics; no inline schema/document metadata.
- Tight coupling to specific checker diagnostics/repair behavior may cause brittle results if validator logic evolves.
- Binary corruption fixtures are hard to regenerate/inspect without original crafting workflow.

## Study Notes
- Decompressed payload size is also `3,072` bytes and classifies as generic `data` via `file`; deeper field-level interpretation would require specialized btrfs internal decode tooling.
- This fixture is slightly smaller than the data variant when compressed, suggesting different byte-level corruption patterns despite equal uncompressed length.
