# Research: `sources/base-system/btrfs-progs/tests/misc-tests/018-recv-end-of-stream/test.sh`

## Purpose
This shell test validates `btrfs receive` end-of-stream handling by replaying valid send streams in multiple shapes (full/incremental, empty/non-empty payload) and ensuring successful completion with default options and with `-e` (`--max-errors`) passed through to receive.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports the btrfs test harness (device prep, mount helpers, assertion wrappers).
- Prerequisite gates:
  - `check_prereq mkfs.btrfs`
  - `check_prereq btrfs`
- Environment/setup helpers:
  - `setup_root_helper`, `prepare_test_dev`
  - `run_check_mkfs_test_dev`, `run_check_mount_test_dev`, `run_check_umount_test_dev`
- Local state:
  - `here=\`pwd\``: base directory used for temporary stream file placement.
- Test functions:
  - `test_full_empty_stream`
  - `test_full_simple_stream`
  - `test_incr_empty_stream`
  - `test_incr_simple_stream`
- Stream artifacts:
  - Full streams: `stream-full-empty.stream`, `stream-full-simple.stream`
  - Incremental streams: `stream-incr-empty.stream`, `stream-incr-simple.stream`
- Optional receive mode:
  - `extra_opt=-e`, then reruns all four tests with that extra argument.

## Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`, `dd`, `rm`.
- Harness-provided variables/helpers: `TEST_TOP`, `TEST_MNT`, `TOP`, `SUDO_HELPER`, `_mktemp_local`, `_fail`, `run_check*` wrappers.
- Requires privileged operations (format/mount/subvolume create/send/receive), mediated by `SUDO_HELPER`.

## Integration Role
- Located under `btrfs-progs/tests/misc-tests`, this is a behavioral regression test focused on stream termination and receive robustness.
- Pattern:
  1. Create source subvolume/snapshots.
  2. Emit send stream(s) to local files.
  3. Reformat/remount test device.
  4. Replay with `btrfs receive -v -f <stream> <mount>`.
  5. Repeat across full and incremental stream types.
- Incremental paths specifically validate parent-snapshot receive sequencing by applying full stream first, then incremental stream.

## Risks and Edge Cases
- Comment-to-behavior mismatch: header mentions testing missing instructions/header presence, but current implementation only exercises successful full streams and does not truncate/corrupt streams.
- Assumes stable mount/unmount and device reset helpers; failures there can mask receive-specific regressions.
- Uses fixed stream filenames in the current directory; concurrent execution in same path could collide despite `_mktemp_local` usage pattern.
- `dd` with `/dev/urandom` introduces data churn (good for incremental delta realism) but adds runtime and entropy-device dependency.

## Study Notes
- Function signatures accept `"$@"` and forward it directly to `btrfs receive`, enabling option matrix reuse without duplicating test logic.
- The four base cases cover:
  - full + empty content
  - full + simple file content
  - incremental + empty snapshots
  - incremental + modified file content
- Final block executes all four cases twice: once default, once with `-e`, expanding coverage for receive error-accounting behavior without altering stream generation.
