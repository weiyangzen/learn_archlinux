# Research: sources/base-system/shadow/tests/cktools/pwck/22_pwck_usage/config/etc/gshadow

Source group: `group-004996-0e2d06541ca3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/pwck/22_pwck_usage/config/etc/group`
- **Purpose:** Test fixture for `/etc/group` content in a `shadow` test case (`pwck` suite directory).
- **Important symbols/configuration:** Standard `name:x:GID:members` format; mostly system groups with low GIDs plus `users:100`, `nogroup:65534`, and service groups like `crontab:101`, `Debian-exim:102`.
- **Dependencies:** Should align with primary GIDs referenced in `passwd`; paired structurally with `gshadow` group names.
- **Integration role:** Provides group database state used when test tooling validates account/group consistency.
- **Risks / notable observations:** Contains groups with no corresponding passwd users (common on Unix systems, but can trigger checks depending on tool strictness). Any name/GID drift vs `gshadow` would be test-breaking.
- **Study notes:** Good baseline for checking parser behavior on classic Debian-like system groups and mixed UID/GID ranges.

## `sources/base-system/shadow/tests/cktools/pwck/22_pwck_usage/config/etc/gshadow`
- **Purpose:** Companion secure group file fixture for the same test environment.
- **Important symbols/configuration:** `name:passwd:admins:members` entries; most groups use `*` in password field; `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must stay name-synchronized with `group`; interpreted by shadow-utils group-checking/parsing logic.
- **Integration role:** Supplies secure-group side of group database so tools can verify cross-file consistency and field handling.
- **Risks / notable observations:** Non-uniform password markers (`*` vs `x`) are intentional-looking edge data; mismatches with `group` would surface immediately in consistency checks.
- **Study notes:** Useful for understanding how tests exercise acceptance of different lock/placeholder tokens in gshadow password field.

## `sources/base-system/shadow/tests/cktools/pwck/22_pwck_usage/config/etc/passwd`
- **Purpose:** `/etc/passwd` fixture defining account identities, UIDs/GIDs, homes, and shells.
- **Important symbols/configuration:** Classic system accounts (`root`, `daemon`, etc.), service accounts (`www-data`, `Debian-exim`), and `nobody`; shell mix includes `/bin/sh`, `/bin/false`, `/bin/sync`.
- **Dependencies:** Usernames should match `shadow`; primary GIDs should exist in `group`.
- **Integration role:** Core identity file for `pwck`-style validation of field syntax and passwd↔shadow linkage.
- **Risks / notable observations:** Includes locked/non-login style shells and non-interactive accounts; if tests assume login-capable shells, behavior differs. Some groups exist without matching users and vice versa (normal but check-dependent).
- **Study notes:** Good sample for validating parser handling of system vs service accounts and special shells.

## `sources/base-system/shadow/tests/cktools/pwck/22_pwck_usage/config/etc/shadow`
- **Purpose:** Secure password-aging fixture paired with `passwd`.
- **Important symbols/configuration:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; root has an MD5-style hash (`$1$...`), many system users have `*`, `Debian-exim` has `!`; aging values largely `12977/12991`, `0`, `99999`, `7`.
- **Dependencies:** Username set must align with `passwd`; semantics interpreted by shadow-utils check code.
- **Integration role:** Enables `pwck` test coverage for account locking markers and aging-field parsing.
- **Risks / notable observations:** Legacy hash format for root (MD5) is weak by modern standards, but likely intentional as fixture data. Marker differences (`*` vs `!`) can change lock semantics and are important to preserve in tests.
- **Study notes:** Strong file for studying how validation handles mixed password states (hashed, locked, disabled) with uniform aging policy fields.

