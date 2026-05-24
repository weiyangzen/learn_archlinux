# Research: sources/base-system/shadow/tests/log/faillog/30_faillog-r/config/etc/gshadow

Source group: `group-006410-1d3234d41f2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/30_faillog-r/config/etc/group`
- **Purpose:** Group database fixture for the `faillog` test case; defines GIDs and supplementary memberships used when resolving account/group metadata.
- **Important symbols/configuration:** Standard system groups (`root`, `daemon`, `users`, `nogroup`) plus test-relevant users in memberships (`foo` appears in `adm`, `lp`, `fax`, `floppy`, `users`; dedicated group `foo:x:1000:`).
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names; NSS-style tooling reading `/etc/group` expects `name:passwd:GID:members`.
- **Integration role:** Supplies group context for login/account tooling under test (here, `faillog` scenario `30_faillog-r`) so behavior can be checked with mixed system + regular users.
- **Risks:** Fixture inconsistency risk: `tty` has no members here but has `foo` in `gshadow`; missing/extra groups or mismatched GIDs can cause non-obvious test failures.
- **Study notes:** Presence of many Debian-like legacy groups suggests this fixture aims to emulate a realistic `/etc/group`, not a minimal synthetic file.

### `sources/base-system/shadow/tests/log/faillog/30_faillog-r/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `/etc/group`; stores admin/member lists and group passwords.
- **Important symbols/configuration:** Mostly locked groups (`*`), with selected admin/member fields populated (`sys`, `adm`, `lp`, `fax`, `cdrom`, `floppy`); `crontab` and `Debian-exim` use `x` placeholder in password field.
- **Dependencies:** Name-level parity with `/etc/group` is required for shadow-utils tooling (`grpck`, `newgrp`, group parsing code paths).
- **Integration role:** Enables tests to exercise behavior when group shadow metadata exists, including edge cases in admin/member synchronization.
- **Risks:** Direct mismatch with `/etc/group` membership for `tty` (`foo` here only) can be intentional for negative checks, but fragile if future tests assume strict alignment.
- **Study notes:** Mixed use of `*` and `x` likely targets parser/validation paths rather than authentication success.

### `sources/base-system/shadow/tests/log/faillog/30_faillog-r/config/etc/passwd`
- **Purpose:** User account fixture defining identities, UID/GID mapping, homes, and shells for the test environment.
- **Important symbols/configuration:** Test users `foo`(1000), `bar`(1001), `baz`(1002); service accounts; `Debian-exim` uses `/bin/false`; `nobody` at 65534; primary group references align with group IDs.
- **Dependencies:** Coupled to `/etc/shadow` (same usernames) and `/etc/group` (primary/supplementary group semantics).
- **Integration role:** Provides account inventory that `faillog` and related shadow tools enumerate/filter; mix of interactive and non-interactive shells broadens behavioral coverage.
- **Risks:** If UID/GID or username drift occurs across fixture files, tools may report missing entries or skip accounts unexpectedly.
- **Study notes:** Inclusion of both normal and system users suggests tests may verify selection logic (which accounts are considered for faillog operations).

### `sources/base-system/shadow/tests/log/faillog/30_faillog-r/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture corresponding to `/etc/passwd` users.
- **Important symbols/configuration:** Distinct lock/password states: `*` (unusable), `!` (locked), simple clear test strings (`foo:a`, `baz:b`), and one hashed root entry; uniform aging fields (`min=0`, `max=99999`, `warn=7`).
- **Dependencies:** One-to-one username mapping with `/etc/passwd`; consumed by shadow-utils and PAM-related account checks in tests.
- **Integration role:** Lets the test exercise account state handling during faillog-related operations (active vs locked/system-style accounts).
- **Risks:** Weak/plain password placeholders are intentional for tests but unsafe outside fixtures; accidental reuse outside test context is a security hazard.
- **Study notes:** Variation in password markers (`$1$...`, `*`, `!`, literal chars) is useful for validating parser and state-interpretation branches.

