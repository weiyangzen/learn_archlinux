# Research: sources/base-system/util-linux/tests/expected/script/options-dashdash-optarg-chain-even

Source group: `group-009370-dbe8eb93cabe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/script/buffering-race`
- **Purpose:** Golden output for a minimal `script` run writing to `/dev/null`, used to catch buffering/flush ordering regressions.
- **Important symbols/config:** Matches `tests/ts/script/buffering-race` using `TS_CMD_SCRIPT --command "echo Hallo World" /dev/null`.
- **Dependencies:** `script` binary behavior, test harness (`functions.sh`, `ts_init`, `ts_finalize`), deterministic “Script started/done” banner format.
- **Integration role:** Verifies stdout capture still includes command payload (`Hallo World`) even when transcript target is `/dev/null`.
- **Risks:** Banner wording/timestamps/localization changes can break golden expectations even if functional behavior is fine.
- **Study notes:** This is a low-noise sanity check for PTY output path and buffering race fixes.

### `sources/base-system/util-linux/tests/expected/script/options-append`
- **Purpose:** Confirms `--append` appends a second session to an existing typescript log.
- **Important symbols/config:** Driven by `TS_HELPER_SCRIPT --command "echo append1"` then `--append --command "echo append2"` in `tests/ts/script/options`.
- **Dependencies:** `script` append semantics, fixed test time (`SCRIPT_TEST_SECOND_SINCE_EPOCH`, `TZ=GMT`) for stable headers.
- **Integration role:** Guards against truncation/overwrite regressions when session logs are reused.
- **Risks:** Header formatting or deterministic-time env handling changes can invalidate output comparison.
- **Study notes:** Expected file intentionally shows two complete start/done blocks in one output artifact.

### `sources/base-system/util-linux/tests/expected/script/options-dashdash-optarg-bundle`
- **Purpose:** Validates short-option bundling with an option that consumes an inline argument before `--`.
- **Important symbols/config:** From `-Bc -- echo dashdash-bundle`; comment in test explains `-B` consumes `c` as filename.
- **Dependencies:** Option parser for bundled short flags and `--` separator handling.
- **Integration role:** Ensures parser does not mis-route command tokens after bundled options.
- **Risks:** CLI parser refactors can accidentally reinterpret `-Bc` as separate flags.
- **Study notes:** Test script later moves generated file `c` into expected output path.

### `sources/base-system/util-linux/tests/expected/script/options-dashdash-optarg-chain`
- **Purpose:** Tests chained long options where one option’s required argument is another option-like token.
- **Important symbols/config:** `--log-in --log-in --log-out "$TS_OUTPUT" -- echo dashdash-chain`.
- **Dependencies:** GNU-style getopt behavior with required args and explicit `--` separator.
- **Integration role:** Protects against premature option termination when arg values look like options.
- **Risks:** Parser changes can treat second `--log-in` as flag instead of arg.
- **Study notes:** Test comments indicate creation of a file literally named `--log-in`.

### `sources/base-system/util-linux/tests/expected/script/options-dashdash-optarg-chain-even`
- **Purpose:** Similar to chain test, but with even token pattern to verify consistent consumption rules.
- **Important symbols/config:** `-O "$TS_OUTPUT" --log-in --log-in -- echo dashdash-chain-even`.
- **Dependencies:** Mixed short/long option parsing and `--` handling.
- **Integration role:** Confirms deterministic option-argument pairing in edge token sequences.
- **Risks:** Off-by-one parsing bugs around where separator begins.
- **Study notes:** Expected command payload proves parser reaches command execution phase correctly.

### `sources/base-system/util-linux/tests/expected/script/options-dashdash-optarg-long`
- **Purpose:** Verifies long option with required argument can consume literal `--` as its value.
- **Important symbols/config:** `--log-in -- --log-out "$TS_OUTPUT" -- echo dashdash-long`.
- **Dependencies:** Option parser allowing `--` as data for required-arg options.
- **Integration role:** Prevents regressions in nuanced `--` semantics.
- **Risks:** Many parsers special-case `--`; behavior is fragile across parser rewrites.
- **Study notes:** Test cleanup removes files named `--`, confirming this interpretation is intentional.

