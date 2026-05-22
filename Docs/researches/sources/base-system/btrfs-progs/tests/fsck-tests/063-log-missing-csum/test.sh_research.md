# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/063-log-missing-csum/test.sh`

## Purpose
Defines fsck test `063-log-missing-csum`, asserting that `btrfs check` detects missing log checksum items and exits with failure on provided images.

## Important Symbols / Config
- `source "$TEST_TOP/common" || exit`: imports shared test framework.
- `check_prereq btrfs`: requires built `btrfs` binary to exist before running.
- `check_image() { ... }`: overrides common `check_image` behavior for this case.
- `run_mustfail "missing log csum items not detected" "$TOP/btrfs" check "$1"`: central assertion; command must fail.
- `check_all_images`: enumerates `*.img`, `*.img.xz`, `*.raw`, `*.raw.xz` in the test dir and feeds each extracted image to `check_image`.

## Dependencies
- Bash interpreter.
- Shared helpers from `sources/base-system/btrfs-progs/tests/common` (`run_mustfail`, `check_prereq`, `check_all_images`, image extraction path).
- Local fixture `default.img.xz` (manifest peer file).
- Test environment variables populated by harness (`TEST_TOP`, `TOP`, logging/paths).

## Integration Role
This script is one leaf test in the `fsck-tests` suite. It narrows validation to a negative check path (detection-only), unlike the common default flow that may also attempt repair/recheck.

## Risks
- Assertion is exit-status based; it does not inspect exact diagnostic text, so reason-for-failure could change without detection.
- Uses `$TOP/btrfs` path and harness env; misconfigured build paths can cause prerequisite failures rather than behavioral signal.
- If additional images are added in this directory, they are implicitly included by `check_all_images` and can change test scope.

## Study Notes
- Minimal test surface: prerequisite check, local `check_image` override, then bulk fixture execution.
- Useful reference for writing focused "must fail" fsck regression tests with existing harness helpers.
