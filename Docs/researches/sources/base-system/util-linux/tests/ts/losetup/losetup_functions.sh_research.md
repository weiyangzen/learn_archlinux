# Research: sources/base-system/util-linux/tests/ts/losetup/losetup_functions.sh

Source group: `group-009458-cd4668661c8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/util-linux/tests/ts/losetup/losetup](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/losetup/losetup)

- **Purpose:** Validates `losetup` behavior when backing storage is a regular file, covering default attach plus `--offset`, `--sizelimit`, and combined section mapping.
- **Important symbols/config:**
  - `TS_TOPDIR`, `TS_DESC`, `ts_init`, `ts_finalize` drive harness lifecycle.
  - Preflight sanity checks: `losetup --version`, invalid option behavior, empty `$TS_OUTPUT`.
  - `BACKFILE=$(ts_image_init 10)` creates a 10 MiB test image.
  - Subtests: `file-show`, `file-offset`, `file-sizelimit`, `file-section`.
  - Uses `lo_print` helper to capture offset/sizelimit/effective size.
- **Dependencies:** `functions.sh` harness API, `losetup_functions.sh`, external commands `losetup`, `lsblk`, `udevadm`; requires root and loop support (`ts_skip_nonroot`, `ts_check_losetup`).
- **Integration role:** Baseline functional test for loop-file setup semantics; feeds standardized output for comparison in util-linux test suite.
- **Risks/fragility:**
  - If `LODEV` is empty, script logs but still executes detach calls, which may emit noisy failures.
  - Unquoted `$BACKFILE` in `rm -rf $BACKFILE` is safe here (generated path) but stylistically brittle.
  - Relies on udev timing; only final `udevadm settle` may miss transient races in some environments.
- **Study notes:** Good example of harness idioms (`ts_init_subtest`/`ts_finalize_subtest`) and how logical loop geometry is validated via both `losetup --list` and `lsblk`.

## [sources/base-system/util-linux/tests/ts/losetup/losetup-blkdev](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/losetup/losetup-blkdev)

- **Purpose:** Repeats core losetup mapping tests, but with a block-device backing file instead of a regular file.
- **Important symbols/config:**
  - `ts_scsi_debug_init dev_size_mb=11` provisions temporary SCSI debug block device.
  - `BACKFILE="$TS_DEVICE"` binds tests to that synthetic device.
  - Subtests: `show`, `offset`, `sizelimit`, `section`.
  - `udevadm settle` inserted before detach to stabilize device state.
- **Dependencies:** Same harness and command dependencies as above, plus kernel `scsi_debug` support through harness setup.
- **Integration role:** Confirms parity of losetup behavior across backing types (regular file vs block device), guarding regressions in kernel/userspace interactions.
- **Risks/fragility:**
  - Environment-dependent: fails/skips when `scsi_debug` cannot be initialized.
  - Same empty-`LODEV` continuation pattern can cascade to detach errors.
- **Study notes:** This file isolates backing-media differences while keeping test logic almost identical to `losetup`, useful for differential debugging.

## [sources/base-system/util-linux/tests/ts/losetup/losetup-loop](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/losetup/losetup-loop)

- **Purpose:** Stress-tests `losetup --find --nooverlap` reuse/conflict logic, with emphasis on race windows and overlap detection rules.
- **Important symbols/config:**
  - Uses `ts_scsi_debug_init dev_size_mb=11` + `BACKFILE="$TS_DEVICE"`.
  - Heavy `udevadm settle` separation to handle delayed loop-node teardown.
  - Key subtests:
    - `find-race-condition`: checks immediate reallocation behavior after detach.
    - `find-re-use` / `find-no-re-use`: validates when same mapping should/shouldn’t resolve to same loop device.
    - `find-conflict*`, `find-ok-no-sizelimit`: offset/sizelimit conflict matrix.
    - `plain-conflict`, `plain-readonly`: explicit `--nooverlap` assignment against pre-selected loop device.
  - `TS_PARALLEL` guard skips non-reentrant subtests.
- **Dependencies:** Harness helpers, `losetup`, `lsblk` (checked though not directly used here), `dd`, `grep`, `udevadm`; root + loop + scsi_debug environment.
- **Integration role:** Regression net for nuanced allocation semantics and overlap policy, especially around readonly vs writable mappings and partial-section conflicts.
- **Risks/fragility:**
  - Race-sensitive by design; occasional nondeterminism possible on slow or heavily loaded systems.
  - Some subtests treat non-empty `LODEVR` as success path even where command output is redirected, making diagnosis rely on output diffs.
  - Manual cleanup paths are numerous; an early failure can leave loop devices behind.
- **Study notes:** This is the most behaviorally dense losetup test in the group; best read as a scenario matrix for `--nooverlap` policy decisions.

## [sources/base-system/util-linux/tests/ts/losetup/losetup_functions.sh](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/losetup/losetup_functions.sh)

- **Purpose:** Shared helper to print normalized loop-device geometry for assertions/output baselines.
- **Important symbols/config:**
  - `lo_print(lo)` emits:
    - `OFFSET` from `losetup --list --raw --output OFFSET`
    - `SIZELIMIT` from `losetup --list --raw --output SIZELIMIT`
    - actual block `SIZE` via `lsblk --bytes --raw`
- **Dependencies:** Relies on harness-provided `TS_CMD_LOSETUP` and `TS_CMD_LSBLK`.
- **Integration role:** Centralizes output format used by `losetup` and `losetup-blkdev` tests, reducing duplication and making diffs stable.
- **Risks/fragility:** Minimal validation; assumes passed loop path exists and commands return single-line raw values.
- **Study notes:** Useful pattern for creating deterministic test output from command-line tools with otherwise human-oriented default formatting.

