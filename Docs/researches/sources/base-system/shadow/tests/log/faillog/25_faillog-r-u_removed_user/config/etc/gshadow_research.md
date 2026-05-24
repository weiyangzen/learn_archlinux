# Research: sources/base-system/shadow/tests/log/faillog/25_faillog-r-u_removed_user/config/etc/gshadow

Source group: `group-006390-a3d8eba19023`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/25_faillog-r-u_removed_user/config/etc/group`
- **Purpose**: Group database fixture for a `shadow` test case (`faillog -r -u` scenario).
- **Important symbols/config**: Standard `/etc/group` 4-field format (`name:x:GID:members`), mostly Debian-like system groups plus local group `foo:x:1000:`.
- **Notable entries**:
  - `adm`, `lp`, `fax`, `floppy`, `users` include `foo` as supplemental member.
  - `bar`/`baz` are **not** present as group names despite users existing in `passwd`.
- **Dependencies/integration**: Must align with `/etc/gshadow` names/GIDs and with `/etc/passwd` primary GIDs for account/group resolution during test execution.
- **Risks/study notes**: Missing GID definitions for user primary groups (1001/1002) and member mismatches vs `gshadow` are likely intentional edge conditions; tools may warn or behave differently when databases are inconsistent.

## `sources/base-system/shadow/tests/log/faillog/25_faillog-r-u_removed_user/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture paired with `/etc/group`.
- **Important symbols/config**: `/etc/gshadow` format (`group:passwd:admins:members`), mostly `*`/`x` locked group passwords; admin/member lists set for selected groups.
- **Notable entries**:
  - `tty:*::foo` and `users:*::` diverge from `/etc/group` membership.
  - `fax:*:foo:foo`, `cdrom:*:foo:foo` include `foo` in both admin/member fields.
- **Dependencies/integration**: Parsed together with `/etc/group`; name parity exists, but membership parity is not strict in this fixture.
- **Risks/study notes**: Divergent member/admin data can expose precedence/merge behavior in account-management utilities and is useful for negative/robustness testing.

## `sources/base-system/shadow/tests/log/faillog/25_faillog-r-u_removed_user/config/etc/passwd`
- **Purpose**: Account identity fixture for the test environment.
- **Important symbols/config**: `/etc/passwd` 7-field entries (`user:x:UID:GID:gecos:home:shell`); includes system accounts and local users `foo` (1000), `bar` (1001), `baz` (1002).
- **Notable entries**:
  - `bar`/`baz` use primary GIDs 1001/1002, but corresponding groups are absent in `/etc/group`.
  - Service-style shells (`/bin/false` for `Debian-exim`) and typical system paths are present.
- **Dependencies/integration**: Must map to `/etc/shadow` for auth state and `/etc/group` for group resolution during `faillog`-related user lookups.
- **Risks/study notes**: Missing primary-group definitions create intentionally imperfect NSS data, useful to test behavior when user records exist but group records were removed or not synchronized.

## `sources/base-system/shadow/tests/log/faillog/25_faillog-r-u_removed_user/config/etc/shadow`
- **Purpose**: Authentication/aging fixture corresponding to `/etc/passwd`.
- **Important symbols/config**: `/etc/shadow` fields include password hash/status and aging (`lastchg:min:max:warn...`).
- **Notable entries**:
  - `root` has a real hash; many system accounts use `*` (non-login), `bar`/`Debian-exim` use `!` (locked).
  - Test users have simple placeholders: `foo:a`, `baz:b`.
- **Dependencies/integration**: Usernames should match `/etc/passwd` exactly (they do here), enabling password-state handling in user/account tooling.
- **Risks/study notes**: Mixed lock/hash states support coverage of account accessibility branches; weak/plain-like placeholders (`a`, `b`) indicate fixture-only data, not production-safe credentials.

