# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/022-qgroup-rescan-halfway/test.sh`

## Purpose
- Implements fsck test case 022 to verify `btrfs check` handling for a filesystem image with qgroup rescan in progress.
- Specifically asserts that checker output should **not** match a qgroup count mismatch signature for this test image.

## Important symbols/config
- `source "$TEST_TOP/common"`: imports shared test framework helpers/variables.
- `check_prereq btrfs`: gates execution on required binary availability.
- `check_image()`: per-image assertion function expected by `check_all_images`.
- `run_check_stdout "$TOP/btrfs" check "$image"`: executes `btrfs check` and captures output.
- `grep -q "Counts for qgroup id"`: sentinel pattern representing undesired detection path.
- `_fail "Btrfs check doesn't detect rescan correctly"`: explicit failure hook.
- `check_all_images`: framework iterator that applies `check_image` to available fixture images.

## Dependencies
- External framework env from `common` (`TEST_TOP`, `TOP`, helper functions, failure/reporting behavior).
- Btrfs userspace checker binary at `$TOP/btrfs`.
- Fixture file(s) colocated in test directory, notably `qgroup_rescan_halfway.raw.xz`.
- Standard shell/UNIX tooling: `bash`, `grep`, redirection/pipeline semantics.

## Integration role
- Plug-in test script in btrfs-progs fsck test suite.
- Provides a regression guard against incorrect qgroup-rescan diagnostics by matching checker textual output.
- Relies on naming/layout conventions so harness auto-discovers and executes test with local images.

## Risks
- Pattern-based assertion is brittle to output text changes (localization/wording/refactors).
- Current logic treats any match of `Counts for qgroup id` as failure; ambiguous phrasing changes can invert intent.
- Exit-code-driven control via `$?` after pipeline is correct but less explicit than direct conditional pipeline usage.

## Study notes
- Candidate hardening: use stable machine-readable diagnostics if `btrfs check` exposes them, reducing text fragility.
- Cross-check neighboring fsck tests for expected style consistency (negative grep assertions, failure messages, helper usage).
