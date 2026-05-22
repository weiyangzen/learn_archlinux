# Research: sources/base-system/btrfs-progs/tests/fsck-tests/019-non-skinny-false-alert/test.sh

## Purpose
Regression test script ensuring `btrfs check` no longer emits false `type mismatch with chunk` errors for a specific non-skinny metadata image.

## Important Symbols / Logic
- `source "$TEST_TOP/common" || exit`: imports shared test harness utilities and aborts if unavailable.
- `check_prereq btrfs`: gates execution on `btrfs` tool availability.
- `image=$(extract_image "./default_case.img.xz")`: decompresses fixture to a temporary image path.
- `run_check_stdout "$TOP/btrfs" check "$image" 2>&1 | grep -q "type mismatch with chunk" && _fail ...`: runs check, scans combined output for forbidden diagnostic, and fails test if found.
- `rm -f "$image"`: cleanup of extracted temporary image.

## Dependencies
- Harness environment variables/functions from `tests/common` (at least `check_prereq`, `extract_image`, `run_check_stdout`, `_fail`, plus `TEST_TOP` and `TOP`).
- External command dependencies: `btrfs` binary under `$TOP/btrfs`, `grep`, shell pipeline semantics.
- Fixture dependency: sibling `default_case.img.xz`.

## Integration Role
- Part of `btrfs-progs` fsck test suite (`fsck-tests/019-*`), focused on preventing a known false-positive regression in extent/chunk type validation.
- Negative assertion style: test succeeds when problematic substring is absent from checker output.

## Risks
- String-match coupling: diagnostic wording changes can cause false negatives/positives without semantic behavior change.
- Cleanup robustness: `rm -f` runs only after pipeline completes; abrupt shell termination may leave temp files.
- Assumes harness wrappers provide stable stdout/stderr behavior for grep matching.

## Study Notes
- Script header comments document representative historical bad output lines and context for the bug.
- This is a targeted regression test, useful as a minimal repro when bisecting `btrfs check` changes in extent/chunk validation logic.
