# Research: sources/base-system/util-linux/tests/ts/script/buffering-race

Source group: `group-009490-9cf9108ae22b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/script/buffering-race`
- **Purpose**: Minimal regression test for `script` buffering behavior/race on a non-interactive command (`echo Hallo World`) with all stdio redirected from/to `/dev/null` and `$TS_OUTPUT`.
- **Important symbols/config**:
  - `TS_TOPDIR`, `TS_DESC="buffering race"`: test metadata/wiring.
  - `ts_init`, `ts_finalize`: lifecycle from `functions.sh`.
  - `ts_check_test_command "$TS_CMD_SCRIPT"`: preflight that `script` test binary is available.
- **Dependencies**:
  - Shared harness: `tests/ts/functions.sh`.
  - Environment-provided command path: `TS_CMD_SCRIPT`.
- **Integration role**: Smoke-level guard that `script --command ...` does not deadlock/lose output under heavily redirected buffering conditions.
- **Risks/limitations**:
  - No explicit assertions on content; mostly “does it run without failure/hang”.
  - Very narrow command shape (single `echo`), may miss more complex race paths.
- **Study notes**:
  - Commented debug knobs (`SCRIPT_DEBUG`, `ULPTY_DEBUG`) indicate this is used for diagnosing PTY/buffer timing issues.
  - Good candidate to pair with stricter output verification if expanding test rigor.

### `sources/base-system/util-linux/tests/ts/script/options`
- **Purpose**: Broad CLI-option behavior coverage for `script` (via helper wrapper), including append/force/quiet/return semantics, `--` parsing edge-cases, and output-size limiting.
- **Important symbols/config**:
  - `SCRIPT_TEST_SECOND_SINCE_EPOCH=1432489398`, `TZ=GMT`: stabilize time-dependent output.
  - `TS_HELPER_SCRIPT`: helper command under test.
  - Subtests: `append`, `force`, `quiet`, `return`, multiple `dashdash-*`, `size`.
- **Dependencies**:
  - Harness helpers: `ts_init_subtest`/`ts_finalize_subtest`.
  - Filesystem behavior (symlinks `typescript`, `tpircsepyt`, temp files like `--`, `--log-in`, `c`).
  - Shell exit codes captured with `echo $? >> "$TS_OUTPUT"`.
- **Integration role**: Acts as option-parser and behavior contract test for `script`, especially tricky argv tokenization where `--` may be optarg vs separator.
- **Risks/limitations**:
  - Heavy reliance on side effects and output snapshots; can be brittle if message formats change.
  - Creates/removes oddly named files (`--`, `--log-in`), which can behave differently in unusual environments.
  - “Force” and symlink safety expectations are implicit; requires baseline knowledge of `script` security checks.
- **Study notes**:
  - The `dashdash-*` cases are the core value here; they document parsing precedence clearly.
  - `size` subtest validates truncation/limit path plus exit status behavior after append.

### `sources/base-system/util-linux/tests/ts/script/race`
- **Purpose**: Stress test for race conditions in repeated `script` execution/output capture, expecting 1000 observed “Bingo” lines.
- **Important symbols/config**:
  - `TS_DESC="race conditions"`.
  - `TS_KNOWN_FAIL="yes"`: explicitly marked flaky/known problematic.
  - `count=1000`, loop runs `$TS_CMD_SCRIPT -q -c "printf 'Bingo\n'" $bingofile`, then piped through `grep -c Bingo`.
- **Dependencies**:
  - `TS_CMD_SCRIPT` binary, shell pipeline semantics, `seq`, `grep`.
  - Output files in `$TS_OUTDIR`.
- **Integration role**: Concurrency/timing regression sentinel; checks for dropped outputs under repeated fast invocations.
- **Risks/limitations**:
  - Known instability under system load (linked issue in comment).
  - Tests aggregate count only, not ordering/latency details.
  - Unquoted `rm -f $bingofile` is low risk here but less robust style-wise.
- **Study notes**:
  - Final output rewrites count into human-readable pass/fail text (`all bingos seen` vs partial count), useful for CI diffs.
  - This is intentionally probabilistic; failures may indicate environment noise as well as real regressions.

### `sources/base-system/util-linux/tests/ts/script/replay`
- **Purpose**: End-to-end coverage for `script` recording and replay tooling across old/new CLI formats, input logging replay, and live replay mode.
- **Important symbols/config**:
  - Commands required: `TS_CMD_SCRIPT`, `TS_CMD_SCRIPTREPLAY`, `TS_CMD_SCRIPTLIVE`.
  - Log artifacts: `LOG_OUT_FILE`, `LOG_IN_FILE`, `LOG_IO_FILE`, `TIMING_FILE` (with cleanup).
  - Subtests: `basic` (legacy args), `output` (new `--log-*` args), `input`, `live` (`TS_KNOWN_FAIL="yes"`).
  - `sed -i` normalization removes absolute temp paths from golden outputs.
- **Dependencies**:
  - Timing-sensitive behavior (`sleep 0.5`, replay pacing).
  - Shell/env expansion (`NUMBER=1 ... $(($NUMBER + 1))`).
  - Stream routing to `$TS_OUTPUT` and `$TS_ERRLOG`.
- **Integration role**: Validates compatibility and correctness of the script ecosystem: recorder (`script`), offline replayer (`scriptreplay`), and live session replay.
- **Risks/limitations**:
  - Timing and prompt-format sensitivity can cause flakiness; `live` is already marked known-fail.
  - `LOG_IO_FILE` is defined and removed but not used in shown subtests, suggesting partial/legacy coverage.
  - Prompt-scrubbing regex in `live` may miss shell variants.
- **Study notes**:
  - This file doubles as migration coverage between old positional replay syntax and newer explicit `--log-*` options.
  - Path-scrubbing via `sed` is crucial for reproducible snapshots across different temp dirs.

