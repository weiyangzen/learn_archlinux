# Research: sources/base-system/btrfs-progs/tests/misc-tests/016-send-clone-src/test.sh

## Purpose
Regression test for Btrfs `send` clone-source behavior. It generates snapshots and a new send stream, then asserts the generated stream is not larger than a historical reference stream from `multi-clone-src-v4.8.2.stream.xz`.

## Important Symbols/Config
- `source "$TEST_TOP/common"`: imports shared test harness functions and variables.
- Prereq checks: `check_prereq mkfs.btrfs`, `check_prereq btrfs`.
- Environment setup: `setup_root_helper`, `prepare_test_dev`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`.
- Subvolume layout:
  - Creates `subv-parent1` and `subv-parent2`.
  - Writes three 1 MiB files into each parent (`dd if=/dev/zero ... bs=1M count=1`).
  - Creates readonly snapshots `subv-snap1_1..3` and `subv-snap2_1..3`.
- Stream generation under test:
  - `btrfs send -f send-stream.img -c subv-snap1_1 -c subv-snap2_1 subv-snap1_[23] subv-snap2_[23]`
- Comparison logic:
  - `image=$(extract_image ...multi-clone-src-v4.8.2.stream.xz)`
  - `old_stream_size=$(stat --format=%s "$image")`
  - `stream_size=$(stat --format=%s "$here"/send-stream.img)`
  - Fails when `old_stream_size < stream_size`.
- Cleanup: removes temporary files and unmounts test device.

## Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`, `dd`, `stat`, `ls`, `rm`.
- Harness-provided helpers/macros: `run_check`, `_fail`, `_mktemp_local`, `extract_image`, `run_check_umount_test_dev`, and root helper via `$SUDO_HELPER`.
- Requires mounted writable Btrfs test device prepared by harness.

## Integration Role
- Located in Btrfs misc-tests suite (`016-send-clone-src`), acting as a targeted regression guard for send stream clone-source efficiency.
- Uses the adjacent binary fixture as a stable historical baseline.

## Risks
- Size-only assertion may miss semantic regressions where stream is smaller but incorrect.
- Environment sensitivity: differences in tool versions/options could alter stream size and trigger false failures.
- Uses shell glob patterns (`subv-snap1_[23]`, `subv-snap2_[23]`); unexpected naming collisions in dirty test dirs could affect behavior without strict isolation.

## Study Notes
- Test structure intentionally creates two snapshot lineages and two clone sources, stressing multi-clone-source selection in `btrfs send`.
- Failure message (`sending stream size is bigger than old stream`) signals a likely regression in clone matching/dedup effectiveness.