### `sources/base-system/util-linux/tests/expected/script/options-dashdash-optarg-odd`
- **Purpose:** Exercises odd-numbered token consumption where first `--` is consumed as option argument and second is separator.
- **Important symbols/config:** `-O "$TS_OUTPUT" --log-in -- -- echo dashdash-consumed`.
- **Dependencies:** Required-argument parsing for `--log-in`.
- **Integration role:** Catches ambiguous boundary bugs between option arg and command separator.
- **Risks:** Regression could shift separator recognition and break command launch.
- **Study notes:** Output string `dashdash-consumed` encodes intended parse path.

### `sources/base-system/util-linux/tests/expected/script/options-dashdash-optarg-short`
- **Purpose:** Short-option analogue of the long-option `--`-as-argument case.
- **Important symbols/config:** `-I -- -O "$TS_OUTPUT" -- echo dashdash-short`.
- **Dependencies:** Short option required-arg consumption, separator handling.
- **Integration role:** Ensures both short and long forms behave consistently.
- **Risks:** Inconsistent codepaths between `-I` and `--log-in`.
- **Study notes:** Cleanup in test removes generated `--` file, reinforcing expected parse result.

### `sources/base-system/util-linux/tests/expected/script/options-dashdash-separator`
- **Purpose:** Baseline check for normal `--` separator usage.
- **Important symbols/config:** `$TS_HELPER_SCRIPT "$TS_OUTPUT" -- echo dashdash`.
- **Dependencies:** Standard CLI separator semantics.
- **Integration role:** Provides control case for other dashdash edge tests.
- **Risks:** Low; failures here usually indicate broad argument-parsing breakage.
- **Study notes:** Useful as first triage point when dashdash family tests fail.

### `sources/base-system/util-linux/tests/expected/script/options-force`
- **Purpose:** Verifies symlink safety policy and `--force` override behavior.
- **Important symbols/config:** Creates symlink `typescript -> $TS_OUTPUT`; runs without force (expects refusal, exit `1`), then with `--force` (exit `0`), then symlink with non-`typescript` name (allowed).
- **Dependencies:** `script` output-file safety checks; exit code propagation into test output.
- **Integration role:** Security/regression guard against accidental writes through dangerous symlink target naming.
- **Risks:** Policy changes around symlink handling can alter both message text and status codes.
- **Study notes:** Expected file includes stderr diagnostics plus explicit echoed return codes (`1`, then `0`, `0`).

### `sources/base-system/util-linux/tests/expected/script/options-quiet`
- **Purpose:** Confirms `--quiet` suppresses terminal chatter while still writing normal transcript content.
- **Important symbols/config:** Two runs (`quiet1`, then appended `quiet2`) with `--quiet`.
- **Dependencies:** Quiet mode behavior in helper/wrapper and underlying `script`.
- **Integration role:** Ensures quiet flag does not break log integrity or append flow.
- **Risks:** Confusion between suppressing console output vs suppressing log headers.
- **Study notes:** Start/done headers remain in transcript; suppression is about runtime terminal noise.

### `sources/base-system/util-linux/tests/expected/script/options-return`
- **Purpose:** Tests `--return` semantics versus default exit-status behavior.
- **Important symbols/config:** Runs `exit 1`, `exit 0` without return (both echoed as `0`), then `--return` with `exit 42` and `exit 127` (echoed as same codes).
- **Dependencies:** Exit-code handling in `script`; wrapper’s `$?` capture.
- **Integration role:** Prevents regressions in scripts that depend on child command status propagation.
- **Risks:** Easy to break when changing error-handling paths or signal/exit normalization.
- **Study notes:** This file is the clearest oracle for legacy-vs-return-mode status contract.

### `sources/base-system/util-linux/tests/expected/script/options-size`
- **Purpose:** Validates `--output-limit` truncation behavior and resulting status.
- **Important symbols/config:** `--output-limit 9` on two appended runs; done lines show `[<max output size exceeded>]`; trailing `1` is final exit code.
- **Dependencies:** Output limiter implementation, append behavior after truncation event.
- **Integration role:** Guards bounded-log functionality used in constrained environments.
- **Risks:** Off-by-one byte accounting, inconsistent truncation markers, append interaction bugs.
- **Study notes:** Both command outputs are visible, but session completion marker reflects limit breach.

