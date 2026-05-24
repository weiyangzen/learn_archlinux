# Research: sources/base-system/shadow/tests/grouptools/gpasswd/66_gpasswd_usage_2_groups/config/etc/gshadow

Source group: `group-005994-dd598fd99f67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/gpasswd/66_gpasswd_usage_2_groups/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `gpasswd` test scenario; defines group namespace before test actions.
- **Important symbols/configuration:** Standard Debian-like system groups, mostly with empty member lists; notable custom tail entries are `crontab:x:101:` and `Debian-exim:x:102:`.
- **Dependencies:** Must stay consistent with `/etc/gshadow` group names and with `/etc/passwd` users/groups (e.g., `Debian-exim` user/group ID alignment).
- **Integration role:** Primary non-shadow group database that `gpasswd` updates (members/admins) during group-management tests.
- **Risks:** Any name/GID drift against `gshadow` can cause tool behavior differences or test false failures; empty membership means tests depend on explicit setup steps.
- **Study notes:** This file is intentionally minimal (no preloaded members), useful for isolating `gpasswd` side effects.

## `sources/base-system/shadow/tests/grouptools/gpasswd/66_gpasswd_usage_2_groups/config/etc/gshadow`
- **Purpose:** Shadow-group fixture paired with `group`; stores secure/admin/member metadata for groups.
- **Important symbols/configuration:** Most entries use `*` in password field (locked/no group password); `crontab:x::` and `Debian-exim:x::` are exceptions using `x`.
- **Dependencies:** One-to-one group-name correspondence with `/etc/group`; parsed by shadow utilities including `gpasswd`.
- **Integration role:** `gpasswd` writes admin/member lists here; this is the authoritative secure side for group passwords/admins.
- **Risks:** Inconsistent password markers (`*` vs `x`) may be intentional for coverage, but can confuse assumptions in tests/scripts; malformed colon fields would break parser expectations.
- **Study notes:** Empty admin/member fields across entries make it easy to detect exactly what the test modifies.

## `sources/base-system/shadow/tests/grouptools/gpasswd/66_gpasswd_usage_2_groups/config/etc/passwd`
- **Purpose:** User account fixture supplying principals that can be referenced by group operations.
- **Important symbols/configuration:** System users only; includes `root` and service users (`www-data`, `backup`, `Debian-exim`), plus `nobody`; shells mostly `/bin/sh`, with `Debian-exim` set to `/bin/false`.
- **Dependencies:** Primary GIDs should map to entries in `/etc/group` (e.g., `Debian-exim` UID/GID 102 aligns with group 102).
- **Integration role:** Provides valid usernames for membership/admin operations in `gpasswd` tests.
- **Risks:** Missing expected test users can cause negative-path behavior; UID/GID mismatch with `group` can alter semantics of membership checks.
- **Study notes:** No regular human users are present, indicating this is a controlled system-account test fixture.

## `sources/base-system/shadow/tests/grouptools/gpasswd/66_gpasswd_usage_2_groups/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture corresponding to `passwd` accounts.
- **Important symbols/configuration:** `root` has an MD5-style hash (`$1$...`); most service accounts are locked (`*`), `Debian-exim` uses `!`; aging fields are populated uniformly (`0:99999:7` pattern).
- **Dependencies:** Entry names must match `/etc/passwd`; consumed by shadow-aware account/group tooling in test environment.
- **Integration role:** Not directly a group file, but necessary for realistic account database state while `gpasswd` runs in integration tests.
- **Risks:** Real-looking root hash in repo fixture is sensitive from a hygiene perspective (even if test-only); inconsistent lock markers (`*` vs `!`) can affect auth-state assumptions.
- **Study notes:** Fixture emphasizes locked non-root accounts, reducing incidental authentication paths during grouptool testing.

