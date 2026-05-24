# Research: sources/base-system/util-linux/tests/ts/lslocks/lslocks

Source group: `group-009467-856754f44b44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/lslocks/filter`

- **Purpose**
  - End-to-end test for `lslocks` filter/query behavior (`-Q` and `--filter`) across lock types (`flock` and `fcntl` byte-range locks).
  - Also includes a targeted regression check for a past crash path when printing/filtering PID.

- **Important symbols / configuration**
  - `TS_TOPDIR`, `TS_DESC`, `ts_init/ts_finalize`: util-linux test harness wiring.
  - Test file setup: `FILE0`, per-run `FILE=${FILE0}--$$`, size constants (`SIZE=4096`, `HSIZE=4K`), byte-range (`START=1024`, `LENGTH=1000`, `END` derived).
  - Output columns: `COLS=COMMAND,TYPE,MODE,SIZE,M,START,END`.
  - Core helpers:
    - `do_lslocks_flock_crash(pid)`: checks PID filtering path with `--filter`.
    - `do_lslocks_common(pid,type,bopt)`: broad matrix of `PID/PATH/SIZE/TYPE/MODE` predicates.
    - `do_lslocks_fcntl(pid)`: `START/END` numeric comparisons for byte-range locks.
  - Uses `--bytes` only for `fcntl` run so `START/END`/size comparisons are byte-precise.

- **Dependencies**
  - Harness/functions: `functions.sh`.
  - Commands: `TS_CMD_LSLOCKS`, `TS_CMD_FLOCK`, `TS_HELPER_MKFDS`, `dd`.
  - Bash features: `coproc`, traps, arithmetic expansion.

- **Integration role**
  - Validates the `lslocks` expression engine and typed comparisons (numeric, human-readable size, regex path, enum string fields) against real kernel lock state.
  - Serves as regression coverage for crash-prone output/filter combinations.

- **Risks / fragility**
  - `do_lslocks_flock_crash` takes `pid` but uses `$PID` inside command; depends on outer global var being set. Works in current flow but is brittle.
  - Regex/path matching relies on runtime filename suffix and shell quoting; small quoting changes can silently alter semantics.
  - Tests are timing/process-state sensitive (`coproc`, lock holder lifetime), so intermittent failures are possible under heavy load.

- **Study notes**
  - Good reference for `lslocks -Q` grammar examples (`==`, `!=`, `<`, `>`, `and`, regex `=~`).
  - Demonstrates why `--bytes` matters when asserting `START/END` and size numerics.

---

### FILE: `sources/base-system/util-linux/tests/ts/lslocks/lslocks`

- **Purpose**
  - Functional coverage of `lslocks` output for multiple locking mechanisms/modes, including co-holder reporting (`HOLDERS`).

- **Important symbols / configuration**
  - Methods matrix:
    - `METHODS`: `flock-*`, `posix-*`, `ofd-*`, `lease-w`.
    - `OFD_METHODS`: subset used for holder/co-holder tests.
  - File/FD setup: per-run `FILE=${FILE0}--$$`, `FD=17`, duplicated fd `DFD=18`.
  - Output control:
    - `OPTS="--raw --noheadings"`.
    - `COLS=COMMAND,TYPE,SIZE,MODE,START,END`.
    - `COLS_WITH_HOLDERS=...,HOLDERS`.
  - Core helpers:
    - `run_lslocks(method)`: creates locked file via helper, asserts main columns + normalized `PATH`.
    - `run_lslocks_with_co_holders(method)`: validates `HOLDERS` field when same lock is duplicated (`dupfd`).

- **Dependencies**
  - Harness/functions: `functions.sh`.
  - Commands: `TS_CMD_LSLOCKS`, `TS_HELPER_MKFDS`, `sed`.
  - Uses `coproc` IPC with helper process to hold/release locks during sampling.

- **Integration role**
  - Acts as compatibility/behavior matrix test for `lslocks` against lock acquisition backends (`flock`, POSIX, OFD, lease).
  - Confirms stable output formatting in raw mode and verifies holder accounting behavior.

- **Risks / fragility**
  - Output normalization uses `sed` regex tied to `FILE0--PID` naming; format changes in path or spacing can break tests.
  - `PIPESTATUS[0]` checks only first command in pipelines; downstream formatting command failures may be less visible.
  - Concurrency/state timing with coprocess lock holder can introduce intermittent behavior on slow/loaded systems.

- **Study notes**
  - Useful template for harnessed subprocess lock orchestration with `TS_HELPER_MKFDS`.
  - Shows how subtests are split (`ts_init_subtest` / `ts_finalize_subtest`) to isolate per-lock-method expectations.

