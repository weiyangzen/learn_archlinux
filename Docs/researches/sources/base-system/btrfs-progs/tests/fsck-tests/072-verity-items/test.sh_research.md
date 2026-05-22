# Research: sources/base-system/btrfs-progs/tests/fsck-tests/072-verity-items/test.sh

## Purpose
This script defines fsck test case `072-verity-items` for btrfs-progs. It verifies that `btrfs check` handles filesystems containing fs-verity items without flagging those items as errors.

## Important Symbols / Config
- Shebang: `#!/bin/bash`
- `source "$TEST_TOP/common" || exit`: imports shared test harness functions and exits if unavailable.
- `check_prereq btrfs`: declares/validates prerequisite availability for running btrfs checks.
- `check_image() { ... }`: per-image test callback.
  - Calls `run_check "$TOP/btrfs" check "$1"`.
  - Encodes expected behavior through comments: verity data exists in fs tree and must not trigger check errors.
- `check_all_images`: dispatches the callback over images in this case directory (including `fsverity.img.xz`).

## Dependencies
- Environment variables from harness: `TEST_TOP`, `TOP`.
- Shared harness API from `common`: `check_prereq`, `run_check`, `check_all_images`.
- Binaries/tools: built or available `btrfs` executable referenced as `$TOP/btrfs`.

## Integration Role
This is the executable test entrypoint in the fsck test suite directory. It binds suite-level helper infrastructure to local fixture images and defines the correctness oracle for verity-item handling.

## Risks
- Implicit assertions: correctness is encoded in harness behavior and comments, not explicit output matching in this script.
- External coupling: failures in `$TEST_TOP/common` or `$TOP/btrfs` path resolution can mask the intended verity validation.
- Coverage scope: this case checks non-error handling for existing verity items but may not cover broader fs-verity edge cases.

## Study Notes
- To understand pass/fail criteria fully, inspect the shared `common` harness implementation of `run_check` and `check_all_images`.
- The script is intentionally minimal; most logic is delegated to framework helpers for consistency across fsck tests.
