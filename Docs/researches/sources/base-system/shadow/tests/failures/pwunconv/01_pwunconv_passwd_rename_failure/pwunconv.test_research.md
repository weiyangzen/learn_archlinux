# Research: sources/base-system/shadow/tests/failures/pwunconv/01_pwunconv_passwd_rename_failure/pwunconv.test

Source group: `group-005450-dc247a9eb40a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/pwunconv/01_pwunconv_passwd_rename_failure/config.txt`

- **Purpose**
  - Defines minimal test fixture input for account database state: one group entry (`foo`, GID `1000`).

- **Important symbols / configuration**
  - `group foo, GID 1000`: declarative seed data consumed by the test harness’s config generation flow.

- **Dependencies**
  - Indirectly depends on shared test framework logic (via `save_config`/`change_config` in the `.test` script) to translate this text into concrete files under `config/etc/*`.

- **Integration role**
  - Provides stable baseline group data so the failure-path test can verify `pwunconv` does **not** corrupt or alter `/etc/group` when `/etc/passwd` update fails.

- **Risks**
  - Very minimal fixture; may miss edge cases (multiple groups, unusual GIDs, formatting variants).
  - If parser expectations in common tooling change, this compact format could break silently.

- **Study notes**
  - Track where this mini-DSL is parsed (likely in shared test helpers) to understand what other directives are available and how fixture files are materialized.

---

### `sources/base-system/shadow/tests/failures/pwunconv/01_pwunconv_passwd_rename_failure/pwunconv.test`

- **Purpose**
  - Negative-path integration test ensuring `pwunconv` reports and handles a `/etc/passwd` write/rename failure correctly.

- **Important symbols / configuration**
  - `set -e`: fail fast on unexpected command failures.
  - `log_start`, `log_status`: standardized test logging.
  - `save_config` / `change_config` / `restore_config`: setup and teardown of test account files.
  - `trap '... restore_config' 0`: guarantees cleanup and failure logging on exit.
  - `LD_PRELOAD=../../../common/rename_failure.so` + `FAILURE_PATH=/etc/passwd`: fault injection; forces rename/write failure specifically for passwd target.
  - Expected exit status check: `test "$status" = "3"`.
  - Error output oracle: `diff -au data/pwunconv.err tmp/pwunconv.err`.
  - Post-condition integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

- **Dependencies**
  - Shared shell helpers: `../../../common/config.sh`, `../../../common/log.sh`.
  - Fault injector shared object: `../../../common/rename_failure.so`.
  - Comparator utility: `../../../common/compare_file.pl`.
  - Golden stderr file: `data/pwunconv.err`.
  - Runtime `pwunconv` binary in PATH/environment.

- **Integration role**
  - Part of `shadow` test suite failure scenarios for `pwunconv`; validates error code contract (`3`), user-facing error text, and no partial mutation of account databases.

- **Risks**
  - Relies on exact stderr text; can be brittle across localization/message wording changes.
  - Exit code contract (`3`) is hardcoded; upstream behavior changes will fail test even if semantics are acceptable.
  - `LD_PRELOAD`-based injection may behave differently across libc/linker/security environments.
  - Uses real `/etc/*` paths in test context; depends heavily on harness isolation/sandboxing correctness.

- **Study notes**
  - Compare sibling `pwunconv` failure tests to map full exit-code/error-message matrix.
  - Inspect `rename_failure.so` implementation to confirm failure timing (rename vs open/write path).
  - Verify how `change_config` redirects or virtualizes `/etc` to avoid host-side side effects.

