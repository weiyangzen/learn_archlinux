# Group Research Trace: `group-000983-a6dbc5b766df`

## Scope Summary
This worker slot reviewed two binary fsck fixtures under btrfs-progs test case `044-invalid-extent-item-generation`:
- `bad_extent_item_gen_for_data.img.xz`
- `bad_extent_item_gen_for_tree_block.img.xz`

Both are compressed image artifacts consumed by the generic fsck Type-1 image flow (no per-case `test.sh`). Execution path is through `tests/fsck-tests.sh` + `tests/common` (`check_all_images` -> `extract_image` -> `check_image`) where corruption is expected before repair and absence of corruption is expected after repair.

## Cross-File Notes
- Both files are XZ+CRC64 single-stream fixtures with equal uncompressed size (3,072 bytes each).
- They provide paired coverage for invalid extent-item generation in two contexts inferred by naming: data extent vs tree block.
- Provenance was captured via size, type, hash, and compression metadata; binary payloads are non-human-readable without specialized tooling.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/044-invalid-extent-item-generation/bad_extent_item_gen_for_data.img.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/044-invalid-extent-item-generation/bad_extent_item_gen_for_tree_block.img.xz_research.md`

## Constraints Compliance
- No web browsing used.
- Only `Docs/researches` outputs for this group were modified.
