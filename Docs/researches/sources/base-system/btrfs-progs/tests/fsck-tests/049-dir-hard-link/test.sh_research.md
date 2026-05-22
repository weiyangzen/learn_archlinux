# Research: sources/base-system/btrfs-progs/tests/fsck-tests/049-dir-hard-link/test.sh

## Purpose
This test script validates that `btrfs check` detects a corrupted directory hard-link condition (directory with two links / overlapped dir case) and fails accordingly.

## Important Symbols / Config
- `source "$TEST_TOP/common" || exit`
  - Imports shared fsck-test harness helpers and exits if unavailable.
- `check_prereq btrfs`
  - Declares `btrfs` tool requirement before test execution.
- `check_image()`
  - Per-image test callback invoked by the shared harness.
  - Executes `"$TOP/btrfs" check "$1"` via `run_mustfail`.
- `run_mustfail "dir with 2 links not detected" ...`
  - Asserts command must fail; if it succeeds, the test fails with this diagnostic.
- `check_all_images`
  - Shared harness entrypoint to run `check_image` across image fixtures (here, `default.img.xz`).

## Dependencies
- External commands/tools: `bash`, `btrfs` binary (`$TOP/btrfs`).
- Harness variables/functions from `common`: `TEST_TOP`, `TOP`, `check_prereq`, `run_mustfail`, `check_all_images`.
- Test fixture image(s) colocated in the same test directory.

## Integration Role
- Part of `btrfs-progs` fsck regression suite under `tests/fsck-tests`.
- Encodes a historical bug expectation: corruption should be caught by `btrfs check` (not only tree-checker).
- Works as a guardrail during changes to checker logic.

## Risks
- Relies on shared helper semantics; changes in `common` can alter behavior without local edits.
- Assertion checks failure status, not detailed stderr pattern, so it may miss reason-specific regressions.
- Uses environment variables from harness; running standalone may be misleading or fail setup.

## Study Notes
- Comments capture intent and bug history context clearly; useful for mapping to upstream issue discussions.
- If stronger guarantees are needed, augment with message-pattern assertions for precise failure causes.
