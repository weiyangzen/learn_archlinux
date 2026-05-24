# Research: sources/base-system/shadow/tests/usertools/useradd/01_useradd_usage/config/etc/gshadow

Source group: `group-007698-0f66dcfb4910`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/01_useradd_usage/config/etc/group`

- **Purpose:** Baseline `/etc/group` fixture for `useradd` usage tests; defines pre-existing groups and fixed GIDs before test actions run.
- **Important symbols/configuration:** Standard group entries in `name:x:GID:members` form; includes system groups (`root`, `daemon`, `shadow`, `sudo`) plus `users` (GID 100), `nogroup` (65534), and service groups like `crontab` (101), `Debian-exim` (102).
- **Dependencies:** Must stay consistent with `gshadow` (same group names), and with `passwd` primary GIDs for existing users.
- **Integration role:** `useradd` logic under test likely checks name/GID collisions, default supplementary group behavior, and allocation of new GIDs relative to existing low/system ranges.
- **Risks:** Any mismatch with `gshadow` or altered numeric IDs can cause false failures (or mask bugs) in account/group creation tests.
- **Study notes:** This fixture encodes a Debian-like historical group landscape, useful for compatibility-oriented behavior checks rather than minimal clean-room scenarios.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/01_useradd_usage/config/etc/gshadow`

- **Purpose:** Secure-group companion fixture to `/etc/group` for the same `useradd` test environment.
- **Important symbols/configuration:** `name:passwd:admins:members` format; most groups use `*` (no direct group password login). `crontab` and `Debian-exim` use `x`, indicating password shadowing/placeholder semantics.
- **Dependencies:** Should mirror `/etc/group` group-name set exactly; tools in shadow suite often expect synchronized group/gshadow databases.
- **Integration role:** Ensures `useradd`/group database update paths are exercised with both public and shadow group files present.
- **Risks:** Divergence from `/etc/group` can trigger parser/update errors unrelated to target behavior, creating brittle tests.
- **Study notes:** The file is mostly about structural presence and consistency, not active group-password auth flows.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/01_useradd_usage/config/etc/passwd`

- **Purpose:** Baseline account database fixture used by `useradd` usage tests to validate new-user insertion against existing usernames, UIDs, GIDs, shells, and homes.
- **Important symbols/configuration:** `name:x:UID:GID:GECOS:home:shell` entries; includes privileged/system/service users and `nobody` (UID/GID 65534). `Debian-exim` has `/bin/false`, reflecting non-login service account behavior.
- **Dependencies:** Must align with `/etc/group` for primary GIDs and with `/etc/shadow` for corresponding password-aging records.
- **Integration role:** Provides occupied UID/GID/name space so tests can verify default UID allocation and collision handling in `useradd`.
- **Risks:** Inconsistent UID/GID mappings or missing shadow counterparts can shift failures from `useradd` semantics to fixture integrity issues.
- **Study notes:** The fixture intentionally resembles a populated legacy Unix/Debian system, helping validate behavior in realistic non-empty account databases.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/01_useradd_usage/config/etc/shadow`

- **Purpose:** Password/aging fixture paired with `/etc/passwd` for `useradd` testing in a shadow-enabled setup.
- **Important symbols/configuration:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; many system users use `*` (locked/no password), `Debian-exim` uses `!` (explicitly locked), and root has an MD5-style hash (`$1$...`).
- **Dependencies:** Entry names should correspond to `/etc/passwd`; password-state conventions interact with shadow tools’ account-management logic.
- **Integration role:** Lets tests run in conditions where shadow aging and lock semantics exist, not just plain passwd-only mode.
- **Risks:** Timestamp/aging fields are old and static by design; if tests depend on current-date logic, this can create time-sensitive behavior unless test code isolates it.
- **Study notes:** Primary value is format realism and lock-state variety (`*`, `!`, real hash), which helps exercise parser and update paths around credential metadata.

