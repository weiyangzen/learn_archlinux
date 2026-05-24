# Research: sources/base-system/shadow/tests/passwd/21_passwd_user_change_password_other_user/passwd.test

Source group: `group-006899-e92dd051110a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/passwd/21_passwd_user_change_password_other_user/passwd.test`

**Purpose**
- Regression test for `shadow`’s `passwd` behavior when a non-root user (`foo`) attempts to change another user’s password (`foo1`).
- Verifies the operation fails, returns expected status, emits expected error text, and does not mutate account databases.

**Important symbols / configuration**
- `set -e`: fail-fast script behavior (except where failure is intentionally captured).
- `log_start`, `log_status` from `../../common/log.sh`: standardized test lifecycle logging.
- `save_config`, `change_config`, `restore_config` from `../../common/config.sh`: snapshot/prepare/restore test environment.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: cleanup + failure reporting on any premature exit.
- Intentional failure capture block:
  - `su -l foo -c "passwd foo1" 2>tmp/passwd.err && exit 1 || { status=$?; }`
  - Ensures test fails if command unexpectedly succeeds; otherwise stores failure exit code.

**Dependencies**
- Shell and core utilities: `sh`, `su`, `passwd`, `diff`, `cat`, `rm`, `test`.
- Test harness scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Fixture files:
  - Expected stderr: `data/passwd.err`
  - Baseline account files: `config/etc/{passwd,group,shadow,gshadow}`
- Writable temp path: `tmp/passwd.err`.

**Integration role**
- Part of `shadow/tests/passwd` permission/authorization coverage.
- Asserts both functional correctness (denial + exit status `1`) and state integrity (no writes to `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`).

**Risks / fragility**
- Test text comparison (`diff` against `data/passwd.err`) is locale/message-format sensitive.
- Requires `su` and user fixtures (`foo`, `foo1`) to exist per harness setup; environment drift can cause false failures.
- Uses fixed temp filename (`tmp/passwd.err`), which could conflict under parallel execution unless isolated per test runner.
- `set -e` + compound command logic is subtle; future edits can accidentally alter failure-capture semantics.

**Study notes**
- The test name/path says “other user”, while `log_start` message says “root can change her password”; this appears inconsistent and worth verifying as a possible stale copy string.
- Key verification pattern in this suite: `attempt -> assert status -> assert stderr -> assert file immutability -> restore config`.

