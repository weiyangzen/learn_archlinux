# Research: sources/base-system/shadow/tests/log/lastlog/14_lastlog-u_range_invalid3/config/etc/gshadow

Source group: `group-006560-8679c720a4f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/14_lastlog-u_range_invalid3/config/etc/group`
- **Purpose**: Group database fixture for Shadow test case `14_lastlog-u_range_invalid3`; supplies deterministic GID and membership state.
- **Important symbols/configuration**:
  - Standard format `name:x:GID:members`.
  - Test-relevant human users/groups: `foo` (uid/gid domain around `1000`), `users:x:100:foo`, `foo:x:1000:`.
  - Includes system and edge IDs like `nogroup:x:65534:`.
- **Dependencies**: Parsed with libc/NSS group readers and Shadow utilities that validate account/group consistency.
- **Integration role**: Part of synthetic `/etc` consumed by the test harness; supports account resolution alongside `passwd`, `shadow`, `gshadow`.
- **Risks**:
  - Membership mismatches vs `gshadow` can change behavior under strict consistency checks.
  - Small edits to UIDs/GIDs or membership of `foo` can invalidate expected test outcomes.
- **Study notes**: For `lastlog -u` range behavior, this file is secondary; main selector is UID mapping in `passwd`, but inconsistent group state may still surface auxiliary warnings.

### FILE: `sources/base-system/shadow/tests/log/lastlog/14_lastlog-u_range_invalid3/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture (admins/members/password placeholders) paired with `group`.
- **Important symbols/configuration**:
  - Format `group:passwd:admins:members`.
  - Mostly `*` (disabled group password), but `crontab`/`Debian-exim` use `x`.
  - Intentional-looking irregularities: e.g., `tty:*::foo` while `group` has empty `tty`; `disk:*:foo:` (admin only), `fax:*:foo:foo`, `cdrom:*:foo:foo`.
- **Dependencies**: Consumed by Shadow group-management logic; correctness relative to `group` affects validation paths.
- **Integration role**: Provides the “secure” side of group state for this test environment.
- **Risks**:
  - Divergence from `group` may trigger warnings/errors in some code paths.
  - Changing admin/member fields can alter parser/validator branches unexpectedly.
- **Study notes**: Keep this file aligned with test intent, not real-world hygiene; apparent inconsistencies are often deliberate in negative/edge tests.

### FILE: `sources/base-system/shadow/tests/log/lastlog/14_lastlog-u_range_invalid3/config/etc/passwd`
- **Purpose**: Primary user/UID mapping fixture; central for `lastlog -u` range parsing tests.
- **Important symbols/configuration**:
  - Format `user:x:UID:GID:gecos:home:shell`.
  - Critical accounts for range boundaries: `foo:1000`, `bar:1001`, `baz:1002`.
  - Includes system accounts and high edge `nobody:65534`.
  - Non-login/service shell examples (`Debian-exim` uses `/bin/false`).
- **Dependencies**: Read by `lastlog` and libc account lookup (`getpwent`/NSS).
- **Integration role**: Determines which usernames map into/out of requested UID ranges in this test case.
- **Risks**:
  - Reordering/changing UIDs directly changes expected `-u` selection behavior.
  - Missing counterpart entries in `shadow` can fail account-related operations in tools under test.
- **Study notes**: For debugging this case, start here: derive exact UID set first, then compare with test’s “invalid range” expectation.

### FILE: `sources/base-system/shadow/tests/log/lastlog/14_lastlog-u_range_invalid3/config/etc/shadow`
- **Purpose**: Password-aging/lock-state fixture paired with `passwd`.
- **Important symbols/configuration**:
  - Format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a real hash; many system users use `*` (no password login).
  - Test users `bar`, `foo`, `baz` are locked with `!`.
  - Uniform aging values (`12977`/`12991`, `0:99999:7`) keep non-target variables stable.
- **Dependencies**: Parsed by Shadow auth/account tools; may be loaded even when test focus is logging.
- **Integration role**: Completes account database consistency so utilities can run against realistic `/etc` state.
- **Risks**:
  - Password marker changes (`*` vs `!` vs hash) can affect auth/account branch behavior.
  - Inconsistency with `passwd` usernames can cause lookup failures.
- **Study notes**: Likely not the primary axis for `lastlog -u` invalid-range logic, but necessary to avoid unrelated failures in full-suite execution.

