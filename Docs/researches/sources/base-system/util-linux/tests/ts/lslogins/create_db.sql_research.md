# Research: sources/base-system/util-linux/tests/ts/lslogins/create_db.sql

Source group: `group-009468-194f358613cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/lslogins/checkuser`
- **Purpose**: End-to-end test for `lslogins` reading `lastlog2` data for a specific login (`root`) and emitting selected last-login fields in ISO time format.
- **Important symbols/config**:
  - `TS_TOPDIR`, `TS_DESC`, `TS_SELF`, `TS_OUTDIR`, `TS_TESTNAME`, `TS_OUTPUT`: test-harness variables from `functions.sh`.
  - `ts_init`, `ts_check_prog sqlite3`, `ts_check_test_command "$TS_CMD_LSLOGINS"`: setup and prerequisites.
  - Feature gate: `lslogins --version | grep "lastlog2"`; skips if unsupported.
  - `DB_FILE="$TS_OUTDIR/${TS_TESTNAME}.db"` and `sqlite3 "$DB_FILE" < $TS_SELF/create_db.sql`.
  - Determinism control: `export TZ="GMT"`.
  - Test invocation forces only `lastlog2` source by passing `/dev/null` for `--lastlog-file`, `--wtmp-file`, `--btmp-file`.
- **Dependencies**:
  - Runtime: `bash`, `sqlite3`, `grep`, `lslogins` binary via `TS_CMD_LSLOGINS`.
  - Local SQL fixture: `create_db.sql`.
  - Test framework: `tests/ts/functions.sh`.
- **Integration role**:
  - Validates parsing/formatting path for `lastlog2` backend and field mapping (`USER,LAST-LOGIN,LAST-TTY,LAST-HOSTNAME`) in plain output mode.
- **Risks / fragility**:
  - Capability check is string-based (`grep "lastlog2"`), potentially brittle across version-output changes.
  - Cleanup is unconditional `rm` at end; no trap for early failure.
  - No inline assertion logic; relies on harness output-capture/compare behavior.
- **Study notes**:
  - Compare with `json_mode` to isolate output-mode differences.
  - Confirm expected golden/output baseline location in harness to see exact assertion semantics.

## FILE: `sources/base-system/util-linux/tests/ts/lslogins/create_db.sql`
- **Purpose**: Builds a minimal SQLite fixture database with `Lastlog2` records covering multiple data-shape cases.
- **Important symbols/config**:
  - Schema: `Lastlog2(Name TEXT PRIMARY KEY, Time INTEGER, TTY TEXT, RemoteHost TEXT, Service TEXT)`.
  - Rows include:
    - Fully populated (`user1`),
    - Zero time + nulls (`user2`),
    - Time-only (`user3`),
    - Target user with tty/host (`root`),
    - Host without tty (`user5`).
- **Dependencies**:
  - SQLite SQL dialect and `sqlite3` CLI import.
- **Integration role**:
  - Shared fixture consumed by both `checkuser` and `json_mode`, enabling consistent backend test data.
- **Risks / fragility**:
  - Hardcoded epoch (`1706543115`) assumes stable timezone formatting behavior (mitigated by test scripts setting `TZ=GMT`).
  - Table name/casing must match what `lslogins` expects for `lastlog2`.
- **Study notes**:
  - Good fixture coverage for null/zero edge cases; only `root` is queried in current scripts, so some inserted rows are latent coverage for future tests.

## FILE: `sources/base-system/util-linux/tests/ts/lslogins/json_mode`
- **Purpose**: Same `lastlog2` read-path test as `checkuser`, but verifies JSON output mode.
- **Important symbols/config**:
  - Shares setup, capability gate, DB creation, and deterministic timezone (`TZ=GMT`).
  - Same core query/filter/fields:
    - `--output USER,LAST-LOGIN,LAST-TTY,LAST-HOSTNAME`
    - `--time-format iso`
    - `--logins=root`
  - Key variant: `--json`.
- **Dependencies**:
  - Same as `checkuser`: `bash`, `sqlite3`, `grep`, `lslogins`, harness functions, shared SQL fixture.
- **Integration role**:
  - Ensures output serializer parity between text and JSON modes for `lastlog2`-sourced fields.
- **Risks / fragility**:
  - Same version-string and cleanup concerns as `checkuser`.
  - JSON key ordering/format expectations may be sensitive if harness compares exact text rather than semantic JSON.
- **Study notes**:
  - Useful paired test with `checkuser` for detecting regressions isolated to formatting layer vs data retrieval layer.

