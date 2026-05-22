# Research: sources/base-system/btrfs-progs/tests/cli-tests/022-fi-du-suffixes/test.sh

## Purpose
This CLI test validates that `btrfs filesystem df` accepts and successfully runs with all supported size/suffix display flags and flag combinations (raw bytes, human-readable, IEC/SI, and fixed unit suffixes).

## Important Symbols and Config
- `source "$TEST_TOP/common"`: Imports the btrfs-progs CLI test harness helpers and environment.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: Hard preconditions for test execution.
- `setup_root_helper`, `prepare_test_dev`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: Standard test-device lifecycle setup.
- `run_check`: Wrapper that executes a command and fails test on non-zero exit.
- `$SUDO_HELPER`: Elevation wrapper used for writes and subvolume operations.
- `$TEST_MNT`: Mounted test filesystem path.
- `$TOP/btrfs`: Binary-under-test path (ensures testing built artifact, not system binary).

## Dependencies
- Shell test harness from `tests/common` (via `$TEST_TOP/common`).
- Functional btrfs userspace tooling: `mkfs.btrfs`, `btrfs`.
- A loop/block test device prepared by harness helpers.
- Core utilities: `dd` for deterministic data creation.

## Integration Role
- Located under `tests/cli-tests`, this script is part of argument/format compatibility checks for btrfs CLI UX.
- It builds representative filesystem state (regular files, subvolume, snapshot) before running many `filesystem df` invocations.
- It acts as a regression guard for option parsing and command success across aliases:
  - Output format flags: `-b`, `--raw`, `-h`, `--human-readable`, `-H`, `--iec`, `--si`
  - Unit flags: `-k/-m/-g/-t` and long forms `--kbytes/--mbytes/--gbytes/--tbytes`
  - Combined mode+unit pairs for both `--iec` and `--si`

## Risks and Gaps
- The test checks command success only; it does not assert output content/units numerically.
- No negative/conflict case coverage (for invalid combinations or malformed flags).
- Minor naming mismatch in directory (`fi-du` vs command `filesystem df`) can hinder quick discovery.
- Data volume is small and fixed (10 MiB files), which may miss edge behaviors at large scales.

## Study Notes
- Test data topology intentionally includes shared extents/snapshot context (`subv1` + `snap1`), useful for realistic `df` internals.
- Good candidate for enhancement: add output pattern assertions per suffix mode to verify semantic correctness, not just exit status.
- Sequence ends with `run_check_umount_test_dev`, confirming clean teardown expected by surrounding suite.
