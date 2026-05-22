# Research: sources/base-system/btrfs-progs/tests/fsck-tests/072-verity-items/fsverity.img.xz

## Purpose
This file is a compact test fixture image used by the btrfs-progs fsck test case `072-verity-items`. It provides on-disk data that includes fs-verity-related metadata so `btrfs check` behavior can be validated against real filesystem structures.

## Important Metadata / Config
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/072-verity-items/fsverity.img.xz`
- Size: 2364 bytes
- File mode: `-rw-r--r--`
- Type: `XZ compressed data, checksum CRC64`
- Provenance indicator: co-located with `test.sh` in a numbered fsck test directory (`072-verity-items`), indicating this fixture is consumed by the test harness via image iteration.

## Dependencies
- Runtime consumer: the fsck test harness functions sourced from `$TEST_TOP/common` (indirect dependency through `test.sh`).
- Tooling expectation: xz-compressed test image support in the btrfs-progs test framework.

## Integration Role
Within this test directory, the harness (`check_all_images`) discovers and checks images. This fixture is the concrete input that triggers code paths where verity items appear in the fs tree, allowing the test to verify they are not treated as corruption.

## Risks
- Fixture opacity: as a binary compressed artifact, semantic changes are hard to review in diffs.
- Coupling risk: if `btrfs check` output semantics change, this fixture may become outdated while still looking unchanged at metadata level.
- Portability risk: tests depend on harness behavior for compressed image handling; regressions there can fail this case unrelated to verity logic.

## Study Notes
- For deeper inspection, decompress and inspect the embedded filesystem image in an isolated analysis workflow.
- Keep this fixture aligned with the expectation documented in `test.sh`: verity items in fs tree must not be reported as errors.
