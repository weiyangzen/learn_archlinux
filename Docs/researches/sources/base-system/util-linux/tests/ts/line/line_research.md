# Research: sources/base-system/util-linux/tests/ts/line/line

Source group: `group-009454-6281ad31ad23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/line/line`

**Purpose**
- Bash test script for util-linux `line(1)` behavior under multiple input edge cases.
- Verifies read/return semantics for normal lines, multiple invocations, EOF handling, empty input, and very large line payloads.

**Important symbols / configuration**
- `TS_TOPDIR="${0%/*}/../.."`: locates test framework root relative to script.
- `TS_DESC="line"`: test-suite descriptor.
- `. "$TS_TOPDIR"/functions.sh`: imports shared test harness helpers.
- `ts_init "$*"` / `ts_finalize`: suite lifecycle.
- `ts_init_subtest ...` / `ts_finalize_subtest`: per-case boundaries.
- `TS_CMD_LINE`, `TS_CMD_HEXDUMP`: command indirection from harness (tool under test + hexdump utility).
- Output channels:
  - `"$TS_OUTPUT"` for canonical test output.
  - `"$TS_ERRLOG"` for stderr capture.

**Dependencies**
- util-linux test harness (`functions.sh`) and its environment variables.
- External commands used directly: `printf`, `dd`, `cat`, shell pipelines/subshells.
- System device nodes: `/dev/null`, `/dev/zero`.
- `hexdump` command via `TS_CMD_HEXDUMP`.

**Integration role**
- Part of util-linux regression/behavioral tests (`tests/ts/...` style).
- Exercises interaction of `line` with stdin stream lifecycle and exit codes.
- Helps guard against regressions in buffering, EOF detection, and handling long input lines.

**Risks / edge considerations**
- `large-line` uses `dd` with 1 MiB input; may be slower in constrained CI.
- Depends on harness-provided command paths; misconfigured `TS_CMD_LINE`/`TS_CMD_HEXDUMP` will fail early.
- Pipeline exit code behavior is shell-dependent unless harness enforces expected settings.
- `wait-for-eof` semantics rely on correct EOF propagation through pipeline.

**Study notes**
- Subtests map to specific behavioral contracts:
  - `one-call`, `two-calls`: single vs repeated reads from same stream.
  - `text-without-eol`, `wait-for-eof`: newline-absent input behavior.
  - `empty-input`, `empty-input-wait-for-eof`: immediate EOF cases.
  - `large-line`: buffer/size stress check, output normalized via hex dump.
- Each subtest appends `ret: $?` to output, so expected files likely assert both emitted line content and exit status.

