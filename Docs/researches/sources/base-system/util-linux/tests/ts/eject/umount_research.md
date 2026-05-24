# Research: sources/base-system/util-linux/tests/ts/eject/umount

Source group: `group-009416-e0a299bf2186`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/eject/umount`

### Purpose
Shell test script for util-linux `eject` behavior when unmounting/ejecting SCSI debug devices in multiple states (raw disk, mounted disk, partitioned disk, mounted partitions, partition path input). It validates that `eject --force` succeeds and handles mounted filesystems/partitions.

### Important Symbols / Configuration
- `TS_TOPDIR`, `TS_DESC="umount"`: test-suite metadata/bootstrap.
- Harness setup:
  - `. "$TS_TOPDIR"/functions.sh`
  - `ts_init`, `ts_finalize`
  - `ts_init_subtest` / `ts_finalize_subtest`
- Environment/guard checks:
  - `ts_skip_nonroot`
  - `ts_check_test_command` for `fdisk`, `eject`, `kill`, `mount`
  - `ts_check_prog "mkfs.ext2"`
- Kernel-version gate:
  - skips for `3.19 <= kernel < 4.4` due to known `scsi_debug` eject issue.
- Device lifecycle helpers:
  - `init_device`: `ts_scsi_debug_init dev_size_mb=100` (sets global `TS_DEVICE`)
  - `deinit_device`: `ts_scsi_debug_rmmod`
  - `init_partitions <dev>`: creates DOS label + 2 partitions via `fdisk`, formats ext2.
- Sanitizer workaround:
  - when not using system commands, computes `ASAN_RT_PATH` via `ts_get_asan_rt_path "$TS_CMD_KILL"` and prepends to `LD_PRELOAD` because `eject` `execl()`s uninstrumented `/bin/umount`.

### Dependencies
- Test harness functions from `tests/ts/functions.sh` (assumed).
- External tools: `fdisk`, `eject`, `kill`, `mount`, `mkfs.ext2`, `udevadm`, `sort`, `uname`.
- Kernel/module support: `scsi_debug` utilities (`ts_scsi_debug_init`, `ts_scsi_debug_rmmod` wrappers).
- Root privileges required.

### Integration Role
- Part of util-linux TS suite under `tests/ts/eject`.
- Exercises integration path between `eject` and unmount behavior, including partition-vs-disk argument handling.
- Helps catch regressions in command interaction with mounted filesystems and runtime instrumentation edge cases (ASan preload path).

### Risks / Fragility
- Strong environment coupling: root, kernel module availability, udev behavior/timing.
- Version-specific skip logic may become stale if kernel behavior changes again.
- Uses fixed partition layout and ext2; may miss filesystem-specific unmount/eject nuances.
- Relies on successful cleanup (`deinit_device`) after each subtest; failures could leak test state.

### Study Notes
- The script is intentionally focused on success-path validation (`&& ts_log "Success"`), not negative assertions.
- `--force` is mandatory here because `scsi_debug` devices are not removable.
- The ASan `LD_PRELOAD` block is a notable test-infra detail: it addresses mixed instrumented/uninstrumented binary chains rather than functional `eject` logic itself.

