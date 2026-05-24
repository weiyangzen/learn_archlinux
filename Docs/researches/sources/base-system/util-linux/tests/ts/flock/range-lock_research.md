# Research: sources/base-system/util-linux/tests/ts/flock/range-lock

Source group: `group-009425-d062aa22b317`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/flock/flock`

**Purpose**
- End-to-end shell test for `util-linux` `flock(1)` behavior across both lock backends: classic `flock(2)` and `fcntl`-based locking (`--fcntl`).
- Verifies conflict handling, shared/exclusive semantics, fd locking, timeout behavior, and rough timing expectations.

**Important symbols / configuration**
- `TS_TOPDIR`, `TS_DESC`, sourced `functions.sh`, `ts_init/ts_finalize`: test harness plumbing.
- `TS_CMD_FLOCK`: tested command.
- `do_lock(opts, expected_rc, mesg)`: helper running `flock` against `$TS_OUTDIR/lockfile`, logging success by return code comparison.
- Backend loop:
  - `api=flock` => default API.
  - `api=fcntl` => adds `--fcntl`, prefixes subtest names with `fcntl-`.
- Background “general lock” holder:
  - `--shared`, runs `bash -c "...; sleep 3; ..."` in background.
  - `pgrep -P $pid` + `timeout 1s` used to wait until child exists (lock likely established).
- Subtests: `non-block`, `no-fork`, `shared`, `exclusive`, `fd`, `fcntl-vs-flock` (Linux-only), `timeout`, `time-check`.

**Dependencies**
- Test harness functions (`functions.sh`).
- Programs checked explicitly: `pgrep`, `timeout`.
- Shell/runtime: `bash`, `date`, `kill`, `uname`, file-descriptor ops (`exec 4<>...`).

**Integration role**
- Part of util-linux regression suite validating CLI semantics and backend differences of `flock`.
- Ensures behavior expected by scripts/system tools relying on lock acquisition failure codes and timeout/blocking semantics.

**Risks / fragility**
- Timing-sensitive checks (`sleep 3`, `END-START`, threshold 3..5s) can be flaky on loaded/slow CI.
- Lock-readiness heuristic via `pgrep -P` assumes child creation correlates with established lock.
- Global writable files (`$TS_OUTDIR/lockfile`, fd `4`) depend on clean test environment.
- Minor typo in comment (`inmterval`) is harmless but indicates manual timing tolerance handling.

**Study notes**
- This script intentionally contrasts lock namespaces: `fcntl` locks are tested as independent from `flock` locks via `fcntl-vs-flock`.
- Return-code based assertions (`--conflict-exit-code 123/5`) are central to behavior validation.
- Useful reference for practical `flock` option interactions: `--nonblocking`, `--exclusive`, `--shared`, `--timeout`, `--no-fork`, fd form.

---

## FILE: `sources/base-system/util-linux/tests/ts/flock/range-lock`

**Purpose**
- Focused test for byte-range locking with `flock --fcntl --start --length`.
- Verifies reported lock boundaries through `lslocks`.

**Important symbols / configuration**
- Constants:
  - `START=1`, `LENGTH=2`, `END=$((START + LENGTH - 1))` (expected range 1..2).
- Commands required:
  - `TS_CMD_FLOCK`
  - `TS_CMD_LSLOCKS`
- Uses `coproc FLOCK { ... }` to:
  - Start locking process: `flock --shared --fcntl --start ... --length ... --no-fork . -c cat`
  - Emit child PID (`echo $!`) for later inspection.
- Reads PID from coprocess output, queries:
  - `lslocks --pid "$PID" -o START`
  - `lslocks --pid "$PID" -o END`
- Closes coprocess input (`exec {FLOCK[1]}>&-`) to make `cat` exit cleanly, then `wait "${FLOCK_PID}"`.

**Dependencies**
- Same test harness (`functions.sh`).
- `lslocks` output format stability for `--noheadings --raw -o START/END`.
- Bash coprocess support (`coproc`, FD array `FLOCK[...]`).

**Integration role**
- Complements generic flock tests by validating newer/advanced range-lock semantics and observability via `lslocks`.
- Bridges lock creation (`flock`) and kernel lock reporting (`lslocks`) in one integration check.

**Risks / fragility**
- Relies on specific `lslocks` fields and formatting; output/field changes can break parsing.
- PID transfer through coprocess stdout is subtle; race or buffering issues could cause `read` failure.
- Uses `.` as lock target in current directory; assumes writable/valid `TS_OUTDIR`.

**Study notes**
- Good example of testing long-lived lock state using `cat` as a blocking command plus explicit FD shutdown for teardown.
- Demonstrates practical validation of lock metadata (`START`, `END`) rather than only return codes.

