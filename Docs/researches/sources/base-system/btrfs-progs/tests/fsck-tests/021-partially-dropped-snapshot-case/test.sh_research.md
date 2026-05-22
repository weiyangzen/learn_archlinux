# Research: sources/base-system/btrfs-progs/tests/fsck-tests/021-partially-dropped-snapshot-case/test.sh

## Purpose
Case-specific fsck regression test that checks whether `btrfs check` can process a partially dropped snapshot image without emitting a known allocation-tree/chunk-allocation error.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports shared test harness functions and environment.
- `check_prereq btrfs`: enforces availability of `btrfs` binary before execution.
- `check_image()`: local override used by `check_all_images` loop.
- `run_check_stdout "$TOP/btrfs" check "$image"`: executes checker and captures output.
- `grep -q "Errors found in extent allocation tree or chunk allocation"`: sentinel error text.
- `_fail "unexpected error occurred when checking $img"`: failure path (note variable typo uses `$img` instead of `$image`).
- `check_all_images`: auto-discovers and executes against all `*.img` fixtures in the case directory.

## Dependencies
- `tests/common` for lifecycle and helpers (`check_prereq`, `run_check_stdout`, `_fail`, `check_all_images`, image extraction/cleanup behavior).
- `$TOP/btrfs` compiled test binary path from harness environment.
- Image fixtures co-located in directory (here: `dropped-snapshot.img`).

## Integration Role
- Participates in `tests/fsck-tests.sh` orchestration as one numbered case under `fsck-tests/`.
- Uses the standard image-driven pattern: directory scan -> `check_image` callback per fixture.
- Acts as negative assertion test: fails only if the targeted error signature appears.

## Risks
- Diagnostic-string coupling: any output wording change can invalidate result semantics.
- `_fail` message references undefined `$img`, reducing failure-message clarity.
- `grep` checks only one error phrase; other regressions may pass undetected.
- Comment typo (`check ing`) suggests low editorial rigor but not runtime impact.

## Study Notes
- This script intentionally expects successful check behavior on a previously problematic metadata shape.
- Harness-side `check_all_images` removes extracted/restored temp image after callback; local `rm -f "$image"` in fail path is defensive redundancy.
- To harden, consider matching structured exit behavior plus broader warning classes, not only one phrase.
