# Research: sources/base-system/btrfs-progs/tests/misc-tests/033-filename-length-limit/test.sh

## Purpose
This test validates Btrfs subvolume and snapshot name-length boundaries. It verifies that 255-byte names are accepted and that over-limit names (256 bytes and 510 bytes) are rejected.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- Prereq gates: `check_prereq mkfs.btrfs`, `check_prereq btrfs`.
- Environment setup helpers:
- `setup_root_helper`
- `prepare_test_dev`
- `run_check_mkfs_test_dev`
- `run_check_mount_test_dev`
- `run_check $SUDO_HELPER chmod a+rw "$TEST_MNT"`
- `longname`: manually assembled decimal string intended to be exactly 255 characters.
- Assertion helpers:
- `run_check`: command must succeed.
- `run_mustfail`: command must fail with explicit failure message if it succeeds.

## Dependencies
- Btrfs test framework via `$TEST_TOP/common`.
- External tools/binaries:
- `mkfs.btrfs`
- `btrfs` CLI at `$TOP/btrfs`
- Privilege elevation via `$SUDO_HELPER`.
- Mounted test filesystem at `$TEST_MNT`.

## Integration Role
- Located in `tests/misc-tests`, this script acts as a boundary-regression guard for filename handling in subvolume-related operations.
- It checks both creation paths:
- `btrfs subvolume create <name>`
- `btrfs subvolume snapshot <src> <dest>`
- The test complements generic filename/path validation by targeting Btrfs subvolume object names specifically.

## Risks and Edge Cases
- Length semantics are byte-based; current test data is ASCII-only, so byte/character counts align. Multibyte UTF-8 boundary behavior is not covered.
- It assumes the constructed `longname` is exactly 255 bytes; manual literal assembly could drift if edited.
- Error matching is behavioral only (success/failure), not message-specific, so diagnostics regression detail is limited.
- Test relies on harness permissions and mount state; failures may be environmental if setup helpers break.

## Study Notes
- Flow:
1. Initialize harness and test device.
2. Create subvolumes with valid/invalid name lengths.
3. Create snapshot directory and repeat valid/invalid length checks for snapshot target names.
4. Unmount test device.
- Expected contract enforced:
- `len(name)==255`: success
- `len(name)>=256`: failure
- This file is a good reference for how Btrfs tests encode exact boundary checks using `run_check`/`run_mustfail` patterns.
