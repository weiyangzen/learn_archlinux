# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/018-leaf-crossing-stripes/test.sh`

## Purpose
Defines fsck regression test `018-leaf-crossing-stripes`: verifies `btrfs check` reports an error message containing `crossing stripe boundary` for the provided crafted image.

## Important Symbols / Config
- Shebang: `#!/bin/bash`
- `source "$TEST_TOP/common" || exit`: imports shared test helpers and aborts if unavailable.
- `check_prereq btrfs`: gates test execution on `btrfs` prerequisite.
- `image=$(extract_image "./default_case.raw.xz")`: extracts fixture image to temporary path.
- `run_check_stdout "$TOP/btrfs" check "$image" 2>&1 | grep -q "crossing stripe boundary"`: executes check and asserts output substring.
- `_fail "no expected error message in the output"`: explicit failure path when grep misses expected diagnostic.
- `rm -f "$image"`: cleanup of extracted image.

## Dependencies
- Framework variables/functions from `$TEST_TOP/common`:
  - `check_prereq`, `extract_image`, `run_check_stdout`, `_fail`
  - environment variables like `$TOP`, `$TEST_TOP`
- Local binary fixture: `default_case.raw.xz`
- External command: `grep`
- Tested executable: `$TOP/btrfs`

## Integration Role
This script is an assertion wrapper in btrfs-progs fsck test suite. It converts a crafted on-disk corruption scenario into a stable CI signal by checking for specific validator diagnostics.

## Risks
- String-match fragility: exact diagnostic wording changes in `btrfs check` can fail test without semantic regression.
- Helper contract reliance: behavior depends on shell helpers in `$TEST_TOP/common`; helper changes can alter execution semantics.
- Limited assertion depth: only verifies presence of one message, not full error classification or exit-code matrix.

## Study Notes
- Test is intentionally narrow and fast in logic; heavy lifting is in fixture design.
- Redirecting `2>&1` before grep ensures both stdout/stderr diagnostic streams are considered.
- Cleanup is explicit and unconditional after assertion pipeline.
