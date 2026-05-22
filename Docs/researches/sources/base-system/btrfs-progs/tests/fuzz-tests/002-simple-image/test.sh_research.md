# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/002-simple-image/test.sh

## Purpose
This shell test validates `btrfs-image` behavior against a corpus of fuzzed filesystem images. It wraps execution so each input image is processed with a fresh output target file and failures are tolerated/logged by the test harness.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports shared test harness functions and environment.
- `check_prereq btrfs-image`: gates execution if the binary is unavailable.
- `setup_root_helper`: configures elevated execution helper expected by the harness.
- `check_image()`: locally overrides harness-provided function.
  - `truncate -s0 target`: resets output file before and after invocation.
  - `run_mayfail "$TOP/btrfs-image" "$1" target`: runs command for one fuzzed image; non-zero exits are allowed.
- `check_all_images "$TEST_TOP/fuzz-tests/images"`: iterates the corpus directory and invokes `check_image` per file.
- `rm -- target`: final cleanup of generated artifact.

## Dependencies
- Runtime shell: `bash`.
- External command: `truncate`, `rm`, and the `btrfs-image` binary.
- Harness contract from `tests/common` via `$TEST_TOP/common`: `check_prereq`, `setup_root_helper`, `run_mayfail`, `check_all_images`, and environment vars (`TEST_TOP`, `TOP`).

## Integration Role
This file is a focused fuzz-regression test entry in the btrfs-progs test suite (`tests/fuzz-tests/002-simple-image`). It relies on shared harness orchestration and supplies per-image execution logic for the fuzz image corpus.

## Risks and Edge Cases
- Relative output path (`target`) assumes writable current working directory from harness.
- Behavior depends on semantics of harness `run_mayfail` and `check_all_images`; changes there can alter pass/fail interpretation.
- Single fixed output filename may be problematic under unintended parallel execution in same working dir.
- If cleanup fails, stale `target` could affect manual debugging sessions (though pre-run truncate mitigates carryover).

## Study Notes
- The explicit override of `check_image` indicates this test customizes only per-input command execution while reusing harness traversal.
- Double truncate pattern suggests intent to avoid target growth/carryover and keep each fuzz case independent.
