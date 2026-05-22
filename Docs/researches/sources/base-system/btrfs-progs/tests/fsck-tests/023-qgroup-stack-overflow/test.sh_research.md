# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/023-qgroup-stack-overflow/test.sh`

## Purpose
Defines fsck regression test execution for qgroup stack-overflow scenario, verifying that `btrfs check` can process the provided image without recursive overflow failures.

## Important Symbols / Config
- Shebang: `#!/bin/bash` (Bash test harness script).
- Harness import: `source "$TEST_TOP/common" || exit`.
- Prerequisite gate: `check_prereq btrfs`.
- Local function: `check_image() { run_check "$TOP/btrfs" check "$1"; }`.
- Dispatcher: `check_all_images` (framework helper to run `check_image` across fixture images).
- Inline rationale comments document root cause and reference fix topic:
  - stack overflow during qgroup verification
  - missing handling of tree relocation tree

## Dependencies
- Environment vars/functions from shared harness: `TEST_TOP`, `TOP`, `check_prereq`, `run_check`, `check_all_images`.
- Binary under test: `$TOP/btrfs` from built `btrfs-progs` tree.
- Fixture image(s) in same directory, notably `quota_balance_loop_backref.raw.xz`.

## Integration Role
Acts as case entrypoint in `btrfs-progs` fsck test suite. It wires generic framework utilities to this specific regression fixture, ensuring the historical bug remains covered in CI/local test runs.

## Risks
- Minimal script logic relies heavily on external harness conventions; upstream harness API changes can break execution silently.
- Script currently validates `btrfs check` invocation success path but does not assert detailed output signatures, so some behavioral regressions might pass.
- Dependency on comments for historical context means fix linkage could be lost if comments are removed.

## Study Notes
- Script is intentionally thin: most behavior is delegated to shared test infrastructure.
- Pattern matches other fsck fixture tests where image discovery and command execution are standardized via `check_all_images` and `run_check`.
- The explicit prereq check prevents false negatives on systems missing `btrfs` binary.
