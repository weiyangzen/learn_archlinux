# Research: sources/base-system/btrfs-progs/tests/misc-tests/050-receive-prop-ro-to-rw/test.sh

## Purpose
This shell test validates Btrfs safety semantics for received snapshots: a received subvolume with `received_uuid` set must not allow a normal `ro` property switch from read-only to read-write, but the switch must succeed when explicitly forced (`property set -f ... ro false`).

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness utilities and environment.
- `setup_root_helper`, `prepare_test_dev`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: fixture setup for privileged test operations on a temporary Btrfs test device.
- `run_check`: wrapper asserting command success.
- `run_mustfail "ro->rw switch and received_uuid not reset" ...`: asserts expected failure of non-forced property change.
- `$SUDO_HELPER`, `$TOP/btrfs`, `$TEST_MNT`: key harness/runtime variables for privilege elevation, btrfs binary under test, and mount root.
- `_mktemp_local send1.stream` / `_mktemp_local send2.stream`: local temp stream files for send/receive pipeline.

## Dependencies
- Internal: btrfs-progs test framework from `tests/common` (through `$TEST_TOP/common`).
- External binaries: `bash`, `dd`, and btrfs CLI subcommands (`subvolume create/snapshot/show`, `send`, `receive`, `property get/set`).
- Requires root-capable helper configured by harness (`$SUDO_HELPER`) and loop/test block device support.

## Integration Role
- Located in `tests/misc-tests`, this is a regression/behavior contract test for received-subvolume property rules.
- Workflow exercised:
1. Create source/destination directories and a source subvolume.
2. Generate data and create two read-only snapshots (`snap1`, `snap2`) with parent relationship for incremental send.
3. Send `snap1`, then send incremental `snap2 -p snap1` streams.
4. Receive both streams into destination.
5. Verify `snap2` state and `ro` property.
6. Confirm non-forced `ro=false` is rejected.
7. Confirm forced `ro=false` succeeds.

## Risks and Edge Cases
- The file creation loops use `"$TEST_MNT/file$1"` and `"$TEST_MNT/file-new$1"` inside `seq` loops; because `$1` is static script arg, each loop repeatedly overwrites the same file rather than producing 10 distinct files. This still mutates filesystem state but may reduce intended churn coverage.
- Test assumes deterministic handling of received UUID protection across kernel/progs versions; behavior changes could cause version-sensitive failures.
- Cleanup only removes `send1.stream` and `send2.stream`; other artifacts rely on harness teardown.

## Study Notes
- This test codifies a critical guardrail: received snapshots are protected from casual rw conversion unless user forces it, preventing accidental divergence from replication lineage.
- The explicit before/after `subvolume show` checks are useful when diagnosing failures tied to `received_uuid` and property transitions.
