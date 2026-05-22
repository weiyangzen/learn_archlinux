# Research: sources/base-system/btrfs-progs/tests/cli-tests/004-send-parent-multi-subvol/test.sh

## Purpose
This CLI test validates `btrfs send` behavior when using one parent snapshot (`-p`) while sending multiple readonly snapshots in a single command (`subv-snap2 subv-snap3`). It is a minimal regression/coverage test for syntax and execution flow of multi-subvolume incremental send.

## Important Symbols and Configuration
- `source "$TEST_TOP/common"`: imports shared test harness functions and environment.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: hard prereq checks for required binaries.
- `setup_root_helper`, `prepare_test_dev`: initialize elevated execution and test block device.
- `run_check_*` wrappers: enforce fail-fast behavior for each operation.
- `TEST_MNT`: mountpoint where subvolumes are created.
- `$TOP/btrfs`: test-target `btrfs` binary path under the project build tree.
- `subv-parent`: mutable source subvolume.
- `subv-snap1`, `subv-snap2`, `subv-snap3`: readonly snapshots representing successive states.
- `stream=$(_mktemp)`: temporary file path for send-stream output.
- Core command under test:
  - `btrfs send -f "$stream" -p subv-snap1 subv-snap2 subv-snap3`

## Dependencies
- Runtime tools: `mkfs.btrfs`, `btrfs`, `dd`, shell utilities (`rm`, `cd`).
- Harness-provided functions/macros from `common`:
  - `_fail`, `run_check`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`, `run_check_umount_test_dev`, `_mktemp`.
- Privilege model: `$SUDO_HELPER` must be configured to run filesystem-modifying operations.

## Integration Role
- Lives in `btrfs-progs` CLI tests and participates as a focused test case for send-stream command-line semantics.
- Uses real filesystem operations (mkfs, mount, subvolume/snapshot, send) on the prepared test device, so it complements unit-style checks with end-to-end behavior.
- Produces and deletes a send stream file, then unmounts the test device to leave harness-managed cleanup state consistent.

## Risks and Edge Cases
- The test confirms command success but does not validate stream contents or replay correctness; semantic regressions in stream data could pass.
- Uses `dd if=/dev/urandom ... count=10` three times; this adds runtime and possible nondeterministic timing pressure in constrained CI.
- Cleanup of `stream` is not trap-guarded; early failures before `rm` may leak a temp file (usually tolerable in harness temp dirs).
- Assumes snapshot lineage is valid for incremental send from `subv-snap1` to later snapshots; changes in send constraints may require additional assertions.

## Study Notes
- Snapshot progression pattern is intentional:
  1. Write random data to parent.
  2. Create readonly snapshot.
  3. Mutate parent again.
- This creates distinct extents for each snapshot and exercises incremental relationship expectations.
- The command shape demonstrates that one parent can be provided while sending multiple targets in one invocation, which is the exact syntax this test documents.
