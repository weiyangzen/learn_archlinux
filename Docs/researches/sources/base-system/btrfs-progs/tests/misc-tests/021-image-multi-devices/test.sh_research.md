# Research: sources/base-system/btrfs-progs/tests/misc-tests/021-image-multi-devices/test.sh

## Purpose
This shell test validates that `btrfs-image` can capture a multi-device Btrfs filesystem (created on two loop devices) and restore it onto a single device while preserving file content integrity.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports shared btrfs-progs test harness utilities and environment.
- Prereq gates:
  - `check_prereq btrfs-image`
  - `check_prereq mkfs.btrfs`
  - `check_prereq btrfs`
- Privilege setup:
  - `setup_root_helper`
- Loop device orchestration:
  - `setup_loopdevs 3`, `prepare_loopdevs`, `cleanup_loopdevs`
  - Uses `loop1`, `loop2` as source FS devices, `loop3` as restore target.
- Filesystem/image operations:
  - Create FS: `mkfs.btrfs -f "$loop1" "$loop2"`
  - Capture image: `btrfs-image "$loop1" "$IMAGE"`
  - Wipe originals: `wipefs -a`
  - Restore image: `btrfs-image -r "$IMAGE" "$loop3"`
  - Validate recovered FS: `btrfs check "$loop3"`
- Integrity assertion:
  - Computes `orig_md5` and `new_md5` from `stat "$TEST_MNT/foobar" | md5sum` and compares.

## Dependencies
- External tools: `mkfs.btrfs`, `btrfs-image`, `btrfs`, `mount`, `umount`, `dd`, `wipefs`, `stat`, `md5sum`, `cut`.
- Test framework dependencies from `common`: `run_check`, `run_check_stdout`, `cond_wait_for_loopdevs`, `_fail`, and env vars like `TOP`, `TEST_MNT`, `IMAGE`, `SUDO_HELPER`, `TEST_TOP`.

## Integration Role
- Located in misc tests (`021-image-multi-devices`), it acts as a regression/behavior test for cross-profile image restore behavior.
- Confirms an important interoperability path: converting a multi-device source filesystem image into a mountable single-device restored filesystem.

## Risks and Caveats
- Content check uses `stat` output digest, not file bytes directly (`cat`/`cmp`); metadata formatting differences could affect robustness across environments.
- Uses `btrfs check` directly on restored loop device, which can be slower or flaky on constrained CI environments.
- Depends on loop-device timing (`cond_wait_for_loopdevs`); device setup race issues can still surface under heavy system load.

## Study Notes
- Test flow is linear and easy to reuse as a template for future image/restore scenarios.
- The sequence `mkfs (multi-dev) -> image -> wipe -> restore(single-dev) -> check -> content compare` is the core behavior contract being enforced.
- File metadata:
  - Path: `sources/base-system/btrfs-progs/tests/misc-tests/021-image-multi-devices/test.sh`
  - Size: `1565` bytes
  - Type: `Bourne-Again shell script text executable, ASCII text`
