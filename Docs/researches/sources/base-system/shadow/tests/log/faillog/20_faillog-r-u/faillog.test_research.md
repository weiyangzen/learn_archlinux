# Research: sources/base-system/shadow/tests/log/faillog/20_faillog-r-u/faillog.test

Source group: `group-006369-ac83c4a8da79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/20_faillog-r-u/config.txt`
- **Purpose**: Declares prerequisite test state: user `foo` must exist with UID `1000`.
- **Important symbols/config**: Single requirement line, likely consumed by test harness/setup validation.
- **Dependencies**: System account database (`/etc/passwd` or equivalent NSS source).
- **Integration role**: Ensures `faillog` output is stable for at least one known user during test execution.
- **Risks**: If UID/user mapping differs across environments, expected output matching may fail.
- **Study notes**: This file is metadata, not executable logic; interpret it as a fixture contract.

### `sources/base-system/shadow/tests/log/faillog/20_faillog-r-u/faillog.test`
- **Purpose**: End-to-end test for `faillog -r -u <user>` behavior, specifically that resetting one user (`baz`) still leaves expected report entries.
- **Important symbols/config**:
  - `set -e`: fail fast on command errors.
  - `. ../../../common/config.sh` and `. ../../../common/log.sh`: shared harness utilities (`save_config`, `restore_config`, `change_config`, `log_start`, `log_status`).
  - `trap '... restore_config' 0`: cleanup on exit/failure.
  - `> /var/log/faillog`: reinitializes faillog file.
  - `faillog -r -u baz`: target operation under test.
  - `cut -c-28 ...` + `diff -au data/faillog.list ...`: asserts formatted user list prefix against golden file.
- **Dependencies**:
  - Commands: `faillog`, `cut`, `diff`, shell coreutils.
  - Local files/scripts: `login.exp`, `data/faillog.list`, `tmp/` directory.
  - Privileged/system paths: `/var/log/faillog`.
- **Integration role**: Regression test in shadow’s logging test suite; validates user-scoped reset behavior and report formatting at least in leading columns.
- **Risks**:
  - Modifies real `/var/log/faillog`; comment says this file “will not be restored”.
  - Environment-sensitive output formatting (locale/version differences).
  - Requires sufficient privileges and presence/behavior of `login`.
  - `bar`/`baz` account assumptions are external to this file.
- **Study notes**: Assertion only checks first 28 chars, so trailing columns are intentionally ignored.

### `sources/base-system/shadow/tests/log/faillog/20_faillog-r-u/login.exp`
- **Purpose**: Generates failed login attempts for a specified user by automating `login` interaction with a bad password.
- **Important symbols/config**:
  - Arg handling: default user `foo` if no arg.
  - `timeout`/`expect_after default ... exit 1`: hard-fail on unexpected interaction or timeout.
  - `spawn /bin/bash` then prompt expectation `"# "` before running `login $user`.
  - Expects `Password:` then sends `badpass`, expects return to `login: ` prompt.
- **Dependencies**:
  - `/usr/bin/expect`.
  - `login` command and its prompt strings.
  - Shell prompt expected to be `# ` (root-like prompt).
- **Integration role**: Fault-injection helper used by `faillog.test` to populate faillog entries for `foo`, `bar`, and `baz`.
- **Risks**:
  - Prompt-string brittleness (`# `, `Password:`, `login:` must match exactly).
  - Two timeout blocks; second effectively overrides first (possible leftover redundancy).
  - Terminal/login behavior can vary by distro/PAM configuration.
- **Study notes**: This script validates interaction flow minimally; it does not inspect PAM messages, only prompt transitions.

