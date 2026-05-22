# Research: `sources/base-system/btrfs-progs/tests/misc-tests/003-zero-log/test.sh`

## Purpose
This shell test validates behavior of `btrfs rescue zero-log` on a prepared test block device. It is intended to confirm that log-tree metadata fields in the superblock are reset and that the filesystem remains structurally checkable afterward.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: hard prereq gate for required binaries.
- `prepare_test_dev`: allocates/initializes the test device used by test functions.
- `get_log_root(dev)`: reads `log_root` from `btrfs inspect-internal dump-super` output.
- `get_log_root_level(dev)`: reads `log_root_level` from superblock output.
- `test_zero_log()`: core test routine, executed twice with mode labels `standalone` and `internal`.
- `run_check*` helpers: wrapper execution with assertion semantics from the harness.

## Dependencies
- External tools: `mkfs.btrfs`, `btrfs`, `grep`, `awk`, Bash.
- Harness-provided variables/helpers: `TEST_TOP`, `TOP`, `INTERNAL_BIN`, `TEST_DEV`, `SUDO_HELPER`, `_fail`, `run_check`, `run_check_mkfs_test_dev`.
- Input data source for mkfs population: `"$INTERNAL_BIN/Documentation"` directory content.

## Integration Role
- Located under btrfs-progs misc tests, this script participates in regression coverage for rescue-path metadata handling.
- It combines metadata introspection (`inspect-internal dump-super`), repair operation (`rescue zero-log`), and post-operation consistency check (`btrfs check`) to validate operational safety and expected field mutation.

## Risks and Observations
- Likely defect: `log_root_level` is assigned via `get_log_root` instead of `get_log_root_level`:
  - `log_root_level=$(get_log_root "$TEST_DEV")`
  - This can mask failures where `log_root_level` is non-zero but `log_root` is zero.
- Commented limitation exists in-file: `# FIXME: we need an image with existing log_root`, indicating current setup may not exercise non-trivial log-tree states.
- Output parsing depends on exact `dump-super` text keys (`^log_root`, `^log_root_level`), which may be brittle if output format changes.

## Study Notes
- The test currently checks idempotent/safe behavior rather than a strong before/after transition from a known non-zero log root state.
- For deeper validation, a crafted filesystem image with pre-existing log tree metadata would improve scenario realism.
- The dual invocation (`standalone`, `internal`) suggests harness mode coverage, but test logic itself does not branch on mode.
