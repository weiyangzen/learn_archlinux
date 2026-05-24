# Research: sources/base-system/util-linux/tests/ts/coresched/coresched

Source group: `group-009413-b394cb4d7fe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/ts/coresched/coresched`

**Purpose**
- Bash test driver for util-linux `coresched` CLI behavior under the `ts/` test harness.
- Validates cookie operations across parent/current/child processes for `new`, `get`, and `copy`.
- Normalizes nondeterministic runtime values (PIDs, cookie hex values) so golden-output comparison remains stable.

**Important symbols / configuration**
- `TS_TOPDIR`, `TS_DESC="coresched"`: test-suite metadata and harness root resolution.
- Sourced harness: `. "$TS_TOPDIR"/functions.sh`, then `ts_init`, `ts_finalize`, per-subtest lifecycle calls.
- Command/program prerequisites:
  - `ts_check_test_command "$TS_CMD_CORESCHED"`
  - `ts_check_prog "tee"`, `ts_check_prog "sed"`
- Kernel capability gate:
  - Executes `$TS_CMD_CORESCHED` and checks stderr/stdout for `CONFIG_SCHED_CORE`.
  - Skips suite when kernel lacks core scheduling support or SMT precondition is missing.

**Behavior covered by subtests**
- `set-cookie-parent-pid`: creates cookie for `$$` (parent shell PID), captures verbose output, extracts and stores `CORESCHED_PARENT_COOKIE`.
- `get-cookie-parent-pid`: verifies `get --source $$` path.
- `get-cookie-own-pid`: verifies default `get` (current PID) path.
- `new-child-with-new-cookie`: ensures child created with `new -- ...` has a different cookie than parent.
- `copy-from-parent-to-nested-child`: nested shell copies parent cookie to child and checks resulting cookie relation.
- `copy-from-child-to-parent`: child cookie copied back to parent, then parent `get` confirms change.

**Dependencies**
- util-linux test harness API from `functions.sh` (`ts_*` helpers, `TS_OUTPUT`, `TS_ERRLOG`).
- External tools: `bash`, `sed`, `tee`, `/bin/bash`.
- Runtime/kernel feature: Linux core scheduling (`CONFIG_SCHED_CORE`) and SMT availability.
- `TS_CMD_CORESCHED` injected by harness/environment as command-under-test.

**Integration role**
- Acts as a deterministic acceptance/regression test in util-linux’s `ts/coresched` area.
- Bridges low-level kernel/process-state behavior to stable text fixtures by replacing volatile identifiers with placeholders (`PARENT_PID`, `PARENT_COOKIE`, `SAME_COOKIE`, `DIFFERENT_COOKIE`, `OWN_PID`).

**Risks / fragility**
- Output parsing is format-coupled (`sed 's/^.*\(0x.*$\)/\1/g'`); CLI wording/format changes can break tests without semantic regressions.
- Unquoted regex replacements with runtime cookie text may be brittle if unexpected characters appear (assumes `0x...` shape).
- Kernel-support detection relies on substring match to `CONFIG_SCHED_CORE`; message changes could misclassify skip vs run.
- Uses process ID `$$` assumptions and shell nesting behavior; portability is effectively Linux/bash-specific.

**Study notes**
- The script intentionally swaps stdout/stderr in one capture path (`3>&1 1>&2 2>&3`) to preserve expected stream logging while extracting transformed output.
- Placeholder normalization is central: assertions are relationship-based (same vs different cookie), not value-based.
- Good candidate to cross-read with expected output files in the same test suite to understand exact golden comparisons.

