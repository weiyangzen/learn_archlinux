# Research: sources/base-system/btrfs-progs/tests/fsck-tests/034-bad-inode-flags/test.sh

## Purpose
This shell test validates that `btrfs check` detects invalid inode flags on symlink metadata states that cannot be set through standard syscall/ioctl paths. It is a negative test: successful behavior is command failure with corruption reporting.

## Important Symbols / Config
- `source "$TEST_TOP/common" || exit`
  - Imports shared test harness functions/variables and aborts immediately if unavailable.
- `check_prereq btrfs`
  - Declares `btrfs` as required prerequisite before running test logic.
- `check_image()`
  - Per-image callback invoked by harness.
  - Calls:
    - `run_mustfail "check should report errors about inode flags" $SUDO_HELPER "$TOP/btrfs" check "$1"`
  - Asserts `btrfs check` must fail for provided image.
- `check_all_images`
  - Harness entrypoint that discovers and runs `check_image` for image fixtures in this case directory (e.g., `default_case.img`).

## Dependencies
- Bash runtime (`#!/bin/bash`).
- Test harness file at `$TEST_TOP/common` providing:
  - `check_prereq`, `run_mustfail`, `check_all_images`
  - environment like `$TOP`, `$SUDO_HELPER`
- Built `btrfs` binary expected at `$TOP/btrfs`.
- Fixture image(s) colocated in same directory.

## Integration Role
- Acts as the executable contract for case `034-bad-inode-flags` within `btrfs-progs/tests/fsck-tests`.
- Connects static corruption fixture(s) to standardized harness execution and failure assertion primitives.

## Risks
- Assertions are exit-code focused; diagnostic content changes may reduce specificity unless checked elsewhere.
- Hardcoded binary path (`$TOP/btrfs`) can fail if build/layout conventions change.
- Privilege helper behavior (`$SUDO_HELPER`) can affect reproducibility across environments.

## Study Notes
- Test intent is clearly captured in comments: verify checker support for impossible-by-API inode flag states.
- The script is intentionally small; most behavior is delegated to shared harness utilities.
- Pair this script with its fixture(s) for full case comprehension.
