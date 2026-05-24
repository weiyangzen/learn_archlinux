# Research: sources/base-system/shadow/tests/chage/35_chage_interactive-W-1/config/etc/login.defs

Source group: `group-004645-c1329283b8fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/35_chage_interactive-W-1/config/etc/group`

- **Purpose:** Fixture for `/etc/group` in a `shadow` test environment, providing group name-to-GID mappings.
- **Important symbols/configuration:** Standard Debian-like system groups plus `foo:x:1000:`; format is `group:passwd_field:gid:members`.
- **Dependencies:** Must align with `/etc/gshadow` entries; referenced by `/etc/passwd` primary/supplementary GIDs.
- **Integration role:** Gives `chage` test sandbox a realistic group database while focusing test logic on account aging.
- **Risks:** `passwd` users `myuser1..7` use GID `424242`, but no group `424242` exists here; could expose behavior differences if tooling validates group existence.
- **Study notes:** Check 1:1 group-name parity with `gshadow`; member lists are empty throughout, so group membership is not the tested axis.

### FILE: `sources/base-system/shadow/tests/chage/35_chage_interactive-W-1/config/etc/gshadow`

- **Purpose:** Secure group database companion for `/etc/group`.
- **Important symbols/configuration:** Mostly `*` (no group password / locked), with `x` for `crontab` and `Debian-exim`; format `group:passwd:admins:members`.
- **Dependencies:** Should mirror `/etc/group` names exactly; consumed by shadow-suite group-aware utilities.
- **Integration role:** Completes a realistic NSS/shadow config so account-management tools run in test harness without missing files.
- **Risks:** Inconsistent password markers (`*` vs `x`) may affect tests that inspect group password semantics, though likely irrelevant to `chage`.
- **Study notes:** Admin/member fields are empty for all groups, minimizing unrelated variability.

### FILE: `sources/base-system/shadow/tests/chage/35_chage_interactive-W-1/config/etc/login.defs`

- **Purpose:** Global defaults for shadow/login utilities in the test config root.
- **Important symbols/configuration:** `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`; also UID/GID ranges, logging flags, PATH defaults.
- **Dependencies:** Read by shadow tools (`chage`, `useradd`, etc.); many auth behaviors noted as PAM-overridden.
- **Integration role:** Establishes baseline aging defaults so `chage` interactive `-W -1` behavior can be contrasted against default warn age (`7`).
- **Risks:** Debian- and PAM-centric assumptions; obsolete options remain commented and could confuse interpretation if copied elsewhere.
- **Study notes:** For this test, focus on how explicit shadow warn/inactive/expire fields should change versus defaults from `login.defs`.

### FILE: `sources/base-system/shadow/tests/chage/35_chage_interactive-W-1/config/etc/passwd`

- **Purpose:** Account identity fixture for the test environment.
- **Important symbols/configuration:** System users plus `myuser1..myuser7` (`UID 424242..424248`, shared primary `GID 424242`, shell `/bin/bash`, home `/home`).
- **Dependencies:** Password/aging state is in `/etc/shadow`; GID resolution depends on `/etc/group`.
- **Integration role:** Supplies concrete test subjects that map to differentiated aging states in `shadow`.
- **Risks:** Primary group `424242` missing from `group`; all test users sharing `/home` is synthetic and may hide home-dir-specific issues.
- **Study notes:** Treat `myuser*` as scenario matrix keys; actual password validity is secondary to aging-field transitions.

### FILE: `sources/base-system/shadow/tests/chage/35_chage_interactive-W-1/config/etc/shadow`

- **Purpose:** Core aging/password-state fixture for validating `chage` behavior.
- **Important symbols/configuration:** Format `user:hash:lastchg:min:max:warn:inactive:expire:flag`; `*` disabled accounts, `!` locked (`Debian-exim`), hashes use `$1$` (MD5-crypt).
- **Dependencies:** Must correspond to `/etc/passwd` usernames; defaults conceptually relate to `login.defs`.
- **Integration role:** Encodes multiple edge cases for interactive warning-day updates (`-W -1`) and adjacent fields.
- **Risks:** Real hash-looking values in repo (test-only but still sensitive style); special values (`0`, `1`, empty) for `inactive/expire` are easy to misinterpret.
- **Study notes:** Scenario spread appears intentional:  
  `myuser1` baseline; `myuser2` non-default min/max/warn; `myuser3/4` set `expire=0/1`; `myuser5` `inactive=0`; `myuser6/7` `inactive=1`. This supports checking whether `chage` only touches warn-days and preserves unrelated aging fields.

