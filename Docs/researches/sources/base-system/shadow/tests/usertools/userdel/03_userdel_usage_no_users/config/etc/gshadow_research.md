# Research: sources/base-system/shadow/tests/usertools/userdel/03_userdel_usage_no_users/config/etc/gshadow

Source group: `group-007986-e324f100d6cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/userdel/03_userdel_usage_no_users/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for a `shadow` `userdel` test case named `03_userdel_usage_no_users`; it models a base system group database with no obvious human login users.
- **Important symbols/config:**
  - Standard `group_name:x:GID:members` format.
  - Mostly system groups (`root`, `daemon`, `bin`, etc.), plus `users:x:100:` and `nogroup:x:65534:`.
  - `crontab` (GID 101) and `Debian-exim` (GID 102) are explicitly present.
  - Member lists are empty for all groups in this fixture.
- **Dependencies:** Parsed by `userdel`/`libshadow` group-handling logic; consistency is expected against matching `passwd`/`gshadow` fixtures.
- **Integration role:** Provides the group-side state when tests validate behavior in an environment that lacks regular user accounts.
- **Risks/edge cases:** Many groups have no corresponding passwd user, which is valid but can hide assumptions in code that expects bidirectional mappings.
- **Study notes:** Verify test assertions do not rely on populated member lists; this file is primarily about group namespace presence, not membership cleanup.

### `sources/base-system/shadow/tests/usertools/userdel/03_userdel_usage_no_users/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture (`/etc/gshadow`) aligned to the same group set as `group`.
- **Important symbols/config:**
  - `group:password:admins:members` format.
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` in password field, distinct from the rest.
  - Admin/member fields are empty throughout.
- **Dependencies:** Must stay line-for-line compatible (group names) with `/etc/group` for parser and integrity checks in test harnesses.
- **Integration role:** Lets `userdel` paths touching secure group metadata run with realistic but minimal data.
- **Risks/edge cases:** Mixed `*` and `x` password markers may trigger branch-specific parsing behavior; intentional heterogeneity likely broadens coverage.
- **Study notes:** Good fixture for validating that `userdel` does not overreach into unrelated group password/admin semantics.

### `sources/base-system/shadow/tests/usertools/userdel/03_userdel_usage_no_users/config/etc/passwd`
- **Purpose:** `/etc/passwd` fixture representing only system/service accounts for the no-users test scenario.
- **Important symbols/config:**
  - Canonical `name:x:UID:GID:GECOS:home:shell` format.
  - Contains low-UID/system identities (`root`, `daemon`, `bin`, etc.) plus service users (`www-data`, `Debian-exim`).
  - No typical human account pattern (for example UID >= 1000) appears.
  - `Debian-exim` shell is `/bin/false`, reinforcing non-login service account semantics.
- **Dependencies:** Cross-referenced by `userdel` with `/etc/shadow` and group databases; UID/GID mapping must remain coherent with `group`.
- **Integration role:** Core identity source used by tests to ensure behavior when deletable “normal users” are absent.
- **Risks/edge cases:** Presence of `root` and critical service accounts means tests must avoid accidental destructive operations; fixture isolation is essential.
- **Study notes:** Check whether test logic distinguishes “no users” as “no non-system users” rather than literally zero passwd entries.

### `sources/base-system/shadow/tests/usertools/userdel/03_userdel_usage_no_users/config/etc/shadow`
- **Purpose:** Secure password-aging fixture (`/etc/shadow`) matching passwd users for this scenario.
- **Important symbols/config:**
  - `name:passwd:lastchg:min:max:warn:inactive:expire:reserved` format.
  - `root` has an MD5-style hash (`$1$...`), many service accounts are locked with `*`, and `Debian-exim` uses `!`.
  - Aging fields are uniform for most accounts (`min=0`, `max=99999`, `warn=7`), simplifying expected behavior.
- **Dependencies:** Must align one-to-one with passwd account names; consumed by shadow-aware code paths in `userdel`.
- **Integration role:** Ensures test coverage includes shadow-file parsing and lock-marker handling even when no regular users exist.
- **Risks/edge cases:** Different lock/hash markers (`$1$`, `*`, `!`) can exercise multiple auth-state branches; assertions should avoid assuming one lock convention.
- **Study notes:** Validate that test intent is CLI/usage behavior, not password policy logic, so these values mostly serve realism and parser completeness.

