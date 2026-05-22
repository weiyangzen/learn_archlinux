# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/061-out-of-order-inline-backref/test.sh`

## Purpose
This test script validates that `btrfs check` detects a specific metadata corruption pattern: out-of-order inline backref items. It codifies a regression scenario reportedly produced by `ntfs2btrfs` where earlier `btrfs-check` behavior missed the error.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers and environment.
- `check_prereq btrfs`: gates execution on availability of the `btrfs` tool.
- `check_image()`: per-image callback used by harness image iteration.
- `run_mustfail "out-of-order inline backref items not detected" "$TOP/btrfs" check "$1"`: asserts `btrfs check <image>` fails for the malformed image; includes explicit failure message if corruption is not detected.
- `check_all_images`: harness entry point that enumerates test images in the directory and invokes `check_image`.

## Dependencies
- Shell: `/bin/bash`.
- Harness variables/functions from `tests/common` via `$TEST_TOP/common`.
- `btrfs` userspace utility binary exposed at `$TOP/btrfs`.
- Companion image file(s) in same test directory, primarily `btrfs_image.img.xz`.

## Integration Role
- Located under `tests/fsck-tests`, so this is part of btrfs-progs fsck/check regression coverage.
- Integrates with the shared harness pattern used by neighboring tests: prereq gate, local `check_image`, and `check_all_images` dispatch.
- Acts as a negative test: success means command failure is observed for corrupted input.

## Risks
- Detection relies on exact `btrfs check` behavior; if output/exit semantics change, test may require harness adaptation.
- Narrow scope: validates detection only, not repair quality or specific diagnostic text.
- Implicit dependency on harness decompression/loading path for `.img.xz`; harness changes could affect execution indirectly.

## Study Notes
- Script is intentionally minimal and delegates complexity to harness helpers.
- The explicit historical note in comments captures the regression motivation and helps preserve test intent during future refactors.
