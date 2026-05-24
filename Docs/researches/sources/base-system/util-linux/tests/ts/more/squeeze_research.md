# Research: sources/base-system/util-linux/tests/ts/more/squeeze

Source group: `group-009477-b6e2e5543a08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/more/regexp`

**Purpose**
- Regression/behavior test for `more` regular-expression startup navigation (`+/pattern`).
- Verifies that `more` can consume piped input and start at a matching line (`foo` in this fixture).

**Important symbols / configuration**
- `TS_TOPDIR`, `TS_DESC="regexp"`: test-suite metadata and root resolution.
- `. "$TS_TOPDIR"/functions.sh`: imports shared harness helpers.
- `ts_init "$*"` / `ts_finalize`: standard test lifecycle.
- `ts_check_test_command "$TS_HELPER_MORE"`: guards execution on availability of test target.
- `TERM=linux` (exported): forces terminal type to a deterministic value for pager behavior.
- Fixture input: `abba`, `bar`, `foo`, `xyzzy`.
- Invocation under test: `$TS_HELPER_MORE +/foo`.

**Dependencies**
- Bash runtime.
- util-linux test harness (`functions.sh`, `ts_*` functions, `TS_OUTPUT`, `TS_ERRLOG`, `TS_HELPER_MORE`).
- A functional `more` helper binary/script via `TS_HELPER_MORE`.

**Integration role**
- Part of the `tests/ts/more` suite; contributes coverage for interactive-like navigation semantics in non-interactive/piped mode.
- Output and errors are appended to suite-managed logs, fitting the common harness contract.

**Risks / fragility**
- Terminal-dependent behavior can vary; `TERM=linux` mitigates but may not eliminate environment-specific differences.
- No explicit inline assertion here; pass/fail likely depends on harness-level output comparison, which can hide intent unless expected outputs are documented elsewhere.
- Regex behavior coverage is narrow (single simple pattern).

**Study notes**
- Confirm where expected output for this test is defined in the harness.
- Compare with sibling `more` tests to see how navigation/position assertions are encoded.
- Check whether `+/foo` is treated as basic regex or literal in this build/test configuration.

---

### FILE: `sources/base-system/util-linux/tests/ts/more/squeeze`

**Purpose**
- Tests `more --squeeze` behavior on multiple blank lines from stdin.
- Intended to verify blank-line collapsing (squeezing repeated empty lines).

**Important symbols / configuration**
- `TS_TOPDIR`, `TS_DESC="squeeze"`: harness metadata.
- Shared harness import: `functions.sh`.
- Lifecycle: `ts_init`, `ts_finalize`.
- Command availability gate: `ts_check_test_command "$TS_HELPER_MORE"`.
- Fixture input: `a`, blank, blank, `b`.
- Invocation under test: `$TS_HELPER_MORE --squeeze`.

**Dependencies**
- Bash.
- util-linux test harness and exported harness variables/functions.
- `TS_HELPER_MORE` implementation that supports `--squeeze`.

**Integration role**
- Focused option-level coverage in the `more` test family.
- Uses standard harness logging (`>> "$TS_OUTPUT"` and `2>> "$TS_ERRLOG"`), integrating with suite-wide result collection.

**Risks / fragility**
- As with the previous file, assertions are implicit; correctness depends on external expected-output comparison.
- Behavior can differ across pager implementations; this assumes util-linux `more` semantics specifically.
- Minimal fixture may miss edge cases (leading/trailing blank runs, mixed whitespace-only lines).

**Study notes**
- Locate expected golden output to confirm exact squeeze semantics (single blank retained vs removed).
- Extend mentally with additional cases when auditing coverage depth.
- Cross-check with any tests for related flags/options to see combined behavior contracts.

