# Research: sources/base-system/util-linux/tests/ts/logger/journald

Source group: `group-009455-84c310a786ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/ts/logger/errors`

- **Purpose**: Exercises `logger` error-handling and edge cases (invalid priority/socket, whitespace in IDs/tags/msgid, truncation with `--size`, TCP mode, multiline input) while still capturing emitted socket payloads.
- **Important symbols/config**:
  - `TS_TOPDIR`, `TS_DESC="errors"`, `ts_init/ts_finalize` test harness lifecycle.
  - Deterministic env: `TZ=GMT`, `LOGGER_TEST_TIMEOFDAY`, `LOGGER_TEST_HOSTNAME`, `LOGGER_TEST_GETPID`.
  - Temp socket path via `mktemp`, capture file `SOCKIN`, background socket collector from `ts_init_socket_to_file`.
  - Helpers: `logger_fun` (argv-based) and `logger_printf` (stdin/multiline payload).
- **Dependencies**:
  - Harness: `functions.sh`, `ts_*` functions, `TS_HELPER_LOGGER`.
  - External tools: `socat`, `mktemp`, shell job control (`kill`, `wait`).
- **Integration role**:
  - Validates CLI parsing + protocol formatting behavior under invalid/borderline inputs.
  - Captures both command stderr/exit code and raw socket output, so regressions can be detected at API and wire-format levels.
- **Risks / fragility**:
  - Timing sensitivity (`sleep 1` before shutting down socket collector).
  - Depends on `socat` behavior and Unix socket availability.
  - Uses unquoted variable expansions in some command args (`$DEVLOG`) that assume no spaces.
- **Study notes**:
  - `errors` intentionally mixes expected-failure and expected-success cases; `ret:` lines are critical assertions data.
  - “check_socket” subtest is the aggregation point for all prior emitted traffic.

## `sources/base-system/util-linux/tests/ts/logger/formats`

- **Purpose**: Verifies output formatting modes (`rfc3164`, `rfc5424` variants, octet counting) and comprehensive facility/level priority mapping.
- **Important symbols/config**:
  - `TS_DESC="formats"`, same deterministic logger env overrides as other tests.
  - `logger_fun` uses `--no-act --stderr` and appends `ret:` to `TS_ERRLOG` (intentional: keep control data in stderr stream).
  - Subtests: `rfc5424=notime`, `rfc5424=nohost`, `--msgid`, `--octet-count`, plus nested priority loops over facilities and severities.
- **Dependencies**:
  - Harness (`functions.sh`, `ts_*`), `TS_HELPER_LOGGER`, socket collector from `ts_init_socket_to_file`.
  - Standard shell features including brace expansion `local{0..7}`.
- **Integration role**:
  - Acts as protocol-compatibility coverage for syslog formats and priority encoding matrix.
  - Provides broad regression guard when formatting code or priority parser changes.
- **Risks / fragility**:
  - Large priority matrix may be slower/noisier; failures can be verbose.
  - Socket shutdown still uses fixed delay and process signaling.
- **Study notes**:
  - Good reference file for expected mode combinations and option spellings.
  - `octen` tag name looks intentional as a short literal, not a typo impacting behavior.

## `sources/base-system/util-linux/tests/ts/logger/journald`

- **Purpose**: Minimal capability and behavior check for `--journald` mode, including stdin field parsing and non-fatal handling with bad socket path plus `--no-act`.
- **Important symbols/config**:
  - Feature gate: `if ! ... --help | grep -q journald; then ts_skip "unsupported"; fi`.
  - Feeds structured key/value lines via `printf` pipe: `MESSAGE_ID=...`, `MESSAGE=...`.
  - Invocation: `-u /bad/boy --no-act --journald --stderr`, then records `ret:`.
- **Dependencies**:
  - Harness and `TS_HELPER_LOGGER`; no `socat` requirement here.
  - `grep` for runtime capability detection.
- **Integration role**:
  - Ensures test suite adapts across builds with/without journald support.
  - Validates CLI path for journald input framing without requiring a live journal socket.
- **Risks / fragility**:
  - Help-text probing (`grep journald`) can break if help wording changes.
  - Very narrow coverage: one payload shape, no deep field validation.
- **Study notes**:
  - This is a compatibility smoke test, not full journald protocol conformance testing.

## `sources/base-system/util-linux/tests/ts/logger/options`

- **Purpose**: Covers option parsing combinations, especially `--id/-i`, `--file/-f`, `--skip-empty/-e`, and `--prio-prefix` behavior with prepared input files.
- **Important symbols/config**:
  - Generates fixture files in `TS_OUTDIR`: simple lines, empty-line variant, priority-prefixed input (`<66> prio_prefix`).
  - `tests_array` encodes subtest name + option string pairs (portable workaround instead of associative arrays).
  - `logger_fun` runs `-u $DEVLOG --stderr --no-act` and records `ret:` into `TS_ERRLOG`.
  - Loop splits each `name:options` entry and executes per-subtest.
- **Dependencies**:
  - Harness + `TS_HELPER_LOGGER`.
  - Socket collector lifecycle (`mktemp`, `ts_init_socket_to_file`, `kill/wait/cat`).
- **Integration role**:
  - Regression net for command-line interface semantics and file-input handling.
  - Complements format/error tests by focusing on option interaction rather than protocol modes.
- **Risks / fragility**:
  - Option strings are expanded unquoted (`$options`), relying on controlled test inputs.
  - Uses shell brace expansion for file content generation; assumes compatible shell behavior.
- **Study notes**:
  - `tests_array` pattern is reusable for compact subtest tables in POSIX-ish bash environments.
  - The `check_socket` tail step is required to materialize all emitted frames into harness outputs for assertions.

