# Research: sources/base-system/shadow/tests/failures/pwconv/01_pwconv_open_passwd_failure/config/etc/login.defs

Source group: `group-005436-a640f270e954`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/pwconv/01_pwconv_open_passwd_failure/config/etc/group`
- **Purpose:** Group database fixture for the `pwconv` failure test environment.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, `tty`, etc.), service groups (`www-data`, `Debian-exim`), and test user group `foo:x:1000:`.
- **Dependencies:** Must align with `passwd` GIDs and with `gshadow` group names.
- **Integration role:** Provides the non-shadow group side used when account tooling validates user/group mappings during `pwconv` workflows.
- **Risks:** Any mismatch with `passwd`/`gshadow` (missing group, wrong GID) can create unrelated failures that mask the intended `open_passwd_failure` behavior.
- **Study notes:** Check that `foo` exists consistently across all account files; note `nogroup`/`nobody` conventions for UID/GID `65534`.

### FILE: `sources/base-system/shadow/tests/failures/pwconv/01_pwconv_open_passwd_failure/config/etc/gshadow`
- **Purpose:** Shadowed group database fixture paired with `group`.
- **Important symbols/config:** Most entries are locked with `*`; `crontab` and `Debian-exim` use `x`; `foo:*::`.
- **Dependencies:** Name set should mirror `/etc/group`; formatting is `group:passwd:admins:members`.
- **Integration role:** Represents secure group metadata layer expected by shadow utilities in the test root.
- **Risks:** Divergence from `/etc/group` can trigger group-sync errors unrelated to passwd-open failure path.
- **Study notes:** No explicit privileged group memberships are listed (empty member/admin fields), keeping fixture minimal.

### FILE: `sources/base-system/shadow/tests/failures/pwconv/01_pwconv_open_passwd_failure/config/etc/login.defs`
- **Purpose:** Global shadow/login policy fixture used by account-management tools during tests.
- **Important symbols/config:** `MAIL_DIR`, `ENV_SUPATH`, `ENV_PATH` (required comments), password aging (`PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`), UID/GID ranges (`UID_MIN 1000`, `GID_MIN 100`), `USERGROUPS_ENAB yes`, retry/timeout controls.
- **Dependencies:** Consumed by shadow utilities (including `pwconv` ecosystem), PAM interactions noted in comments.
- **Integration role:** Stabilizes defaults so test behavior depends less on host config and more on fixture state.
- **Risks:** If parser behavior differs by shadow version, legacy/obsolete keys or comments could alter warning/noise output and affect brittle tests.
- **Study notes:** This file is Debian-flavored and heavily annotated; for test intent, focus on active key-value lines, not historical commentary.

### FILE: `sources/base-system/shadow/tests/failures/pwconv/01_pwconv_open_passwd_failure/config/etc/passwd`
- **Purpose:** Primary passwd database fixture that `pwconv` reads/converts.
- **Important symbols/config:** Standard system/service accounts plus test user `foo:x:1000:1000::/nonexistent:/bin/sh`; password field uses `x` (shadow in `/etc/shadow`).
- **Dependencies:** UID/GID mappings depend on `/etc/group`; account names should match `/etc/shadow`.
- **Integration role:** Central input for `pwconv`; this specific failure case is named around inability to open this file.
- **Risks:** Inconsistent entries vs `/etc/shadow` can produce conversion/sync errors distinct from file-open failure.
- **Study notes:** `Debian-exim` uses `/bin/false`; many service users are non-login shells, matching realistic baseline data.

### FILE: `sources/base-system/shadow/tests/failures/pwconv/01_pwconv_open_passwd_failure/config/etc/shadow`
- **Purpose:** Shadow password database fixture paired with `passwd`.
- **Important symbols/config:** `root` has an MD5-crypt style hash (`$1$...`); many system users locked with `*`; `Debian-exim` and `foo` locked with `!`; aging fields present.
- **Dependencies:** Username set must stay synchronized with `/etc/passwd`; aging defaults relate to `login.defs`.
- **Integration role:** Represents expected shadow state in the test root when `passwd` uses `x` placeholders.
- **Risks:** Hash algorithm/aging parsing may vary across tool versions; mismatched users can cause sync failures not tied to open-passwd error injection.
- **Study notes:** Presence of preexisting `foo` entry suggests this fixture models a populated, consistent account DB before failure-trigger mechanics outside these files.

