# Research: sources/base-system/shadow/tests/failures/chage/05_chage_rename_shadow_failure/config/etc/login.defs

Source group: `group-005185-4ae6f1d38d8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/chage/05_chage_rename_shadow_failure/config/etc/group`
- **Purpose:** Fixture `/etc/group` for a `chage` failure-path test (`rename_shadow_failure`), providing baseline group database content.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, `sudo`, etc.), Debian-style extras (`Debian-exim`), and test group `foo:x:1000:`.
- **Dependencies:** Must align with `passwd` GIDs and `gshadow` group names; NSS/group parsing expects `name:passwd:gid:members`.
- **Integration role:** Supplies group lookup context while `chage` operates on account aging; helps ensure non-target account/group state is realistic.
- **Risks:** Any mismatch with `gshadow` or user primary GIDs can change error mode and mask the intended rename failure.
- **Study notes:** `foo` exists as both user/group id `1000`, and most groups have empty member lists to minimize side effects.

### `sources/base-system/shadow/tests/failures/chage/05_chage_rename_shadow_failure/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture.
- **Important symbols/config:** Mostly `*` locked group passwords; `crontab` and `Debian-exim` use `x`; `foo:*::`.
- **Dependencies:** Name-level parity with `/etc/group` is required; tools reading shadow group metadata rely on matching entries.
- **Integration role:** Ensures test environment includes both visible and shadowed group files, reflecting real system behavior.
- **Risks:** Divergence from `/etc/group` can trigger unrelated consistency errors instead of the intended `chage` rename-shadow failure path.
- **Study notes:** No admins/members populated (`::`), reducing confounding authorization behavior.

### `sources/base-system/shadow/tests/failures/chage/05_chage_rename_shadow_failure/config/etc/login.defs`
- **Purpose:** Global shadow/login utility configuration fixture.
- **Important symbols/config:** `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, `UID_MIN 1000`, `GID_MIN 100`, `ENV_PATH`/`ENV_SUPATH`, `USERGROUPS_ENAB yes`.
- **Dependencies:** Parsed by shadow utilities (including `chage`) for default policy and validation behavior.
- **Integration role:** Stabilizes policy defaults so test results depend on file-operation failure behavior, not missing config.
- **Risks:** Changing aging defaults could alter expected `chage` calculations/messages; PAM-obsoleted options are present as comments but harmless.
- **Study notes:** Debian-like template kept mostly intact; only a subset likely matters directly to this failure test (aging + IDs).

### `sources/base-system/shadow/tests/failures/chage/05_chage_rename_shadow_failure/config/etc/passwd`
- **Purpose:** Public account database fixture.
- **Important symbols/config:** System users plus test user `foo:abc:1000:1000::/nonexistent:/bin/sh`; `Debian-exim` shell `/bin/false`.
- **Dependencies:** Must match `/etc/shadow` usernames and `/etc/group` primary GIDs.
- **Integration role:** Provides account identity metadata while `chage` updates/reads aging data from shadow.
- **Risks:** Password placeholder `abc` in passwd can be ignored when shadow is active, but inconsistency may matter in some parsing modes.
- **Study notes:** `foo` is the likely test target account due to nonstandard credentials and matching uid/gid 1000.

### `sources/base-system/shadow/tests/failures/chage/05_chage_rename_shadow_failure/config/etc/shadow`
- **Purpose:** Secure password/aging database fixture and likely primary target of the rename-failure scenario.
- **Important symbols/config:** Aging fields mostly `:12977:0:99999:7:::`; `foo:!` and `Debian-exim:!` locked; root has MD5-style hash.
- **Dependencies:** Username parity with `/etc/passwd`; `chage` reads/writes this file and commonly uses atomic temp+rename updates.
- **Integration role:** Core state file for `chage`; this test directory name suggests failure is injected during shadow-file rename/commit.
- **Risks:** If shadow content format is invalid, test may fail earlier than rename stage and not exercise intended error handling.
- **Study notes:** `foo` appears locked in shadow despite `passwd` showing `abc`, useful for testing behavior under mixed legacy/modern auth fields.