### `sources/base-system/util-linux/tests/expected/script/race`
- **Purpose:** Race-condition stress expected result for repeated quiet runs writing “Bingo”.
- **Important symbols/config:** `tests/ts/script/race` loops 1000 invocations, counts observed lines, emits success string if all seen.
- **Dependencies:** PTY/output flushing stability under rapid repeated invocation; `grep -c`.
- **Integration role:** Detects intermittent dropped-output bugs.
- **Risks:** Marked known-flaky (`TS_KNOWN_FAIL=yes`) under heavy system load.
- **Study notes:** This expected file only captures the success case (`all bingos seen`).

### `sources/base-system/util-linux/tests/expected/script/replay`
- **Purpose:** Placeholder expected file for the replay test suite aggregate/subtest with no direct stdout payload.
- **Important symbols/config:** File is empty.
- **Dependencies:** Harness behavior when a subtest intentionally emits no canonical output.
- **Integration role:** Ensures comparison framework accepts empty golden artifacts.
- **Risks:** Easy to misread as missing data; needs context from `tests/ts/script/replay`.
- **Study notes:** Treat as intentional sentinel, not incomplete fixture.

### `sources/base-system/util-linux/tests/expected/script/replay-basic`
- **Purpose:** Validates old `scriptreplay` CLI format (`timing file`, `typescript`, optional speed factor).
- **Important symbols/config:** Recording via `--timing="$TIMING_FILE"` + log file, replay via positional args and speed `1.5`.
- **Dependencies:** `script`, `scriptreplay`, deterministic post-processing (`sed` replacing real paths with `timingfile`/`outlog`).
- **Integration role:** Backward-compatibility guard for legacy invocation syntax.
- **Risks:** Path/timestamp text changes can break output normalization.
- **Study notes:** Confirms replay reproduces `hello world` and `all done` lines from recording.

### `sources/base-system/util-linux/tests/expected/script/replay-input`
- **Purpose:** Tests input-log replay path (replay typed commands, not command output).
- **Important symbols/config:** Recording pipes a command string into `script --command sh --log-in ...`; replay uses `scriptreplay --log-in --log-timing`.
- **Dependencies:** Input logging format and timing alignment.
- **Integration role:** Ensures forensic/session-audit workflows can reconstruct user input stream.
- **Risks:** Shell prompt/noise differences and timing parser changes can alter replay text.
- **Study notes:** Expected replay shows the literal typed line, not evaluated result.

### `sources/base-system/util-linux/tests/expected/script/replay-live`
- **Purpose:** Covers `scriptlive` live playback UX (prompted interactive re-execution of input log).
- **Important symbols/config:** Run with `TS_CMD_SCRIPTLIVE --command sh --log-in --log-timing`; test rewrites dynamic prompts via `sed` to stable `prompt>`.
- **Dependencies:** `scriptlive`, shell prompt formatting, environment (`NUMBER=123`) to produce deterministic `result is 124`.
- **Integration role:** Integration check for near-real-time replay path distinct from offline `scriptreplay`.
- **Risks:** Marked known-fail in driver; highly sensitive to terminal/prompt differences.
- **Study notes:** Expected includes startup/shutdown banners and both echoed command plus evaluated output.

### `sources/base-system/util-linux/tests/expected/script/replay-output`
- **Purpose:** Tests new `scriptreplay` option-based format for output replay.
- **Important symbols/config:** Record with `--log-out` and `--log-timing`; replay with same explicit options.
- **Dependencies:** New CLI parser and timing/output log compatibility.
- **Integration role:** Forward-compatibility guard for modern invocation style, complementing `replay-basic`.
- **Risks:** Divergence between old/new parser codepaths can cause silent regressions.
- **Study notes:** Demonstrates variable expansion occurred during recording (`NUMBER=1` -> `result is 2`) and replay reproduces that output exactly.

