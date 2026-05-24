# Research: sources/base-system/shadow/tests/log/faillog/28_faillog-r-a-u_open_range_removed_user/config/etc/gshadow

Source group: `group-006402-21f717af0113`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/28_faillog-r-a-u_open_range_removed_user/config/etc/group`

- **Purpose**: Group database fixture for a `shadow` test scenario around `faillog -r -a -u` with user-range behavior when some users/groups are inconsistent or removed.
- **Important symbols/configuration**:
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - Local user-related entries include `users:x:100:foo` and `foo:x:1000:`.
  - `adm`, `lp`, `fax`, `floppy` include `foo`; `sys`/`lp` include `root`.
  - No group entries for GIDs `1001`/`1002` (used by `bar`/`baz` in `passwd`).
- **Dependencies**: Parsed together with `passwd`/`shadow` and `gshadow` by shadow-utils test tooling.
- **Integration role**: Provides group membership and GID mapping inputs used when selecting users/ranges for faillog operations.
- **Risks**:
  - Missing primary-group definitions for some users can expose edge-case behavior in account iteration.
  - Mismatch with `gshadow` membership can trigger warnings or divergent code paths.
- **Study notes**: Treat this as intentional inconsistency data, not a canonical system group file.

## FILE: `sources/base-system/shadow/tests/log/faillog/28_faillog-r-a-u_open_range_removed_user/config/etc/gshadow`

- **Purpose**: Shadow group metadata fixture paired with `group` to test behavior under partially inconsistent group security data.
- **Important symbols/configuration**:
  - `/etc/gshadow` format: `group:passwd:admins:members`.
  - Most entries use `*` (locked/no direct group password); `crontab` and `Debian-exim` use `x`.
  - Notable mismatches vs `group`: e.g., `tty:*::foo` (member here, none in `group`), `users:*::` (empty here, `foo` in `group`), `cdrom/fax` include `foo`.
- **Dependencies**: Used with `/etc/group`; consistency checks depend on `grpck`/shadow parsing logic.
- **Integration role**: Exercises how tooling handles admin/member resolution when `group` and `gshadow` disagree.
- **Risks**:
  - Inconsistent membership sources can cause nondeterministic expectations if test code assumes strict sync.
- **Study notes**: Focus on cross-file reconciliation rules in shadow-utils rather than standalone entry correctness.

## FILE: `sources/base-system/shadow/tests/log/faillog/28_faillog-r-a-u_open_range_removed_user/config/etc/passwd`

- **Purpose**: User account fixture defining UID/GID space for faillog range-selection and reset behavior tests.
- **Important symbols/configuration**:
  - `/etc/passwd` format: `login:passwd:UID:GID:gecos:home:shell`.
  - Regular users present: `foo(1000:1000)`, `bar(1001:1001)`, `baz(1002:1002)`.
  - System accounts plus `nobody`/`Debian-exim` are included to widen UID range.
  - `bar`/`baz` primary GIDs (`1001`,`1002`) are not defined in `group`.
- **Dependencies**: Primary identity source for user iteration; correlated with `shadow` for auth state and with `group` for GID lookup.
- **Integration role**: Defines which users fall into numeric/login ranges passed to `faillog -u` and how account state should be interpreted.
- **Risks**:
  - Missing primary groups may reveal parser/lookup assumptions.
  - Mixed shells (`/bin/false`, `/bin/sh`, `/bin/bash`) and service users can affect filters if tests infer “real users.”
- **Study notes**: Key edge is UID continuity with deliberately imperfect group backing.

## FILE: `sources/base-system/shadow/tests/log/faillog/28_faillog-r-a-u_open_range_removed_user/config/etc/shadow`

- **Purpose**: Password-aging/auth-state fixture for the same passwd population, enabling faillog/account-state edge testing.
- **Important symbols/configuration**:
  - `/etc/shadow` format: `login:hash:lastchg:min:max:warn:inactive:expire:flag`.
  - `root` has an actual hash; many system users use `*` (non-login).
  - `bar` and `Debian-exim` use `!` (locked).
  - `foo:a` and `baz:b` are minimal test passwords, clearly fixture-only values.
  - Common aging params (`0:99999:7`) keep aging effects mostly neutral.
- **Dependencies**: Must align by username with `passwd`; consumed by shadow-utils auth/account logic.
- **Integration role**: Supplies lock/password-state distinctions while faillog range/reset logic iterates target users.
- **Risks**:
  - Non-real hashes (`a`, `b`) are insecure outside test context.
  - If username alignment drifts from `passwd`, tools may skip or error on entries.
- **Study notes**: For this test family, account lock markers (`!`, `*`) are likely more significant than hash strength or aging policy.

