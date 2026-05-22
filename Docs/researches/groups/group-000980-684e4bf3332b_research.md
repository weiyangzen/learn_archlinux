# Group Research: group-000980-684e4bf3332b (Worker slot 19)

## Scope Summary
This group covers one fsck-test fixture directory in btrfs-progs tests: `041-invalid-root-generation`.

Key findings:
- The directory is fixture-driven (no local script), containing a crafted binary test image and a lowmem-repair capability beacon.
- `.lowmem_repairable` is a harness control artifact documented in `tests/README.md` and enforced by `_skip_spec()` in `tests/common.local`.
- `default_case.img` is a small opaque binary fixture (3 KiB) with stable hash and mixed sparse/compressed-looking byte regions, suitable for deterministic corruption regression input.

## Integration Notes
- In lowmem override mode (`TEST_ARGS_CHECK=--mode=lowmem`) with `--repair`, presence of `.lowmem_repairable` allows this case to proceed instead of being skipped.
- The binary image and marker must remain co-located for expected harness behavior.

## Per-file Research Docs
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/041-invalid-root-generation/.lowmem_repairable_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/041-invalid-root-generation/default_case.img_research.md`
