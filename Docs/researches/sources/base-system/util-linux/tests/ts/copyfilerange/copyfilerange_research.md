# Research: sources/base-system/util-linux/tests/ts/copyfilerange/copyfilerange

Source group: `group-009412-3c5bb2752442`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/copyfilerange/copyfilerange`

### Purpose
Bash test script for util-linux `copyfilerange` command. It validates parsing and behavior of range-based copy operations across normal, invalid, and option-driven usage patterns.

### Important Symbols / Configuration
- `TS_TOPDIR="${0%/*}/../.."`: locates test framework root.
- `TS_DESC="copyfilerange"`: test description identifier.
- `. "$TS_TOPDIR"/functions.sh`: imports shared test harness helpers.
- `ts_init "$*"` / `ts_finalize`: global test lifecycle.
- `ts_check_test_command "$TS_CMD_COPYFILERANGE"`: ensures tested binary is available.
- `TS_OUTDIR`, `TS_OUTPUT`: harness-managed output workspace/log.
- Subtest helpers:
  - `ts_init_subtest "<name>"`
  - `ts_finalize_subtest`

### Dependencies
- util-linux test harness (`functions.sh`, `ts_*` functions, env vars like `TS_CMD_COPYFILERANGE`).
- Bash with process substitution support (`<(...)`) used in `fd-input`.
- Core tools: `echo`, `touch`, `cat`, `rm`, here-doc support.

### Integration Role
Acts as a conformance/regression test in util-linux’s test suite for:
- Positional range args (`3::1`, `1::2`, etc.).
- Invalid range syntax rejection.
- `--ranges` file-based range input (multiple files).
- Offset carry/preservation behavior (`::3 ::`).
- `--verbose` output mode.
- FD-driven range input (`-r <(echo '::')`).
- Option/argument mixing robustness.
- Copy requests starting past EOF.

### Risks / Fragile Points
- Depends on exact stdout/stderr format (especially in `verbose` and general command output capture).
- Uses implicit file-content assertions via `cat` output, so behavioral changes in output formatting can break tests.
- Process substitution may be shell/platform-sensitive if not executed under compatible Bash setup.
- Invalid-input test only checks non-zero failure path indirectly (`if ! cmd ...; then echo ok`), not specific error diagnostics.

### Study Notes
- Test input file `a` contains `float`; resulting files (`b`..`h`) are compared by appending/capturing content in `TS_OUTPUT`.
- `ranges-option` composes ranges from two files (`ranges1`, `ranges2`) to verify cumulative `--ranges` handling.
- Cleanup removes generated artifacts, but `ranges1`/`ranges2` are not explicitly deleted (likely handled by test outdir lifecycle).

