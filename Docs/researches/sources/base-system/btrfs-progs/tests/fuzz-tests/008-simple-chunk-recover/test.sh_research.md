# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/008-simple-chunk-recover/test.sh

## Purpose
This test harness validates `btrfs rescue chunk-recover` behavior against all prepared fuzz-test images. It performs recovery attempts on temporary image copies so original corpus files remain unchanged.

## Important Symbols and Config
- `source "$TEST_TOP/common" || exit`: imports shared test framework helpers and environment.
- `check_prereq btrfs`: skips/fails early unless `btrfs` tooling is available.
- `setup_root_helper`: prepares privileged execution path used by helper wrappers.
- Local function override `check_image()`: replaces the common implementation for this specific test case.
- `run_check cp "$image" "$image".scratch`: deterministic pre-step to isolate mutations.
- `run_mayfail "$TOP/btrfs" rescue chunk-recover -y -v "$image".scratch`: core operation under test; non-zero exit is tolerated.
- `check_all_images "$TEST_TOP/fuzz-tests/images"`: drives the test over the full image set.

## Dependencies
- Shared shell helpers from `tests/common` (via `$TEST_TOP/common`).
- Runtime variables from harness (`$TEST_TOP`, `$TOP`).
- External binary: `btrfs` (`$TOP/btrfs` path for tested binary, plus prerequisite probe).
- Shell utilities: `cp`, `rm`.

## Integration Role
- Lives under fuzz-tests as scenario `008-simple-chunk-recover`.
- Integrates into the broader test runner through standardized helper calls (`check_all_images`, `run_check`, `run_mayfail`).
- Provides a targeted per-image execution pattern for rescue-path robustness checks.

## Risks
- `run_mayfail` masks command failures by design; regressions may be under-signaled unless logs are actively inspected.
- Relies on framework variables (`$TEST_TOP`, `$TOP`) being correctly set; direct standalone invocation is fragile.
- Cleanup uses unconditional `rm` on `*.scratch`; naming collisions are unlikely but possible if input naming conventions change.

## Study Notes
- The main customization is the overridden `check_image()` that adds safe copy-and-recover semantics.
- `-y -v` indicates non-interactive verbose recovery attempts, suitable for CI fuzz corpus sweeps.
- Script is intentionally short and delegates most behavior to common test infrastructure.
