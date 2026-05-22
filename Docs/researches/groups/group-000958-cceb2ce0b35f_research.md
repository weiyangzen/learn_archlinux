# Group Research Trace: group-000958-cceb2ce0b35f

## Scope
Reviewed all manifest files under:
- `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/`

The group contains one orchestration script (`test.sh`) and five binary fixtures (two `.img`, three `.xz`-compressed artifacts). The script relies on `tests/common` helpers (`check_all_images`, `extract_image`, `run_check`) to restore/decompress fixtures and run `btrfs check` across them.

## Group-Level Observations
- Test design is fixture-driven: semantic coverage is encoded in filenames and binary corpus, not in script logic.
- Binary fixture classes in this group:
  - Raw compressed filesystem image (`shared_block_ref_only.raw.xz`, 128 MiB uncompressed).
  - Metadump-style images (`*.img`, `*.img.xz`) requiring restore via `btrfs-image -r`.
- Main regression focus from comments: shared/keyed refs, lowmem false alerts, and rare reloc-tree backref forms.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_block_ref_only.raw.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_data_ref.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_data_ref_only.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/test.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/tree_reloc_for_data_reloc.img.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/tree_reloc_for_fs_tree.img.xz_research.md`
