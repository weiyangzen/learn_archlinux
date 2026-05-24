# Research: sources/base-system/shadow/tests/failures/useradd/10_useradd_rename_defaults_backup_failure/config/etc/login.defs

Source group: `group-005499-793e4cc27290`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/10_useradd_rename_defaults_backup_failure/config/etc/group`

- **Purpose:** Seed `/etc/group` for the failure test fixture with a Debian-like set of system groups.
- **Important symbols/config:**
  - Standard low GID system groups (`root`, `daemon`, `bin`, etc.).
  - `users:x:100:` sets a non-system shared users group.
  - `nogroup:x:65534:` matches accounts using GID 65534.
  - `crontab` and `Debian-exim` groups exist (relevant for service/account edge cases).
- **Dependencies:** Must stay coherent with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role:** Provides baseline group database read by `useradd`/`groupadd` during the test scenario.
- **Risks:** Any mismatch with `passwd`/`gshadow` (name/GID drift) can cause failures unrelated to the intended backup-rename failure path.
- **Study notes:** Mostly empty member lists; this fixture is focused on structural validity, not membership complexity.

## FILE: `sources/base-system/shadow/tests/failures/useradd/10_useradd_rename_defaults_backup_failure/config/etc/gshadow`

- **Purpose:** Shadowed group credential file paired with `group`.
- **Important symbols/config:**
  - Most groups use `*` in password field (not usable for direct group-password auth).
  - `crontab:x::` and `Debian-exim:x::` differ from `*`, so parser behavior should still be validated.
- **Dependencies:** Group names must match `/etc/group` exactly; tooling expects one-to-one group entries.
- **Integration role:** Ensures `useradd` and related shadow utilities operate with both public and shadow group DBs present.
- **Risks:** Subtle differences in password markers (`*` vs `x`) may trigger code paths/warnings if parser assumptions are strict.
- **Study notes:** No admins/members listed, reducing noise for failure isolation.

## FILE: `sources/base-system/shadow/tests/failures/useradd/10_useradd_rename_defaults_backup_failure/config/etc/login.defs`

- **Purpose:** Main shadow/login policy configuration driving defaults and limits used by account-management tools.
- **Important symbols/config:**
  - `MAIL_DIR /var/mail`
  - UID range: `UID_MIN 1000`, `UID_MAX 60000`
  - GID range: `GID_MIN 100`, `GID_MAX 60000`
  - Password aging: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`
  - `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`
  - `ENV_PATH` and `ENV_SUPATH` defined
  - `UMASK` commented out (PAM-era guidance)
- **Dependencies:** Consumed by `useradd`/`userdel`/`usermod`; behavior may also depend on PAM stack outside this fixture.
- **Integration role:** Supplies deterministic policy inputs for account creation/rename logic under test.
- **Risks:** Debian-specific comments/legacy options may produce warnings or version-sensitive behavior across shadow releases.
- **Study notes:** This file is the likely policy anchor for useradd defaults in this fixture; backup/rename failure tests may depend on how defaults are read alongside it.

## FILE: `sources/base-system/shadow/tests/failures/useradd/10_useradd_rename_defaults_backup_failure/config/etc/passwd`

- **Purpose:** Baseline account database for test environment.
- **Important symbols/config:**
  - Only system/service accounts plus `root`; no regular UID>=1000 users.
  - `nobody` uses UID/GID `65534` (aligned with `nogroup`).
  - `Debian-exim` shell is `/bin/false` (service account style).
- **Dependencies:** Must align with `/etc/shadow` for usernames and with `/etc/group` for primary GIDs.
- **Integration role:** Input state for `useradd` ID allocation and collision checks.
- **Risks:** Any missing shadow companion entry or bad GID mapping can mask the intended failure mode.
- **Study notes:** Sparse, clean fixture helps isolate useradd behavior rather than user data edge cases.

## FILE: `sources/base-system/shadow/tests/failures/useradd/10_useradd_rename_defaults_backup_failure/config/etc/shadow`

- **Purpose:** Password aging/auth metadata corresponding to `passwd`.
- **Important symbols/config:**
  - `root` has an `$1$...` hash (MD5-crypt style).
  - Most accounts use `*` (locked/unusable).
  - `Debian-exim:!` explicitly locked.
  - Aging fields uniformly set (`...:0:99999:7:::` pattern).
- **Dependencies:** Username parity with `/etc/passwd`; parsed by shadow utilities during account operations.
- **Integration role:** Completes account DB consistency so failure testing targets rename/backup behavior, not missing auth metadata.
- **Risks:** Legacy hash format for root is weak by modern standards, but acceptable in a fixture; parser differences across versions can still affect deterministic outcomes.
- **Study notes:** Consistent locked-service-account setup suggests authentication is intentionally out-of-scope for this test.

