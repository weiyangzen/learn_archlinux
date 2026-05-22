# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/009-simple-zero-log/test.sh

## Purpose
This script defines fuzz-test case `009-simple-zero-log` for `btrfs-progs`. It verifies that the `btrfs rescue zero-log` command can be executed across the shared fuzz image corpus without causing hard test failure when the command itself returns an error.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers and default behaviors.
- `check_prereq btrfs`: requires the `btrfs` tool to be available before running.
- `setup_root_helper`: prepares privilege escalation/helper path used by the harness for operations that may require elevated permissions.
- `check_image()`: local override of harness behavior for per-image checking.
- `run_check cp "$image" "$image".scratch`: copies each fuzz image to an isolated scratch file.
- `run_mayfail "$TOP/btrfs" rescue zero-log "$image".scratch`: runs the target operation while tolerating non-zero exit status.
- `check_all_images "$TEST_TOP/fuzz-tests/images"`: iterates the full shared image set.

## Dependencies
- Test harness file: `tests/common` (via `$TEST_TOP/common`) for `run_check`, `run_mayfail`, `setup_root_helper`, and image iteration utilities.
- Built executable path expected at `$TOP/btrfs`.
- Input corpus directory: `tests/fuzz-tests/images`.
- Shell runtime: `bash`.

## Integration Role
Within `tests/fuzz-tests`, this case is one of a numbered suite (`001`..`010`) that runs specific `btrfs` subcommands against the same corpus. Case `009` focuses specifically on log-zeroing recovery behavior and follows the suite pattern of isolated scratch-copy execution per image.

## Risks / Observations
- Uses `run_mayfail`, so command-level failures are accepted; this can hide behavioral regressions unless additional output/assertion checks exist elsewhere.
- Deletes scratch copy unconditionally; if cleanup fails unexpectedly, residual files could affect later manual runs.
- No explicit validation of post-command filesystem state; scope is limited to command invocability/stability.

## Study Notes
- The explicit `check_image` override indicates the harness provides a default image check path, but this test needs custom semantics (`rescue zero-log` and permissive exit handling).
- The copy-then-run pattern protects the source fuzz corpus from mutation, which is essential for reproducible fuzz regression testing.
