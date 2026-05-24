# Research: sources/base-system/shadow/tests/failures/useradd/01_useradd_open_passwd_failure/config/etc/login.defs

Source group: `group-005463-7fd63e0e8a30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/useradd/01_useradd_open_passwd_failure/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `useradd` failure test case; provides a realistic pre-existing group database.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) with fixed low GIDs; `users` at GID `100`, service groups like `crontab` (`101`) and `Debian-exim` (`102`).
- **Dependencies:** Must stay structurally consistent with `/etc/gshadow` (same group names) and with primary GIDs referenced in `/etc/passwd`.
- **Integration role:** `useradd` reads this when resolving default/primary groups and checking GID availability/collisions.
- **Risks:** Any mismatch with `/etc/gshadow` or `/etc/passwd` can cause side failures unrelated to the intended “open passwd failure” path.
- **Study notes:** This file looks like a Debian-era snapshot used to emulate a normal system state before fault injection.

### `sources/base-system/shadow/tests/failures/useradd/01_useradd_open_passwd_failure/config/etc/gshadow`
- **Purpose:** Secure group metadata companion fixture for `/etc/group`.
- **Important symbols/config:** Entries mostly use `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x` in this fixture.
- **Dependencies:** Name parity with `/etc/group` is critical; field format is `group:passwd:admins:members`.
- **Integration role:** Ensures `useradd`/shadow tools see a complete group+gshadow environment rather than failing early on missing metadata.
- **Risks:** Divergence from `/etc/group` could shift test behavior from passwd-open failure to group database consistency errors.
- **Study notes:** This fixture is conservative: no explicit group admins/members lists, minimizing unrelated complexity.

### `sources/base-system/shadow/tests/failures/useradd/01_useradd_open_passwd_failure/config/etc/login.defs`
- **Purpose:** Runtime policy fixture used by `useradd` and related shadow utilities.
- **Important symbols/config:**  
  - `UID_MIN 1000`, `UID_MAX 60000`  
  - `GID_MIN 100`, `GID_MAX 60000`  
  - `MAIL_DIR /var/mail`  
  - `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`  
  - `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`
- **Dependencies:** Parsed by shadow tools; interacts with account creation behavior and defaults when adding users/groups.
- **Integration role:** Provides deterministic defaults so the test isolates the targeted passwd-open error instead of policy-related variation.
- **Risks:** Legacy/obsolete directives are present (commented), but active values still affect behavior; changing UID/GID ranges can alter created IDs and test expectations.
- **Study notes:** File is heavily documented; for this failure test, the key value is stable, predictable user/group allocation policy.

### `sources/base-system/shadow/tests/failures/useradd/01_useradd_open_passwd_failure/config/etc/passwd`
- **Purpose:** Primary account database fixture that `useradd` is expected to open/modify during account creation.
- **Important symbols/config:** Standard system/service accounts only; no regular UID>=1000 user entries; includes `nobody` (`65534`) and `Debian-exim` (`102`).
- **Dependencies:** UID/GID references must align with `/etc/group`; account names should align with `/etc/shadow`.
- **Integration role:** Central object for this scenario: test name indicates a forced failure in opening this file.
- **Risks:** If this file content becomes malformed, test may fail for parse/validation reasons rather than open failure semantics.
- **Study notes:** Sparse, controlled dataset helps isolate I/O error handling in `useradd`.

### `sources/base-system/shadow/tests/failures/useradd/01_useradd_open_passwd_failure/config/etc/shadow`
- **Purpose:** Password-aging/auth metadata fixture paired with `/etc/passwd`.
- **Important symbols/config:**  
  - `root` has an MD5-style hash (`$1$...`)  
  - Most system users use `*` (locked)  
  - `Debian-exim` uses `!` (disabled login)  
  - Aging fields mostly `12977/12991:0:99999:7`
- **Dependencies:** Account-name parity with `/etc/passwd` is required.
- **Integration role:** Keeps the account database complete so `useradd` runs through normal account-management pathways before hitting the injected passwd-open failure.
- **Risks:** Real hash material in fixtures can be a hygiene concern if reused outside tests; mismatched names with `/etc/passwd` can produce unrelated failures.
- **Study notes:** This is a realistic historical shadow layout intended for compatibility-style regression testing, not modern hardened defaults.

