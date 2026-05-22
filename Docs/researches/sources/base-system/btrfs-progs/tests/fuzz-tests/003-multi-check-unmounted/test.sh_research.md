# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/003-multi-check-unmounted/test.sh

## Purpose
This Bash test driver runs `btrfs check` against every fuzzed filesystem image in the fuzz corpus while varying option sets to expand code-path coverage. It is a negative/robustness-style test harness: failures in `btrfs check` invocations are tolerated so malformed images can still be processed as coverage input.

## Important Symbols And Config
- `source "$TEST_TOP/common"`: imports shared test framework helpers and environment variables.
- `check_prereq btrfs`: guards execution unless required btrfs tooling is available.
- `setup_root_helper`: initializes privilege escalation helper expected by tests that may require elevated operations.
- `check_image()`: local override replacing the default version from `common`; applies six `btrfs check` command variants to one image.
- `run_mayfail`: wrapper that records command execution but does not abort test flow on non-zero exit status.
- `$TOP/btrfs`: explicit binary path from test env, ensuring the build-under-test is used instead of a system binary.
- `check_all_images "$TEST_TOP/fuzz-tests/images"`: enumerates corpus images and invokes `check_image` for each.

## Dependencies
- Runtime shell: Bash.
- Imported framework: `tests/common` (through `$TEST_TOP/common`) for helper functions and env setup.
- Executable: `btrfs` binary at `$TOP/btrfs`.
- Input corpus: directory `$TEST_TOP/fuzz-tests/images`.

## Integration Role
- Belongs to `btrfs-progs` fuzz-tests suite (`tests/fuzz-tests/003-multi-check-unmounted`).
- Extends shared image-loop workflow by redefining `check_image`, letting this case specialize option coverage without reimplementing corpus traversal.
- Contributes to regression detection for `btrfs check` behavior on unmounted, possibly corrupted fuzz images.

## Risks And Edge Cases
- `--repair` and `--force` options are intentionally aggressive; if executed against unintended images due to env/path mistakes, data corruption risk exists.
- Assumes `$TEST_TOP`, `$TOP`, and helper functions are correctly initialized; weak validation in this script means misconfiguration may produce misleading pass/fail signals.
- Uses `run_mayfail` for all invocations, so severe regressions may be under-signaled unless external log/result parsing is strict.

## Study Notes
- Option matrix exercised per image:
  1. `-s 1`
  2. `--force --init-csum-tree`
  3. `--repair --force --init-extent-tree`
  4. `--repair --force --check-data-csum`
  5. `--subvol-extents`
  6. `--repair --force`
- Script exits explicitly with `0`, so harness outcome depends on framework-level result accounting rather than raw command exit codes.
