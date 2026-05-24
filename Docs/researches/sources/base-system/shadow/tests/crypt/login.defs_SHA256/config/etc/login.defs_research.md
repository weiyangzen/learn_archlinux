# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256/config/etc/login.defs

Source group: `group-005160-bd90af304f24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256/config/etc/group`
- **Purpose:** Fixture for system group database in a shadow test scenario; supplies canonical group names/GIDs for account and auth tooling.
- **Important symbols/configuration:** Standard low-number system groups (`root:0`, `tty:5`, `shadow:42`, `users:100`, `nogroup:65534`) plus service groups (`www-data`, `Debian-exim`, `crontab`).
- **Dependencies:** Must align with [`passwd`](#sourcesbase-systemshadowtestscryptlogindefs_sha256configetcpasswd) primary GIDs and with [`gshadow`](#sourcesbase-systemshadowtestscryptlogindefs_sha256configetcgshadow) group-name parity.
- **Integration role:** Used by `groupadd/groupmod`, login/session permission resolution, and test setup for consistent UID/GID mapping.
- **Risks:** Any mismatch with `passwd`/`gshadow` can cause account lookup failures or misleading test results; presence/absence of service groups may affect deterministic expectations.
- **Study notes:** This looks like a Debian-style baseline fixture, intended for reproducible tests rather than a minimal synthetic dataset.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256/config/etc/gshadow`
- **Purpose:** Fixture for secure group metadata corresponding to `group`.
- **Important symbols/configuration:** Most groups have `*` (no valid group password). `crontab` and `Debian-exim` use `x`, indicating shadowed group password semantics.
- **Dependencies:** One-to-one name correspondence with `group` is required.
- **Integration role:** Read by shadow/group management utilities when validating or updating group security attributes.
- **Risks:** Divergence from `group` entries can break group administration paths in tests.
- **Study notes:** The file is intentionally sparse (no admins/members lists), emphasizing structural validity over membership complexity.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256/config/etc/login.defs`
- **Purpose:** Central policy fixture for shadow/login behavior, especially crypt method selection for this test case.
- **Important symbols/configuration:**
- `ENCRYPT_METHOD SHA256` is the key test knob.
- Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
- UID/GID allocation ranges: `UID_MIN 1000`, `GID_MIN 100`.
- Auth/session controls: `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`, `SYSLOG_SU_ENAB yes`, `FTMP_FILE /var/log/btmp`.
- Environment defaults: `ENV_SUPATH`, `ENV_PATH`; tty perms `TTYGROUP tty`, `TTYPERM 0600`.
- **Dependencies:** Consumed by shadow utilities and login-related programs; interaction with PAM is explicitly noted (many options marked obsolete-by-PAM).
- **Integration role:** Defines runtime defaults during tests of account/password tooling under `login.defs_SHA256`.
- **Risks:** Large number of PAM-obsoleted keys can mislead if test assumptions expect direct enforcement by shadow instead of PAM.
- **Study notes:** `ENCRYPT_METHOD` affects newly generated password hashes; it does not retroactively rehash existing entries.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256/config/etc/passwd`
- **Purpose:** Fixture for public account database (identity, UID/GID, home, shell).
- **Important symbols/configuration:** System/service accounts only; `root` uses `/bin/bash`, most service users use `/bin/sh`, `Debian-exim` uses `/bin/false`, `nobody` is `65534`.
- **Dependencies:** Primary GIDs must exist in `group`; secure password state is delegated to `shadow`.
- **Integration role:** Baseline identity map for login/account tools in this test configuration.
- **Risks:** UID/GID inconsistencies versus `group` or missing counterpart in `shadow` can invalidate auth/account tests.
- **Study notes:** No regular human user (`UID >= 1000`) is present, so fixture focuses on system-account behavior.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256/config/etc/shadow`
- **Purpose:** Secure password/aging fixture paired with `passwd`.
- **Important symbols/configuration:**
- `root` hash is `$1$...` (MD5-crypt format), with aging fields `:12991:0:99999:7:::`.
- Most system accounts are locked with `*`; `Debian-exim` is disabled with `!`.
- **Dependencies:** Entry names must match `passwd`; password policy defaults in `login.defs` influence new/changed hashes.
- **Integration role:** Primary auth credential source for shadow-aware login and password utilities in the test.
- **Risks:** Notable test nuance: file path says `login.defs_SHA256`, but existing `root` hash is MD5 (`$1$`), so tests must distinguish “hashing policy for new passwords” vs “format of preexisting hashes.”
- **Study notes:** This mismatch is likely intentional to verify behavior during transitions/config-driven hash generation rather than static hash-format uniformity.

