# Group Research Trace: group-000957-cf0c99f63648

## Scope Summary
This group covers 12 binary fixtures under `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases`, all consumed by the local custom `test.sh` that overrides `check_image()` to run `btrfs check` on every discovered image.

Key integration behavior from `tests/common`:
- `check_all_images` discovers `*.img`, `*.img.xz`, `*.raw`, and `*.raw.xz` in sorted order.
- `.img` fixtures are restored via `btrfs-image -r` before checking.
- `.raw.xz` fixtures are decompressed by `xz` and treated as direct filesystem images.

The artifact set mixes baseline ref-type coverage (`keyed_*`, `shared_*`, `no_*`) with false-alert regression guards (`*_false_alert*`).

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/block_group_item_false_alert.raw.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/extent_data_ref.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/inline_regular_coexist.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_block_ref.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_only.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_with_reloc_leaf.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_with_shared_leaf.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/no_inline_ref.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/no_skinny_ref.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/ref_count_mismatch_false_alert.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_block_ref.img_research.md`

## Notes
All requested manifest files were treated as binary/unreadable artifacts and documented with metadata/provenance plus local harness context; no source-tree files outside `Docs/researches` were modified.
