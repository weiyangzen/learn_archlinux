# Research: sources/base-system/shadow/tests/failures/pwck/01_pwck_system_passwd_open_failure/config.txt

Source group: `group-005408-ce0d92cc398f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/pwck/01_pwck_system_passwd_open_failure/config.txt`

- **Purpose**
  - Minimal fixture input for this failure test case; defines one group entry (`foo`, GID `1000`) used when test config files are generated/applied.
- **Important symbols/config**
  - `group foo, GID 1000`: declarative test-data line consumed by the shared test config tooling (from `common/config.sh` flow).
- **Dependencies**
  - Indirectly depends on whatever parser/translator `change_config` uses to build `config/etc/*` files.
- **Integration role**
  - Supplies deterministic baseline account database content so the test can assert that `pwck` failure-on-open does **not** mutate `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Risks**
  - Very sparse fixture: may miss edge cases in group parsing or multi-entry interactions.
  - If parser semantics change, this shorthand line could silently map differently.
- **Study notes**
  - Check sibling `config/etc/*` outputs (generated or committed) to confirm how this line materializes in real files.
  - Useful as a “known-minimal state” fixture for negative-path tests.

### `sources/base-system/shadow/tests/failures/pwck/01_pwck_system_passwd_open_failure/pwck.test`

- **Purpose**
  - Verifies `pwck` error handling when `/etc/passwd` cannot be opened for read/write, including exit status and emitted error text, while ensuring no database file is modified.
- **Important symbols/config**
  - `LD_PRELOAD=.../open_RDWR_failure.so` + `FAILURE_PATH=/etc/passwd`: injects deterministic open failure.
  - Expected exit code: `3` (`test "$status" = "3"`).
  - Expected stderr content checked by `diff -au data/pwck.err tmp/pwck.err`.
  - Safety/cleanup flow: `save_config`, `change_config`, `restore_config`, and `trap ... 0`.
- **Dependencies**
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Failure shim: `../../../common/open_RDWR_failure.so`.
  - File comparator: `../../../common/compare_file.pl`.
  - Golden output file: `data/pwck.err`.
  - Runtime tool under test: `pwck`.
- **Integration role**
  - Part of the Shadow suite’s failure-path coverage for `pwck`; validates contract for system file access failure behavior (status + message + non-mutation).
- **Risks**
  - Exit-code assertion (`3`) is strict; upstream behavior changes could break test despite acceptable semantics.
  - `LD_PRELOAD`-based fault injection can be environment-sensitive (loader behavior, platform, hardening flags).
  - `set -e` with `&& exit 1 || { status=$?; }` is subtle; control-flow readability and shell-compat risks.
- **Study notes**
  - Track how `open_RDWR_failure.so` decides failure mode to confirm this test targets the intended syscall path.
  - Compare with other `pwck` failure tests to map exit-code taxonomy and ensure consistency.
  - Trap pattern is robust: failure defaults to `FAILURE` log and config restore unless explicit success path clears trap.

