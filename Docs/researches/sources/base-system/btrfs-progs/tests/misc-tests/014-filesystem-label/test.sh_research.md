# Research: `sources/base-system/btrfs-progs/tests/misc-tests/014-filesystem-label/test.sh`

## Purpose
This shell test validates Btrfs filesystem label behavior through the `btrfs filesystem label` CLI, covering readback, empty/short label writes, max-length handling, and expected failure beyond limits.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: Imports the shared test harness and helpers.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: Ensures required binaries are present before running.
- `setup_root_helper`: Configures privileged execution via `$SUDO_HELPER`.
- `prepare_test_dev`, `run_check_mkfs_test_dev -L BTRFS-TEST-LABEL`, `run_check_mount_test_dev`: Provision and mount a throwaway test filesystem initialized with a label.
- `run_check $SUDO_HELPER chmod a+rw "$TEST_MNT"`: Opens mountpoint permissions for test operations.
- `"$TOP/btrfs" filesystem label "$TEST_MNT" [label]`: Core command under test (query and set modes).
- `longlabel`: Constructed as a 255-byte string (25 full `0123456789` blocks + `01234`) to hit the max allowed boundary.
- `run_mustfail ... "$longlabel"5`: Asserts 256-byte label rejection.
- `run_mustfail ... "$longlabel$longlabel"`: Asserts oversized (2*255) label rejection.
- `run_check_umount_test_dev`: Cleanup via unmount.

## Dependencies
- Test harness variables/functions from `tests/common` (via `$TEST_TOP/common`).
- External tools: `mkfs.btrfs`, `btrfs` userspace CLI, privilege helper (`sudo`-style flow).
- Mounted block test device supplied by harness (`prepare_test_dev`).

## Integration Role
- Located in btrfs-progs misc-tests, this script acts as a boundary/negative test for label length validation and basic label mutation semantics.
- It complements CLI coverage by verifying both successful and rejected paths around the max label size constraint.

## Risks / Fragility
- The test assumes label limit semantics remain 255 bytes; if upstream constraints change, failures may be false positives.
- It checks command success/failure but not exact label text output content after each set; subtle encoding/output regressions may escape.
- Runtime depends on root-helper setup and loop/device environment; CI/container privilege differences can cause environmental flakes.

## Study Notes
- The sequence `query -> set -> query` is repeated to ensure command remains usable after failure cases.
- Empty-label case is explicitly tested using `''`, indicating label clear/reset behavior should be accepted.
- `cd "$TEST_MNT"` is mostly contextual; command still addresses `$TEST_MNT` explicitly.
