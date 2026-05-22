# Research: `makepkg-template_test.sh`

## Purpose
Shell TAP test runner for `makepkg-template`. It copies fixture cases into a temp workspace, executes the target script per testcase, and validates exit code, stdout/stderr capture, and generated PKGBUILD output.

## Important Symbols and Config
- `script=${1:-${PMTEST_SCRIPT_DIR}makepkg-template}`: resolves test target from CLI arg or env.
- `TMPDIR="$(mktemp -d ...)"` with `trap`: ephemeral isolated test workspace.
- `testdir="./makepkg-template-tests"`: testcase root copied from repo fixtures.
- `tap_plan "$((total*3))"`: each testcase contributes three assertions.
- `run_test()`:
  - Sources per-case `testcase-config` defining `expected_exitcode`, `expected_output`, `expected_result`, optional `arguments`, and optional `_setup_testcase` hook.
  - Runs `LC_ALL=C "$script" --template-dir ... -p ... -o ...` and stores output in files.
  - Asserts via `tap_is_int` and `tap_diff`.

## Dependencies
- TAP helpers from `test/tap.sh` (`tap_bail`, `tap_plan`, `tap_is_int`, `tap_diff`, `tap_finish`).
- External tools: `mktemp`, `cp`, `readlink`, `find`, `wc`, `bash` process substitution.
- Fixture directory: `makepkg-template-tests/*`.
- Runtime env var fallback: `PMTEST_SCRIPT_DIR`.

## Integration Role
Registered by Meson test definitions and executed under Bash TAP protocol. This script is the high-level integration check for `makepkg-template` behavior across many template edge cases (version selection, name validation, missing template handling, precedence rules).

## Risks and Edge Cases
- Uses `continue` inside `run_test` when config is missing; in function scope this depends on being called from loop context and can be brittle if reused elsewhere.
- `readlink -f` is not portable across all Unix variants; test assumes GNU/coreutils-compatible behavior.
- Shell-sourced testcase configs execute arbitrary shell; fixture trust is required.
- Output comparisons are exact; locale and whitespace changes can cause false negatives.

## Study Notes
- The test design is data-driven: logic stays stable while fixture directories define scenarios.
- Optional `_setup_testcase` exists specifically to recreate symlink situations that release tarball generation may flatten.
- The fixed `LC_ALL=C` ensures deterministic parser/messages for assertion stability.
