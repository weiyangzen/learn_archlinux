# Research: sources/base-system/util-linux/tests/ts/setarch/pid-without-show

Source group: `group-009491-2dd2ba470c80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/setarch/pid-without-show`

**Purpose**
- Negative-path test for `setarch` option handling: passes `--pid` without `--show` and records behavior/exit status.

**Important symbols / configuration**
- `TS_TOPDIR`, `TS_DESC`: standard test metadata.
- `. "$TS_TOPDIR"/functions.sh`: imports shared test harness.
- `ts_check_test_command "$TS_CMD_SETARCH"`: ensures target binary is available.
- Command under test: `LC_ALL=C "$TS_CMD_SETARCH" --pid=$$ 2`.
- Captures stderr to `"$TS_ERRLOG"` and stdout to `"$TS_OUTPUT"`, then appends `exit status: $?`.

**Dependencies**
- Bash runtime.
- util-linux test harness (`functions.sh`, `ts_*` helpers).
- `setarch` binary exposed as `TS_CMD_SETARCH`.

**Integration role**
- Complements `--show/--pid` coverage by validating misuse path (PID selector used in isolation).
- Output normalization via `LC_ALL=C` reduces locale-based golden-output drift.

**Risks / edge cases**
- No explicit assertion inside script; correctness depends on harness diff/expected output files.
- Uses current shell PID (`$$`), so behavior depends on host `/proc` and personality support.

**Study notes**
- This test is intentionally minimal: one invocation + exit status capture.
- Useful to pair with `show-with-pid` to understand valid vs invalid `--pid` usage expectations.

---

## FILE: `sources/base-system/util-linux/tests/ts/setarch/setarch`

**Purpose**
- Broad functional test for `setarch`: invalid arch/command paths, no-op behavior, flag combinations, `--uname-2.6`, and `--show` decoding.

**Important symbols / configuration**
- `ARCH=$(uname -m)` drives host-arch-based calls.
- `ts_skip_docker`: avoids known container-environment instability.
- Subtests:
  - `options`: unknown arch, unknown command, `uname -srm` pass-through, multi-flag smoke test (`-vRFZLXBIST3`).
  - `uname26`: tolerant handling when `--uname-2.6` either works or returns `FATAL: kernel too old`.
  - Conditional `uname26-version`: only runs if prior subtest indicates support.
  - `show`: helper `show()` invokes `setarch --show=<hex>` for multiple personality masks.
- Output rewriting with `sed -i` to normalize environment-specific lines.

**Dependencies**
- Bash + common tools: `uname`, `sed`, `grep`, `echo`.
- util-linux harness (`ts_init_subtest`, `ts_finalize_subtest`, logging helpers).
- `setarch` command under `TS_CMD_SETARCH`.

**Integration role**
- Core regression suite for `setarch` user-facing CLI behavior.
- Encodes portability strategy: normalize unstable output, permit alternative expected outcomes for old-kernel emulation.

**Risks / edge cases**
- `sed -i` and exact regex patterns can be brittle if output wording changes.
- `--uname-2.6` behavior is kernel/runtime-dependent; script intentionally softens strictness, which may hide subtle regressions.
- Docker skip may reduce CI coverage in container-heavy pipelines.

**Study notes**
- This file demonstrates the util-linux style of “accept multiple valid outcomes” for cross-platform test stability.
- `show()` hex mask set likely maps to known Linux personality bits; decoder output stability is key for this subtest.

---

## FILE: `sources/base-system/util-linux/tests/ts/setarch/show-with-pid`

**Purpose**
- Validates equivalence of:
  1. `setarch --show=<personality_value>`
  2. `setarch --show --pid=<pid>`
  for a live process created with `--addr-no-randomize`.

**Important symbols / configuration**
- Preflight capability check:
  - `"$TS_CMD_SETARCH" -R bash -c 'echo $$; cat'` with `/dev/null` to ensure platform supports this mode.
- Uses `coproc` to spawn target Bash and capture child PID.
- Reads `/proc/$PID/personality` and computes:
  - `DIRECT=$("$TS_CMD_SETARCH" --show="$personality")`
  - `INDIRECT=$("$TS_CMD_SETARCH" --show --pid="$PID")`
- Emits `OK` only on exact match; otherwise prints both outputs.
- `SKIP_REASON` drives late `ts_skip` with platform-specific reason text.

**Dependencies**
- Bash features: `coproc`, FD management, `read -u`.
- `cat` (explicitly checked with `ts_check_prog "cat"`).
- Linux `/proc/<pid>/personality`.
- util-linux `setarch` and harness.

**Integration role**
- Directly tests the `--show --pid` implementation path against canonical decoding from raw personality bits.
- Strengthens confidence that process-introspection mode and immediate-value mode are consistent.

**Risks / edge cases**
- Linux-specific `/proc` dependency; nonstandard procfs permissions can force skip.
- Race/process-lifecycle sensitivity (child must stay alive until `/proc/$PID/personality` read); handled by `cat` keeping process open.
- Exact string comparison may fail if formatting changes, even if semantic decode is equivalent.

**Study notes**
- Good example of robust test design for live-process inspection: capability probe, controlled child lifecycle, then deterministic comparison.
- FD close (`exec {BASH[1]}>&-`) and `wait ${BASH_PID}` avoid leaking subprocesses.

