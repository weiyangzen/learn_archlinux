# Research: sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/config/etc/gshadow

Source group: `group-008179-9b4cfb23ed3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `usermod -u` test scenario.
- **Important symbols/config**:
  - Format is `name:passwd:GID:members`.
  - Target test account appears to be `foo` (`foo:x:1000:`), with supplemental memberships in `adm`, `lp`, `fax`, `floppy`, `users`.
  - System groups are Debian-like defaults, giving realistic parser/input coverage.
- **Dependencies**: Read by shadow-utils group database code (`usermod`, group parsing/writing paths) and NSS `files` semantics.
- **Integration role**: Establishes pre-change group membership state so UID-change behavior can be validated without disturbing memberships.
- **Risks/edge signals**:
  - Potential cross-file inconsistency with `gshadow` membership entries (likely intentional for robustness testing).
  - Membership list updates must preserve comma formatting/order semantics expected by tests.
- **Study notes**: Track `foo` across all identity files before/after UID migration; check whether only UID-linked data (e.g., faillog) changes while group memberships remain stable.

### `sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `/etc/group`.
- **Important symbols/config**:
  - Format is `group:passwd:admins:members`.
  - Most groups use `*` (non-login/disabled group password); some entries use `x` (`crontab`, `Debian-exim`) to indicate shadowed group password handling.
  - `foo` appears in several member/admin fields (`tty`, `disk`, `fax`, `cdrom`, `floppy`), not always mirroring `/etc/group`.
- **Dependencies**: `usermod`/libmisc gshadow parser and consistency logic between group and gshadow files.
- **Integration role**: Tests whether account modifications keep gshadow coherent or at least safely handled when preexisting data is imperfect.
- **Risks/edge signals**:
  - Notable divergence from `/etc/group` can trigger reconciliation paths or failure paths depending on tool behavior.
  - Incorrect rewrite could drop admins/members or corrupt separators.
- **Study notes**: Validate whether test expects strict synchronization or tolerant handling of mismatched group vs gshadow fixtures.

### `sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/config/etc/passwd`
- **Purpose**: Primary account database fixture defining UID/GID namespace for the test.
- **Important symbols/config**:
  - Format is `user:passwd:UID:GID:gecos:home:shell`.
  - `foo:x:1000:1000::/home/foo:/bin/sh` is the likely mutation target for `usermod -u`.
  - Includes normal system/service accounts and `nobody` to exercise realistic ID ranges.
- **Dependencies**: `usermod` account lookup/update logic, UID collision checks, and file rewrite routines.
- **Integration role**: Source of old UID used to locate/copy UID-indexed artifacts (notably faillog entry per test name).
- **Risks/edge signals**:
  - UID changes can require coordinated updates beyond passwd (faillog/lastlog and possibly file ownership if flags request it).
  - Any parser/write bug can break field alignment or account shells/homes.
- **Study notes**: Confirm chosen new UID is free in fixture space and verify resulting passwd line plus downstream UID-indexed record migration.

### `sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/config/etc/shadow`
- **Purpose**: Password-aging/authentication metadata fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - Format is `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `foo` has a valid hash and aging data; service users mostly `*`; `Debian-exim` is locked with `!`.
- **Dependencies**: shadow-utils shadow file parser/writer and account locking/aging preservation during user modifications.
- **Integration role**: Ensures UID change workflow does not unintentionally alter password state/aging fields.
- **Risks/edge signals**:
  - Rewrites must preserve hashes and aging columns exactly unless explicitly changed.
  - Misaligned passwd/shadow usernames would break account integrity.
- **Study notes**: In this work item, shadow data appears orthogonal to faillog-copy logic; expected to remain unchanged after `usermod -u` unless test explicitly asserts otherwise.

