# Research: sources/base-system/shadow/tests/log/lastlog/20_lastlog-b_invalid/config/etc/gshadow

Source group: `group-006578-e44e95f0fba5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/lastlog/20_lastlog-b_invalid/config/etc/group`
- **Purpose**: Group database fixture for the `20_lastlog-b_invalid` test case; defines primary and supplemental UNIX groups.
- **Important symbols/config**: Standard `/etc/group` format `name:x:GID:members`; includes system groups plus `foo:x:1000:` and `users:x:100:foo`.
- **Dependencies**: Must align with `/etc/passwd` (usernames, primary GIDs) and `/etc/gshadow` (group security metadata).
- **Integration role**: Supplies group state consumed by shadow/lastlog test logic when validating behavior under intentionally inconsistent account metadata.
- **Risks/oddities**: Cross-file mismatches are present by design (for example, membership differences vs `gshadow`), so “cleanup” edits could invalidate the negative test.
- **Study notes**: Focus on GID/name consistency and member-list drift versus `gshadow`, since this fixture appears crafted to trigger invalid-path handling.

### `sources/base-system/shadow/tests/log/lastlog/20_lastlog-b_invalid/config/etc/gshadow`
- **Purpose**: Secure group database companion fixture for the same invalid lastlog scenario.
- **Important symbols/config**: `/etc/gshadow` format `group:passwd:admins:members`; mostly `*`-locked entries, with notable `x` for `crontab` and `Debian-exim`.
- **Dependencies**: Must be interpreted alongside `/etc/group`; tools often expect synchronized group membership/admin semantics.
- **Integration role**: Provides the “security-side” group metadata that can conflict with `/etc/group` in this negative test.
- **Risks/oddities**: Multiple deliberate mismatches vs `/etc/group` (for example `tty`, `cdrom`, `users`, `disk` admin/member fields) likely represent the invalid condition under test.
- **Study notes**: Track both admin and member columns, not just members; invalid tests often rely on subtle admin/member divergence.

### `sources/base-system/shadow/tests/log/lastlog/20_lastlog-b_invalid/config/etc/passwd`
- **Purpose**: User account fixture for lastlog testing, including system users plus test users `foo`, `bar`, `baz`.
- **Important symbols/config**: `/etc/passwd` format `user:x:UID:GID:gecos:home:shell`; mixed login shells (`/bin/sh`, `/bin/false`), UID range includes system and regular users (`1000+`).
- **Dependencies**: Primary GIDs should map to `/etc/group`; user names must map to `/etc/shadow`.
- **Integration role**: Defines identities the test code resolves and may query for lastlog-related behavior.
- **Risks/oddities**: Potentially intentional edge setup includes users present here with locked/disabled shadow entries; changing account set/order may alter expected test outcomes.
- **Study notes**: Verify user presence symmetry with `/etc/shadow` and check whether test logic targets non-system users (`foo/bar/baz`) as invalid-path triggers.

### `sources/base-system/shadow/tests/log/lastlog/20_lastlog-b_invalid/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture paired with `passwd` for the invalid lastlog case.
- **Important symbols/config**: `/etc/shadow` format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; root has an MD5-style hash, many system users use `*`, and several accounts use `!` (locked).
- **Dependencies**: Username set should match `/etc/passwd`; account lock state affects authentication-related code paths.
- **Integration role**: Supplies credential/aging state that test harness combines with passwd/group data while exercising error handling.
- **Risks/oddities**: Locked states for `bar`, `Debian-exim`, `foo`, `baz` may be intentional to provoke specific behavior; altering these markers (`*` vs `!` vs hash) can silently change semantics.
- **Study notes**: In this fixture family, symbol-level differences (`*`/`!`/hash) are likely as important as UID/GID consistency for reproducing the target invalid scenario.

