# Research: sources/base-system/btrfs-progs/tests/misc-tests/058-replace-start-enqueue/test.sh

## Purpose
This test validates btrfs replace queueing behavior: when one `btrfs replace start` is active, a second replace started with `--enqueue` should wait and then execute rather than fail or race.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports shared btrfs test harness helpers and environment.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: gates execution on required binaries.
- `setup_root_helper`, `setup_loopdevs 6`, `prepare_loopdevs`: provisions privileged test context and six loop devices.
- Device bindings:
- `TEST_DEV=${loopdevs[1]}`: mount target device.
- `REPLACE1=${loopdevs[6]}`, `REPLACE2=${loopdevs[5]}`: two spare devices for replacement.
- Filesystem layout:
- `mkfs.btrfs -d raid0 -m raid0 "${loopdevs[@]}"`: striped data/metadata profile to ensure multi-device utilization.
- Workload generation:
- loop `seq 16` writes 16 files x 128 MiB (`dd if=/dev/zero ... bs=1M count=128`) to create meaningful used space.
- Replace sequence under test:
- `btrfs replace start 2 "$REPLACE1" "$TEST_MNT"`
- `btrfs replace start --enqueue 3 "$REPLACE2" "$TEST_MNT"`
- Status/consistency checks:
- `btrfs replace status`, `btrfs filesystem sync`, `btrfs filesystem usage -T`.

## Dependencies
- Internal test framework from `tests/common` (via `$TEST_TOP/common`) providing `run_check*`, mount helpers, and loop-device lifecycle.
- External tools: `mkfs.btrfs`, `btrfs`, `dd`, `seq`, and privilege helper via `$SUDO_HELPER`.
- Linux loop device support and permissions for mount/device operations.

## Integration Role
- Lives in btrfs-progs misc test suite as a regression/behavioral check for replace job scheduling semantics.
- Exercises end-to-end control-plane flow: device pool setup, device removal, high-usage payload, sequential replace operations, and teardown.
- Complements replace-related tests by covering enqueued start behavior instead of only immediate start/fail paths.

## Risks and Edge Cases
- Timing sensitivity: replace duration depends on host IO performance; very fast environments could reduce practical queue wait visibility.
- Device index assumptions (`2`, `3` in replace commands) are tied to expected post-removal numbering; harness changes could invalidate expectations.
- Capacity/performance pressure: ~2 GiB test write workload may be heavy on constrained CI environments.
- Relies on successful device remove before replace; failures there shift the meaning of later assertions.

## Study Notes
- Script uses `run_check` consistently, so any non-zero command exit should fail the test immediately.
- `filesystem sync` before first replace explicitly avoids unwritten-IO blocking, isolating queueing behavior as the primary variable.
- Final `replace status` plus sync/usage checks provide lightweight postcondition verification without deep data integrity reads.
- File metadata: 1445 bytes; ASCII Bourne-Again shell script.
