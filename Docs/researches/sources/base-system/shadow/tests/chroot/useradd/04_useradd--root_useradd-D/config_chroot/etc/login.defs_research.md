# Research: sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config_chroot/etc/login.defs

Source group: `group-004763-3734a826228f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config_chroot/etc/group`
- Purpose: Seed `group` database for a chrooted `shadow` test scenario (`useradd` with `--root`, likely around `-D` default behavior).
- Important symbols/configuration: Standard low-number system groups plus custom `myuser:x:424242:`; `users` at GID `100`; `nogroup` at `65534`.
- Dependencies: Must stay consistent with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- Integration role: Provides deterministic group namespace so `useradd`/`groupadd` logic can be validated against known occupied IDs.
- Risks: `testsuite` user in `passwd` uses GID `424243` but no matching named group here; this mismatch can be intentional for tests but is fragile if assumptions change.
- Study notes: High custom IDs (`424242+`) avoid collisions with `UID_MIN/GID_MIN` auto-allocation space in `login.defs`.

### `sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config_chroot/etc/gshadow`
- Purpose: Shadow-group companion file for the same seeded chroot state.
- Important symbols/configuration: One entry per group; most passwords `*` (locked/no group password), with `crontab`, `Debian-exim`, `myuser` using `x`; empty admin/member lists (`::`).
- Dependencies: Must mirror group names in `/etc/group`; consumed by group-management tools in shadow suite.
- Integration role: Ensures tools that touch secure group metadata have a complete, parseable baseline.
- Risks: Divergence from `/etc/group` would cause hard-to-debug test failures; mixed `*` vs `x` semantics can affect expected behavior in edge-case tests.
- Study notes: Presence of `x` here does not imply usable passwords by itself; actual auth semantics depend on tooling/PAM context.

### `sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config_chroot/etc/login.defs`
- Purpose: Main policy/config input for `useradd`/`userdel`/`usermod` defaults inside the chroot.
- Important symbols/configuration:
  - ID allocation: `UID_MIN 1000`, `UID_MAX 60000`, `GID_MIN 1000`, `GID_MAX 60000`.
  - Home/file perms: `UMASK 022`, `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`.
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - Environment: `ENV_SUPATH`, `ENV_PATH`; mail spool `MAIL_DIR /var/mail`.
  - Login/security toggles: `FAILLOG_ENAB yes`, `LOG_UNKFAIL_ENAB no`, `SYSLOG_SU_ENAB yes`.
- Dependencies: Parsed directly by shadow utilities; some options documented as PAM-obsoleted, so effective behavior may depend on PAM stack in other environments.
- Integration role: Defines deterministic defaults that `useradd -D`-related tests assert against.
- Risks: Large file with many legacy/obsoleted knobs; future shadow/PAM behavior shifts can invalidate assumptions even if parsing succeeds.
- Study notes: For this test tree, the allocation bounds are key: preseeded users/groups at `424242+` should not interfere with default auto-selection ranges.

### `sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config_chroot/etc/passwd`
- Purpose: Seed user account database for test fixture.
- Important symbols/configuration: Standard system accounts plus:
  - `myuser:x:424242:424242::/home/:/bin/sh`
  - `testsuite::424243:424243::/home:/bin/bash`
- Dependencies: Should align with `/etc/shadow` for password aging/hash data and `/etc/group` for primary group IDs.
- Integration role: Establishes occupied UIDs/GIDs and preexisting account names for collision/default-behavior testing.
- Risks:
  - `testsuite` has no corresponding `shadow` entry in provided file.
  - `myuser` home is `/home/` (not `/home/myuser`), which may be intentional for edge-case behavior.
- Study notes: Empty password field for `testsuite` in `passwd` is historically meaningful only when shadow is absent/ignored; in shadow setups, `/etc/shadow` usually governs.

### `sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config_chroot/etc/shadow`
- Purpose: Secure password/aging database paired with `passwd`.
- Important symbols/configuration:
  - `root` and `myuser` have MD5-style hashes (`$1$...`).
  - Most system accounts use `*` (locked).
  - `Debian-exim` uses `!` (disabled login/password).
  - Aging fields mostly `:0:99999:7:::`.
- Dependencies: Must correspond to accounts in `/etc/passwd`; interpreted by shadow/login tooling.
- Integration role: Provides deterministic auth/aging state so account-management operations can be tested without host contamination.
- Risks: Missing `testsuite` entry vs `passwd` can trigger behavior differences across tools; MD5 hashes are weak cryptographically (fine for fixture realism, not production policy).
- Study notes: Distinguish lock markers: `*`/`!` both prevent password auth, but tools may preserve or transform them differently during account modifications.

