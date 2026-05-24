# Research: sources/base-system/shadow/tests/failures/grpck/04_grpck_gshadow_open_failure/grpck.test

Source group: `group-005335-c881080353f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — baseline group fixture

- **Purpose**: Defines a minimal local group database fixture for the test case (`group foo, GID 1000`), likely used as an expected/static input state.
- **Important symbols/configuration**:
  - Single group entry: `foo` with `GID 1000`.
  - No members listed; intentionally minimal to isolate gshadow-open failure behavior.
- **Dependencies**:
  - Consumed by the test harness setup (`save_config`/`change_config`) indirectly via fixture copying.
- **Integration role**:
  - Serves as known-good reference data so the test can focus on I/O failure handling rather than parsing complexity.
- **Risks**:
  - Very sparse fixture may miss edge cases (multiple groups, members, malformed entries).
  - If fixture-to-runtime mapping changes in harness scripts, this file could silently stop influencing test behavior.
- **Study notes**:
  - Cross-check how `change_config` maps `config.txt` and `config/etc/*` into runtime paths.
  - Verify whether this fixture is used directly or only as metadata alongside `config/etc/group`.

## `grpck.test` — failure-path regression for gshadow open errors

- **Purpose**: Validates that `grpck` reports an error and exits with status `3` when local `gshadow` cannot be opened.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - Harness imports: `../../../common/config.sh`, `../../../common/log.sh`.
  - Failure injection:  
    - `LD_PRELOAD=../../../common/open_RDWR_failure.so`  
    - `FAILURE_PATH=data/gshadow`
  - Invocation under test: `grpck data/group data/gshadow`.
  - Expected exit status: `3`.
  - Expected stderr comparison: `diff -au data/grpck.err tmp/grpck.err`.
  - System file integrity checks after run: compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*`.
- **Dependencies**:
  - Shared test utilities (`config.sh`, `log.sh`, `compare_file.pl`).
  - Dynamic preload shim (`open_RDWR_failure.so`) to simulate open(2) failure.
  - Expected-output golden file (`data/grpck.err`).
  - `grpck` executable in PATH/build environment.
- **Integration role**:
  - Part of `shadow` failure tests; guards regression in error handling and return-code contract for `grpck`.
  - Confirms failure is reported without mutating account database files.
- **Risks**:
  - `LD_PRELOAD` behavior can vary across environments (libc/linker/security restrictions), causing flaky failures unrelated to `grpck`.
  - `set -e` plus `cmd && exit 1 || { status=$?; }` pattern is subtle; future edits can accidentally break status capture logic.
  - Hardcoded expected stderr can fail on message wording/localization changes even if semantics remain correct.
- **Study notes**:
  - Treat exit code `3` as part of the interface contract for this error class.
  - Review sibling `grpck` failure tests to map full status-code taxonomy and message conventions.
  - Confirm trap flow: default trap marks failure unless explicitly switched off at successful end (`trap '' 0`).

