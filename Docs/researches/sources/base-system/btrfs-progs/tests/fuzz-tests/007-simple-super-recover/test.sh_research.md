# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/007-simple-super-recover/test.sh

## Purpose
This test wrapper validates `btrfs rescue super-recover` behavior against fuzz-test images without mutating original inputs. It hooks into the shared fuzz test harness and runs recovery on copied scratch images.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports shared test helpers and environment.
- `check_prereq btrfs`: requires the `btrfs` userspace tool before running.
- `setup_root_helper`: prepares privilege escalation support expected by filesystem tests.
- Local override `check_image()`: replaces the default image-check function from `common`.
- `run_check cp "$image" "$image".scratch`: copies each input image to a disposable scratch file.
- `run_mayfail $TOP/btrfs rescue super-recover -y -v "$image".scratch`: executes recovery in verbose, auto-confirm mode; failures are tolerated by harness helper.
- `check_all_images "$TEST_TOP/fuzz-tests/images"`: iterates through fuzz corpus images.

## Dependencies
- Bash runtime.
- Harness variables/functions from `tests/common` via `$TEST_TOP/common`.
- `btrfs` binary referenced as `$TOP/btrfs`.
- Fuzz image corpus at `$TEST_TOP/fuzz-tests/images`.
- Standard utilities: `cp`, `rm`.

## Integration Role
- Participates in `btrfs-progs` fuzz-test suite as case `007-simple-super-recover`.
- Extends common harness behavior by customizing how each test image is processed.
- Ensures per-image isolation by working on `.scratch` copies, reducing cross-test contamination and preserving corpus artifacts.

## Risks and Edge Cases
- Scratch file naming is deterministic (`<image>.scratch`); parallel execution on same corpus path can collide.
- `run_mayfail` masks command failure as non-fatal; regressions may be under-signaled unless logs are reviewed.
- If cleanup is interrupted, stale `.scratch` files can accumulate.
- Relies on environment correctness (`$TEST_TOP`, `$TOP`) from harness; direct standalone execution is fragile.

## Study Notes
- This script is intentionally minimal and delegates most logic to shared harness functions.
- Key behavior change is overriding `check_image()` to run `super-recover` specifically.
- `-y` implies non-interactive repair attempts, suitable for automation but worth auditing for destructive side effects in future test expansions.
