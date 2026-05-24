# Research: sources/base-system/shadow/tests/failures/chage/06_chage_rename_passwd_failure/config/etc/login.defs

Source group: `group-005188-80989a303a99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose:** Group database fixture for the `chage` failure test case; defines system and local groups, including test user group `foo` with GID `1000`.
- **Important symbols/config:** Standard `/etc/group` format `name:passwd:GID:members`; `x` placeholder in passwd field; mostly empty member lists; notable IDs like `nogroup:65534`, `users:100`, `foo:1000`.
- **Dependencies:** Must align with `/etc/gshadow` by group name and with `/etc/passwd` primary GIDs.
- **Integration role:** Provides consistent group-side state so the test can focus on `chage` behavior around passwd/shadow file update/rename failure rather than group parsing.
- **Risks:** Any name/GID drift versus `passwd`/`gshadow` can cause unrelated integrity failures (`grpck`-style issues) and mask the intended failure path.
- **Study notes:** Verify one-to-one group name parity with `gshadow`; here it appears intentionally complete, including `foo`.

## `config/etc/gshadow`
- **Purpose:** Secure group metadata companion to `/etc/group` for the same fixture.
- **Important symbols/config:** `/etc/gshadow` format `name:passwd:admins:members`; mostly `*` in password field (locked/no group password usage), empty admins/members.
- **Dependencies:** Should mirror `/etc/group` group names exactly for consistency checks.
- **Integration role:** Keeps group auth metadata present so test isolation remains on account-aging file update mechanics.
- **Risks:** Mixed markers (`*` vs `x` for some entries like `crontab`, `Debian-exim`) may trigger stricter validation tools depending on policy.
- **Study notes:** Compare with `/etc/group` in lockstep during debugging; mismatches are often side-noise in account-management tests.

## `config/etc/login.defs`
- **Purpose:** Shadow suite defaults/policy file used by account tools (`chage`, `useradd`, etc.) in the test environment.
- **Important symbols/config:**  
  `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7` (aging defaults);  
  `UID_MIN 1000`/`UID_MAX 60000`, `GID_MIN 100`/`GID_MAX 60000`;  
  `ENV_PATH`/`ENV_SUPATH`; `FAILLOG_ENAB yes`; `USERGROUPS_ENAB yes`.
- **Dependencies:** Consumed by shadow utilities at runtime; some options are PAM-overridden/obsolete (as comments note).
- **Integration role:** Establishes deterministic policy baseline so failure outcome is attributable to file-operation failure, not missing defaults.
- **Risks:** If parser behavior differs across shadow versions/PAM integration, some settings may be ignored, causing subtle test variance.
- **Study notes:** For `chage`-centric analysis, prioritize aging keys and any warnings about obsolete fields rather than full login policy surface.

## `config/etc/passwd`
- **Purpose:** Primary account database fixture, including test account `foo`.
- **Important symbols/config:** `/etc/passwd` format `name:passwd:UID:GID:GECOS:home:shell`; most system accounts use `*`; `foo:abc:1000:1000::/nonexistent:/bin/sh`.
- **Dependencies:** Username/UID/GID should align with `/etc/shadow` and `/etc/group`.
- **Integration role:** Likely central to this scenario (`rename_passwd_failure`): file rewrite/atomic-rename path for passwd is the failure target.
- **Risks:** `foo` has a direct passwd-field value (`abc`) instead of common `x` indirection; this and other passwd/shadow inconsistencies can alter code paths and warnings.
- **Study notes:** Track whether `chage` touches `passwd` directly in this fixture versus only shadow; this file strongly suggests intentional legacy/inconsistent state to force a specific branch.

## `config/etc/shadow`
- **Purpose:** Secure password/aging database used by `chage`.
- **Important symbols/config:** `/etc/shadow` format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; root has MD5-style hash, many system accounts `*`, `Debian-exim` and `foo` are locked with `!`; aging values mostly `12977:0:99999:7`.
- **Dependencies:** Should match `/etc/passwd` usernames one-to-one; aging policy defaults relate to `login.defs`.
- **Integration role:** Primary storage for password aging operations; test likely verifies behavior when related file update/rename operations fail.
- **Risks:** Apparent mismatch (e.g., `bin` present in `passwd` but absent here) can trigger integrity-check noise and influence tool behavior depending on strictness.
- **Study notes:** Distinguish “locked account state” (`!`/`*`) from “aging metadata update path”; failures may be operational (rename/write) rather than semantic policy issues.

