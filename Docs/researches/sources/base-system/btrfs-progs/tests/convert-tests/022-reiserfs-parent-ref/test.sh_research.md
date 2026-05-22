# Research: sources/base-system/btrfs-progs/tests/convert-tests/022-reiserfs-parent-ref/test.sh

## Purpose
This shell test validates `btrfs-convert` behavior when converting a ReiserFS filesystem that contains nested directories and file data. The stated assertion is that only the toplevel directory self-reference should be created, guarding against incorrect parent-reference handling during conversion.

## Important Symbols / Config
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports shared test harness helpers and conversion-specific helpers.
- `check_kernel_support_reiserfs`: skips with `_not_run` when kernel ReiserFS support is missing.
- `check_prereq btrfs-convert`, `check_global_prereq mkreiserfs`: ensures required tooling exists.
- `setup_root_helper`, `prepare_test_dev`: prepares privileged execution and disposable test block device.
- Device/filesystem parameters:
  - `mkreiserfs -q -f -b 4096 "$TEST_DEV"` creates ReiserFS with 4 KiB block size.
  - Test payload: `dd if=/dev/urandom of="$TEST_MNT/a/x" bs=1M count=64` writes 64 MiB random data.
- Conversion/validation:
  - `"$TOP/btrfs-convert" "$TEST_DEV"`
  - `"$TOP/btrfs" check "$TEST_DEV"`

## Dependencies
- Runtime tools: `mkreiserfs`, `dd`, `mkdir`, mount/umount utilities, `btrfs-convert`, `btrfs check`.
- Kernel capability: ReiserFS mount support.
- Test harness environment variables/functions from `common` and `common.convert` (for `run_check*`, mount helpers, `SUDO_HELPER`, `TEST_DEV`, `TEST_MNT`, `TOP`).

## Integration Role
- Located in `convert-tests/022-reiserfs-parent-ref`, this is a targeted regression/invariant test inside the btrfs-progs conversion test suite.
- It exercises an end-to-end path:
  1. format test device as ReiserFS,
  2. create specific directory/file topology,
  3. unmount,
  4. convert to Btrfs,
  5. run structural checker (`btrfs check`).
- Serves as a guardrail against convert-time metadata/linkage regressions for ReiserFS inputs.

## Risks / Failure Modes
- Environment-sensitive skip behavior: lack of ReiserFS kernel support causes non-execution and can hide regressions in CI profiles lacking that module.
- Privilege/device dependence: failures in helper setup, loop/device allocation, or sudo configuration may appear as infrastructure noise.
- Heavy I/O (`64 MiB` random write) may increase runtime variance on constrained builders.
- The script checks conversion and filesystem consistency but does not explicitly inspect parent-ref entries itself; it relies on conversion/check tooling to surface the targeted class of bug.

## Study Notes
- The test intent is encoded in the leading comment rather than explicit post-conversion metadata queries.
- `run_check_*` wrappers indicate failures are expected to be hard-fail at each stage, with no custom cleanup logic in this file (cleanup likely centralized in harness).
- The chosen structure (`/a`, `/a/x`, `/a/y`) is minimal but sufficient to force non-root directory/object relationships during conversion.

## File Metadata
- Path: `sources/base-system/btrfs-progs/tests/convert-tests/022-reiserfs-parent-ref/test.sh`
- Size: `733 bytes`
- Type: `Bourne-Again shell script text executable (ASCII)`
