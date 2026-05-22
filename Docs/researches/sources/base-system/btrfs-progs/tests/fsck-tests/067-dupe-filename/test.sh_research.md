# Research: sources/base-system/btrfs-progs/tests/fsck-tests/067-dupe-filename/test.sh

## Purpose
- Defines fsck test case `067-dupe-filename` to verify that `btrfs check` reports duplicate filename conditions as an error.

## Important Symbols and Config
- Shebang: `#!/bin/bash`
- `source "$TEST_TOP/common" || exit`
  - Imports shared test framework utilities and exits immediately if unavailable.
- `check_prereq btrfs`
  - Declares runtime prerequisite on `btrfs` tool availability.
- `check_image()`
  - Per-image assertion wrapper.
  - Executes `"$TOP/btrfs" check "$1"` via `run_mustfail`.
  - Message string: `duplicate filename not reported as error`.
- `check_all_images`
  - Delegates image discovery/execution to shared harness (typically runs `check_image` for fixture images in this test directory).

## Dependencies
- Depends on environment variables/functions from `common` test harness: `TEST_TOP`, `TOP`, `run_mustfail`, `check_all_images`, `check_prereq`.
- Depends on compiled/available `btrfs` binary at `"$TOP/btrfs"`.
- Depends on local fixture image `default.img.xz` as test input.

## Integration Role
- Thin adapter layer between fsck fixture data and generic test framework.
- Encodes the expected outcome contract for this case: `btrfs check` must fail rather than pass.

## Risks
- If `run_mustfail` semantics or exit-code expectations change in `common`, this test may produce false positives/negatives.
- Hardcoded diagnostic message can mislead if failure reason changes but command still fails.
- The test validates failure presence, not specific error text/content, so it may miss regressions in reporting quality.

## Study Notes
- High signal-to-noise minimal test wrapper; most behavior lives in shared harness.
- To deepen analysis, inspect `tests/common` and fsck test framework call graph for image enumeration and decompression steps.
