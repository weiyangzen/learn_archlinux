# Research: sources/base-system/shadow/tests/log/faillog/01_faillog_no_faillog/faillog.test

Source group: `group-006307-92327e0e6af4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/01_faillog_no_faillog/config.txt`

### Purpose
Defines required precondition for the test scenario: account `foo` must exist with UID `1000`.

### Important Symbols / Configuration
- `user foo exists, UID 1000`: declarative fixture input consumed by the shared test harness/config tooling.

### Dependencies
- Depends on the surrounding test framework’s ability to parse/apply this config file.
- Indirectly depends on system user management state in the test environment.

### Integration Role
Provides deterministic user-state setup so the paired `faillog.test` can focus on missing `/var/log/faillog` behavior instead of account provisioning.

### Risks
- If fixture parsing changes or user provisioning fails, test may fail for unrelated reasons.
- Hardcoded UID/user can conflict with environment assumptions if isolation is weak.

### Study Notes
- Keep this aligned with harness grammar and fixture semantics used in sibling tests.
- Useful as a minimal “identity precondition” file pattern.

---

## `sources/base-system/shadow/tests/log/faillog/01_faillog_no_faillog/faillog.test`

### Purpose
Validates `faillog` behavior when `/var/log/faillog` is missing:
1. command must fail with exit status `1`,
2. stderr must match expected usage/error text,
3. command must **not** recreate `/var/log/faillog`.

### Important Symbols / Configuration
- `set -e`: fail-fast shell behavior.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports shared helpers (`save_config`, `change_config`, `restore_config`, `log_start`, `log_status`).
- `trap '... restore_config; touch /var/log/faillog' 0`: cleanup/restore on exit; initially marks failure unless explicitly cleared.
- `faillog 2>tmp/faillog.err && exit 1 || { status=$?; }`: captures expected non-zero exit without aborting script.
- `diff -au data/faillog.err tmp/faillog.err`: strict stderr golden-file check.
- `test ! -f /var/log/faillog`: core assertion that file is not auto-created.

### Dependencies
- External binary: `faillog`.
- Files/dirs: `tmp/`, `data/faillog.err`, `/var/log/faillog`.
- Shared test infrastructure in `../../../common/`.

### Integration Role
Regression/behavior test in shadow’s logging suite ensuring safe failure semantics when required log file is absent, and guarding against unintended side effects (implicit file creation).

### Risks
- Writes to real `/var/log/faillog`; requires permissions and good isolation.
- Global file manipulation can interfere with concurrent tests on non-isolated systems.
- Golden stderr comparison is brittle if message wording changes (even harmlessly).
- Trap uses exit-code-agnostic “FAILURE” logging until success path clears trap; abrupt exits rely on trap correctness.

### Study Notes
- Pattern demonstrates controlled handling of expected command failure under `set -e`.
- Cleanup strategy intentionally recreates `/var/log/faillog` at end to avoid persistent host damage.
- Good example of combining exit-code, output, and side-effect assertions in one test.

