# Group Research Trace: group-000940-300ee07e7117 (Worker slot 17)

## Scope Summary
This group covers one fsck lowmem repair marker and one binary fsck fixture under:
`sources/base-system/btrfs-progs/tests/fsck-tests/001-bad-file-extent-bytenr/`.

The pair functions together in the btrfs-progs test harness:
- `.lowmem_repairable` controls whether lowmem `--repair` runs are allowed for the case.
- `default_case.img` is the actual crafted corruption input used by the generic fsck image test path.

## Per-file Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/001-bad-file-extent-bytenr/.lowmem_repairable_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/001-bad-file-extent-bytenr/default_case.img_research.md`

## Notes
All manifest-listed files were read directly from local workspace, including full-byte inspection of the binary fixture. No web resources were used.
