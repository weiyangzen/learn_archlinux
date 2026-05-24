# Research: sources/base-system/shadow/tests/log/faillog/04_faillog_multiple/config/etc/gshadow

Source group: `group-006318-b476580dfd31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/04_faillog_multiple/config/etc/group`

- **Purpose**: Test fixture for UNIX group database in a `faillog` multi-user scenario.
- **Important symbols/configuration**:
  - Standard `/etc/group` format: `name:x:GID:members`.
  - Includes many system groups plus test-relevant regular groups/users (`foo`, `users`, `adm`, `lp`, `fax`, `floppy`).
  - `foo` appears both as a member of multiple groups and as its own primary group (`foo:x:1000:`).
- **Dependencies**:
  - Must align with `passwd` GIDs and `gshadow` group names.
  - Consumed by libc/NSS/group parsing in shadow test environment.
- **Integration role**:
  - Provides supplemental group membership context for accounts involved in login/failure logging tests.
- **Risks**:
  - Membership inconsistencies vs `gshadow` can be intentional for robustness testing but may mask expectations if not documented.
- **Study notes**:
  - Track `foo` and system-group memberships; they are likely central to “multiple account” behavior under test.

## `sources/base-system/shadow/tests/log/faillog/04_faillog_multiple/config/etc/gshadow`

- **Purpose**: Secure group metadata fixture corresponding to the same test environment.
- **Important symbols/configuration**:
  - `/etc/gshadow` format: `group:passwd:admins:members`.
  - Mostly `*` locked group passwords; some entries use `x` (`crontab`, `Debian-exim`), indicating non-uniform states.
  - Notable admin/member assignments: `fax:*:foo:foo`, `cdrom:*:foo:foo`, `tty:*::foo`.
- **Dependencies**:
  - Must be name-synchronized with `/etc/group`; semantics depend on shadow group handling.
- **Integration role**:
  - Exercises group-shadow parsing paths alongside plain group data.
- **Risks**:
  - Divergences from `/etc/group` membership (e.g., `tty`) can cause ambiguous effective membership expectations if test logic assumes strict parity.
- **Study notes**:
  - Compare per-group member/admin fields against `/etc/group` when debugging test outcomes.

## `sources/base-system/shadow/tests/log/faillog/04_faillog_multiple/config/etc/passwd`

- **Purpose**: Core account list fixture for login/faillog-related tests.
- **Important symbols/configuration**:
  - `/etc/passwd` format with system users plus test users: `foo` (UID 1000), `bar` (1001), `baz` (1002).
  - Shell/home diversity (`/bin/sh`, `/bin/bash`, `/bin/false`) and service accounts (`Debian-exim`, `www-data`, etc.).
  - Primary UID/GID mappings provide identity basis for faillog records.
- **Dependencies**:
  - Must correspond to `/etc/shadow` entries for password state and to `/etc/group` for supplementary membership.
- **Integration role**:
  - Likely the principal source enumerated by `faillog` tests to validate behavior across multiple local accounts.
- **Risks**:
  - Missing/locked/inactive password states (defined in shadow) may alter login eligibility and therefore expected faillog updates.
- **Study notes**:
  - Focus on `foo/bar/baz` differences; they appear intentionally set up for varied authentication outcomes.

## `sources/base-system/shadow/tests/log/faillog/04_faillog_multiple/config/etc/shadow`

- **Purpose**: Password-aging and authentication-state fixture paired with `passwd`.
- **Important symbols/configuration**:
  - `/etc/shadow` format with mixed password markers:
    - `root` has hash (`$1$...`).
    - Many system accounts are `*` (non-login).
    - `bar` and `Debian-exim` are `!` (locked).
    - Test users `foo:a` and `baz:b` use simple plaintext-like placeholders (test-only style).
  - Aging fields are mostly consistent (`12977:0:99999:7`), with root using `12991`.
- **Dependencies**:
  - Account names must match `/etc/passwd`; consumed by PAM/shadow auth paths.
- **Integration role**:
  - Defines which users can authenticate and how, directly affecting failure/success logging behavior.
- **Risks**:
  - Weak credential placeholders are unsafe outside test fixtures.
  - Different lock markers (`*` vs `!`) may trigger distinct code paths; expected behavior must account for this.
- **Study notes**:
  - For faillog analysis, map each account to auth state class: hashed-valid, locked, disabled, or test-password.

