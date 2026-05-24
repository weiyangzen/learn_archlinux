# Research: sources/base-system/shadow/tests/cktools/grpck/37_grpck_invalid_option/grpck.test

Source group: `group-004945-3acf90d6a963`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/37_grpck_invalid_option/config.txt`
- **Purpose**
  - Declarative test fixture input for the `grpck` invalid-option case; defines synthetic users/group memberships used by `change_config` in the test harness.
- **Important symbols/configuration**
  - Commented password notes:
    - `# no testsuite password`
    - `# root password: rootF00barbaz`
    - `# myuser password: myuserF00barbaz`
  - Fixture directives (plain-English DSL-like lines), including intentionally asymmetric membership/admin placement:
    - user `foo` in `users` only in `/etc/group`
    - user `foo` in `tty` only in `/etc/gshadow`
    - user/admin combinations for `floppy`, `disk`, `fax`, `cdrom` (with `cdrom` only in `/etc/gshadow`)
- **Dependencies**
  - Consumed indirectly by shared test tooling (`change_config` from `../../../common/config.sh`), not by `grpck` directly.
- **Integration role**
  - Provides non-trivial `/etc/group` and `/etc/gshadow` state so the test can verify that an invalid CLI option exits early and does not mutate account files.
- **Risks**
  - The mini-language is implicit; malformed lines or parser changes in common tooling could invalidate fixture setup without obvious local errors.
  - Asymmetric group/gshadow entries could trigger unrelated behavior if setup/cleanup fails.
- **Study notes**
  - This file is about **environment shape**, not expected output; compare expectations live in `grpck.test` + `data/usage.out`.

---

### `sources/base-system/shadow/tests/cktools/grpck/37_grpck_invalid_option/grpck.test`
- **Purpose**
  - End-to-end shell test verifying `grpck --invalid`:
    1. returns exit status `1`,
    2. prints the expected usage text,
    3. leaves passwd/group/shadow/gshadow unchanged.
- **Important symbols/configuration**
  - `set -e`: fail-fast for unexpected command failures.
  - Harness imports: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle controls:
    - `save_config`, `change_config`, `restore_config`
    - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup-on-exit.
  - Core assertions:
    - capture stderr to `tmp/usage.out`
    - explicit status capture via `&& exit 1 || { status=$?; }`
    - `test "$status" = "1"`
    - `diff -au data/usage.out tmp/usage.out`
    - file integrity checks via `../../../common/compare_file.pl` across `/etc/{passwd,group,shadow,gshadow}`.
- **Dependencies**
  - External binary under test: `grpck`.
  - Shared harness scripts and Perl comparator in `tests/common`.
  - Golden output file: `data/usage.out`.
  - Writable `tmp/` path.
- **Integration role**
  - Negative CLI-path regression test inside shadow’s `cktools/grpck` suite; ensures argument parsing fails cleanly and safely (no account DB side effects).
- **Risks**
  - Exit-code assumption is strict (`1` only); upstream behavior changes (different nonzero) will fail test.
  - Usage text diff is exact; minor wording/format changes can cause brittle failures.
  - Test depends on cleanup trap correctness to avoid polluting system-like files in test env.
- **Study notes**
  - The `&& exit 1 || ...` pattern intentionally turns a successful `grpck --invalid` into test failure, while preserving real failure code for assertion.
  - Good example of combining behavioral assertion (stderr/status) with state-preservation checks.

