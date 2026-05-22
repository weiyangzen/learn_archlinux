# Research: sources/base-system/btrfs-progs/tests/misc-tests/008-leaf-crossing-stripes/test.sh

## Purpose
This shell test verifies that `btrfs-convert` does not produce a converted filesystem where B-tree leaves cross stripe boundaries, a metadata-layout issue detectable by `btrfs check` output.

## Important symbols and config
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment (`run_check`, `run_check_stdout`, `_fail`, `TOP`, `IMAGE`, etc.).
- `check_prereq btrfs-convert` and `check_prereq btrfs`: hard-gates test execution on required binaries.
- Size sweep parameters:
  - `SIZE_FROM=514`
  - `SIZE_END=560`
  - `A_PRIME_NUM=17`
- Loop: `for ((size = SIZE_FROM; size <= SIZE_END; size += A_PRIME_NUM))`; tests 514M, 531M, 548M.
- Pipeline check:
  - `run_check_stdout "$TOP/btrfs" check "$IMAGE" 2>&1 | grep -q "crossing stripe boundary"`
  - If matched, `_fail "leaf crossing stripes after btrfs-convert"`.
- Final `exit 0`: intentional because `grep` is expected to return non-zero when no error text is present.

## Dependencies
- Runtime tools: `truncate`, `mkfs.ext4`, `btrfs-convert`, `btrfs`, `grep`, `bash`.
- Test framework dependency: the `common` script at `$TEST_TOP/common` and its helper functions.

## Integration role
- Located under `btrfs-progs/tests/misc-tests`, this is a targeted regression-like test for a known boundary condition in conversion layout.
- It fits into the project’s scripted test harness and likely runs in CI or local test runs through the same helper APIs as sibling tests.
- The size-window comment documents historically problematic ranges and informs why this test probes specific image sizes.

## Risks and limitations
- Narrow coverage: only three tested sizes in one historical failing band.
- Toolchain sensitivity: output-string matching (`"crossing stripe boundary"`) can break if `btrfs check` wording changes.
- Environment assumptions: requires ext4 mkfs and conversion/check binaries in expected paths.
- Comment inconsistency: documented range `929M~917M` appears reversed and may be a typo, reducing confidence in historical notes.

## Study notes
- This test encodes a negative assertion pattern: run operation, inspect diagnostic text, fail only on specific error signature.
- Prime-step iteration (`+17`) is likely chosen to sample offsets without brute-force scanning all MB sizes.
- For deeper analysis, compare with adjacent misc tests for shared conventions around size sweeps and diagnostic-grep assertions.
