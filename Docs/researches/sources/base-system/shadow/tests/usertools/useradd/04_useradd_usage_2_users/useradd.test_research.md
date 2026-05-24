# Research: sources/base-system/shadow/tests/usertools/useradd/04_useradd_usage_2_users/useradd.test

Source group: `group-007709-955721b77086`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/04_useradd_usage_2_users/config.txt`

**Purpose**
- Describes the pre-test account/group state fixture for a `useradd` usage-error test case.
- Documents expected existing users/password context and nuanced group membership/admin relationships for `foo`.

**Important Symbols / Configuration**
- Commented credential notes:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- Group-state declarations for `foo`:
  - Member of `users` only in `/etc/group`
  - Member of `tty` only in `/etc/gshadow`
  - Member of `floppy`
  - Admin of `disk`
  - Admin + member of `fax`
  - Admin + member of `cdrom` only in `/etc/gshadow`

**Dependencies**
- Consumed indirectly by test harness/config setup (`save_config`, `change_config`, fixture files under `config/etc/*`).
- Depends on shadow test infrastructure conventions for representing split state between `/etc/group` and `/etc/gshadow`.

**Integration Role**
- Provides edge-case baseline data so the test can verify `useradd` failure handling does **not** mutate account/group databases.
- Helps ensure both membership and admin fields survive unchanged across failure paths.

**Risks**
- Split declarations like “only in `/etc/group`” or “only in `/etc/gshadow`” are fragile and easy to misread; fixture drift can cause false failures.
- Plaintext password hints in comments are test-only but could be mishandled if copied into non-test contexts.

**Study Notes**
- Key learning target is group/gshadow consistency behavior under failed `useradd` invocation.
- The fixture is intentionally irregular to catch unintended normalization/writes.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/04_useradd_usage_2_users/useradd.test`

**Purpose**
- Validates that `useradd` invoked incorrectly with multiple login names (`bin nobody`) prints usage text, exits with status `2`, and leaves system account files unchanged.

**Important Symbols / Configuration**
- `set -e`: strict fail-fast behavior.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core negative test:
  - `useradd -f 12 bin nobody 2>tmp/usage.out`
  - expects command failure and captures `status`
  - checks `test "$status" = "2"`
- Output verification:
  - `diff -au data/usage.out tmp/usage.out`
- State immutability checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`

**Dependencies**
- Shell utilities: `diff`, `cat`, `rm`, `test`.
- Test framework scripts/functions in `../../../common/`.
- Golden files:
  - `data/usage.out`
  - `config/etc/{passwd,group,shadow,gshadow}`
- Runtime permission/environment capable of invoking `useradd` and reading system account DB files.

**Integration Role**
- Regression guard for CLI argument validation path in `useradd`.
- Ensures user-facing usage diagnostics and exit code contract remain stable.
- Ensures failure path has no side effects on identity databases.

**Risks**
- Usage-text diff is brittle across localization/version/formatting changes.
- Hardcoded expected exit code (`2`) may vary if upstream behavior changes.
- Test assumes controlled environment and deterministic stderr formatting.
- Writing/reading live `/etc/*` in tests can be risky outside isolated test envs.

**Study Notes**
- The `&& exit 1 || { status=$?; }` pattern explicitly asserts failure and captures non-zero status.
- Combination of message diff + file immutability checks makes this both interface and side-effect validation.
- Trap strategy guarantees cleanup/restoration on unexpected failure.

