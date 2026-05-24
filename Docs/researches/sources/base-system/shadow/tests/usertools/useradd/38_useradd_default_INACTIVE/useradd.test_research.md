# Research: sources/base-system/shadow/tests/usertools/useradd/38_useradd_default_INACTIVE/useradd.test

Source group: `group-007845-7bef760889b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/38_useradd_default_INACTIVE/config.txt`

- **Purpose**
  - Defines the initial account/group fixture state used by this test case.
  - Documents expected pre-existing passwords/users and special group membership/admin edge cases for `foo`.

- **Important symbols / configuration**
  - Commented credentials:
    - `root` password: `rootF00barbaz`
    - `myuser` password: `myuserF00barbaz`
  - Group state notes for `foo`:
    - Membership only in `/etc/group`: `users`
    - Membership only in `/etc/gshadow`: `tty`
    - Normal membership: `floppy`
    - Admin-only: `disk`
    - Admin+member: `fax`
    - Admin+member only in `/etc/gshadow`: `cdrom`

- **Dependencies**
  - Consumed by surrounding test harness (`change_config`, fixture setup) rather than directly executed.
  - Tied to expected files under `config/etc/*` and `data/*` used later by comparison checks.

- **Integration role**
  - Provides the fixture contract for this test directory so `useradd -N foo` can be validated against deterministic `/etc/{passwd,group,shadow,gshadow}` results.

- **Risks**
  - Fixture intentionally encodes split/inconsistent group data across `/etc/group` vs `/etc/gshadow`; fragile if helper scripts normalize or reorder entries.
  - Plaintext test passwords in comments are acceptable for test-only data, but risky if copied outside isolated test environments.

- **Study notes**
  - The scenario appears designed to ensure `useradd` behavior is validated even with complex preexisting group/gshadow admin/member combinations.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/38_useradd_default_INACTIVE/useradd.test`

- **Purpose**
  - End-to-end shell test verifying `useradd` applies the default `INACTIVE` value when creating a user without a user-private group (`useradd -N foo`).

- **Important symbols / configuration**
  - `set -e`: fail fast on command errors.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle functions:
    - `save_config`, `change_config`, `restore_config`
    - `log_start`, `log_status`
  - Safety trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Assertions via:
    - `../../../common/compare_file.pl <expected> <actual>`
  - Expected files checked:
    - `data/passwd` vs `/etc/passwd`
    - `config/etc/group` vs `/etc/group`
    - `data/shadow` vs `/etc/shadow`
    - `config/etc/gshadow` vs `/etc/gshadow`

- **Dependencies**
  - External commands: `useradd`, shell builtins.
  - Test harness scripts and Perl comparator in `tests/common`.
  - Fixture files in local `data/` and `config/etc/`.

- **Integration role**
  - One case in the Shadow `usertools/useradd` regression suite, focused on default inactivity behavior plus correct account/group database side effects.

- **Risks**
  - Uses real `/etc/*` paths; requires isolated test environment (container/chroot) to avoid host modification.
  - Exact-file comparison can be brittle with distro-specific formatting/order differences.
  - Trap on EXIT (`0`) handles cleanup, but abrupt external termination could still leave partial state.

- **Study notes**
  - The test validates full database outputs, not just one field, so it doubles as a regression guard for user/group/shadow/gshadow consistency after `useradd -N`.

