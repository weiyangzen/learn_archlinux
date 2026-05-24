# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/024-fst-bitmaps/test.sh

Source group: `group-001117-539708166135`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/btrfs-progs/tests/mkfs-tests/024-fst-bitmaps/test.sh`

### Purpose
Validates that creating a new Btrfs filesystem with `free-space-tree` enabled does **not** create `FREE_SPACE_BITMAP` entries on an empty filesystem. This protects an expected metadata invariant at mkfs time.

### Important Symbols / Configuration
- `source "$TEST_TOP/common"`: loads shared test harness helpers and globals.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: ensures required binaries exist.
- `setup_loopdevs 4`, `prepare_loopdevs`: provisions 4 loop devices for multi-device mkfs.
- `dev1=${loopdevs[1]}`: primary device used for post-mkfs inspection/check.
- `test_do_mkfs()`:
  - runs `mkfs.btrfs` via `run_check` with forced format (`-f`) and caller args.
  - runs `btrfs check` and fails if output contains `warning` (case-insensitive).
- Invocation: `test_do_mkfs -m raid1 -d raid0 ${loopdevs[@]}` (metadata/data profile coverage).
- Inspection:
  - `btrfs inspect-internal dump-tree -t free_space "$dev1"` redirected to temp file.
  - `grep -q FREE_SPACE_BITMAP` must be false; otherwise fail.

### Dependencies
- Test framework functions from `common` (`run_check`, `run_check_stdout`, `_fail`, temp helpers, loop helpers, cleanup helpers).
- Runtime tools: `mkfs.btrfs`, `btrfs`, `grep`, shell utils.
- Elevated execution path through `$SUDO_HELPER`.

### Integration Role
Part of `mkfs-tests`, specifically regression/behavior checks around free-space-tree initialization. It gates metadata layout behavior immediately after filesystem creation, before workload writes.

### Risks / Fragility
- Warning detection is broad (`grep -iq warning`), potentially sensitive to output wording changes.
- Uses only `dev1` for tree inspection in a multi-device setup; assumes relevant free-space-tree state is visible there.
- Temp cleanup uses glob-like `"$tmp*"` inside quotes; shell won’t expand `*` when quoted, so cleanup may be ineffective depending on `_mktemp` naming expectations.

### Study Notes
- This test targets “absence of bitmap representation on empty FS,” implying expected use of extents-only free-space representation at initialization.
- RAID profile mix (`-m raid1 -d raid0`) suggests validating behavior under nontrivial allocation profiles, not just single-device defaults.
- Good companion reading: other `mkfs-tests/024-fst-bitmaps/*` cases to map when bitmap creation is expected vs forbidden.

