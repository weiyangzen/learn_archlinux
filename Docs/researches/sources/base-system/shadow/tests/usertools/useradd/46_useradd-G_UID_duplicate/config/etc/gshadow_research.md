# Research: sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/config/etc/gshadow

Source group: `group-007878-a70fcffc452b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for the `useradd` test case `46_useradd-G_UID_duplicate`; establishes known GID namespace and named groups before test actions.
- **Important configuration/symbols:** Standard system groups (`root`, `daemon`, etc.), user groups like `users:x:100`, and higher IDs like `crontab:101`, `Debian-exim:102`. Member lists are empty for all entries.
- **Dependencies:** Must align with `gshadow` group-name set; some GIDs correspond to primary groups used in `passwd` (for example `www-data:33`, `backup:34`, `Debian-exim:102`).
- **Integration role:** Baseline group database that `useradd` will query for existing group names/GIDs and supplementary group resolution.
- **Risks:** Fixture is distro-shaped (Debian-like), so portability assumptions may leak into tests. Empty member fields may hide behavior that depends on preexisting supplementary memberships.
- **Study notes:** Verify where the test injects duplicate UID and how `-G` is expected to behave when group/GID state is pre-seeded this way.

### `sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for the same test scenario.
- **Important configuration/symbols:** Group names mirror `/etc/group`; password field mostly `*` (locked), with `crontab` and `Debian-exim` using `x`; admin/member fields empty.
- **Dependencies:** Must stay name-synchronized with `/etc/group`; parser behavior in shadow tools depends on matching records across both files.
- **Integration role:** Ensures `useradd`/group-management code paths run with realistic dual-file group metadata, not only `/etc/group`.
- **Risks:** Minor mismatch in password markers (`*` vs `x`) could affect edge-path behavior if tooling interprets them differently; empty admin/member columns reduce coverage of membership merge logic.
- **Study notes:** Check whether the harness validates `gshadow` updates after `useradd` or only group existence.

### `sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/config/etc/passwd`
- **Purpose:** Baseline account database fixture for pre-test user namespace and UID/GID occupancy.
- **Important configuration/symbols:** System accounts with low UIDs, `nobody` at `65534`, and `Debian-exim` at `UID/GID 102`; shells mostly non-login (`/bin/sh`, `/bin/false`).
- **Dependencies:** Usernames must match `/etc/shadow`; primary GIDs should exist in `/etc/group`.
- **Integration role:** `useradd` uses this file to detect existing logins and UID collisions; this is central for a “UID duplicate” scenario.
- **Risks:** Sparse user set may miss collision cases involving regular users. Debian-specific account (`Debian-exim`) could make assertions environment-specific if test logic assumes its presence.
- **Study notes:** Determine which UID the test attempts to create and whether failure/success expectations depend on explicit `-o` (non-unique UID) behavior.

### `sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/config/etc/shadow`
- **Purpose:** Secure password-aging fixture paired with `/etc/passwd` accounts.
- **Important configuration/symbols:** One real hash for `root` (MD5-style `$1$...`), most service accounts locked with `*`, `Debian-exim` locked with `!`; aging fields are populated with historical day counts and standard max/warn values.
- **Dependencies:** Username set must match `/etc/passwd` exactly for account consistency checks.
- **Integration role:** Provides a complete NSS-style account dataset so user-management tools can run without missing shadow entries.
- **Risks:** Legacy hash format and dated aging values are fine for fixtures but could bias tests that accidentally inspect policy details. Any username drift from `passwd` would cause non-obvious failures.
- **Study notes:** Confirm whether this test case touches shadow entry creation/modification or only UID/group validation paths.

