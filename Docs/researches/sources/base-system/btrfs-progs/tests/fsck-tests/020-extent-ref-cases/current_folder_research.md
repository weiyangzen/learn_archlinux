# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 18
- Recursive files: 18
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/block_group_item_false_alert.raw.xz`

- Status: `OK`
- Compressed raw Btrfs filesystem image used in fsck test case `020-extent-ref-cases` to guard against a historical low-memory false alert around block-group/first-extent placement.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/block_group_item_false_alert.raw.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/extent_data_ref.img`

- Status: `OK`
- Metadata-dump image targeting extent data backreference handling (`extent_data_ref`) in `btrfs check`.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/extent_data_ref.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/inline_regular_coexist.img`

- Status: `OK`
- Metadata-dump fixture for a coexistence edge case between inline extents and regular extent records.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/inline_regular_coexist.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_block_ref.img`

- Status: `OK`
- Binary metadata fixture for keyed block backreference validation (`keyed_block_ref`) in fsck extent-ref checks.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_block_ref.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref.img`

- Status: `OK`
- Metadata fixture for keyed data-reference handling (`keyed_data_ref`) in Btrfs extent-ref consistency checks.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_only.img`

- Status: `OK`
- Targeted metadata fixture representing a keyed-data-reference-only scenario (absence of alternate ref forms).
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_only.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_with_reloc_leaf.img`

- Status: `OK`
- Crafted metadata fixture combining keyed data references with relocation-tree leaf involvement (`with_reloc_leaf`).
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_with_reloc_leaf.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_with_shared_leaf.img`

- Status: `OK`
- Fixture for keyed data references interacting with shared metadata leaf structures (`with_shared_leaf`).
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_with_shared_leaf.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/no_inline_ref.img`

- Status: `OK`
- Fixture for an extent item intentionally lacking inline references (`no_inline_ref`), a case explicitly called out in test comments.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/no_inline_ref.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/no_skinny_ref.img`

- Status: `OK`
- Covers non-skinny reference format handling (`no_skinny_ref`) in extent-ref fsck logic.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/no_skinny_ref.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/ref_count_mismatch_false_alert.img`

- Status: `OK`
- False-alert regression fixture for reference-count mismatch detection, intended to ensure fsck does not raise incorrect mismatch errors.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/ref_count_mismatch_false_alert.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_block_ref.img`

- Status: `OK`
- Metadata-dump fixture for shared block reference validation (`shared_block_ref`) within extent-ref fsck coverage.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_block_ref.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_block_ref_only.raw.xz`

- Status: `OK`
- Binary test fixture for fsck extent-reference validation, specifically the "shared block ref only" case mentioned by filename. It is consumed by the directory-level `check_all_images` flow in `test.sh`.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_block_ref_only.raw.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_data_ref.img`

- Status: `OK`
- Binary fsck fixture for the "shared data ref" backreference scenario. Used to verify `btrfs check` handling of shared data extent references.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_data_ref.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_data_ref_only.img`

- Status: `OK`
- Binary fsck fixture for the narrower "shared data ref only" case. Designed to isolate data-ref-only behavior during backreference validation.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_data_ref_only.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/test.sh`

- Status: `OK`
- Entry-point test driver for fsck extent-reference scenarios in this directory. It invokes `btrfs check` against all local `.img/.img.xz/.raw/.raw.xz` fixtures.
- - Shebang: `#!/bin/bash`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/tree_reloc_for_data_reloc.img.xz`

- Status: `OK`
- Compressed binary fixture for reloc-tree backreference behavior in a data-relocation context (`data_reloc` by filename).
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/tree_reloc_for_data_reloc.img.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/tree_reloc_for_fs_tree.img.xz`

- Status: `OK`
- Compressed binary fixture for reloc-tree backreference handling in an FS-tree context (`fs_tree` variant).
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/tree_reloc_for_fs_tree.img.xz`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
