# Research: sources/base-system/shadow/tests/login/01_login_prompt/config/etc/login.defs

Source group: `group-006581-838d7c2abc7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/shadow/tests/login/01_login_prompt/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/login/01_login_prompt/config/etc/group)
- **Purpose:** `group(5)` fixture for the login test environment; defines local group namespace and GID mapping.
- **Important symbols/configuration:** Standard system groups (`root`, `tty`, `sudo`, etc.) plus test-specific `myuser:x:424242:`.
- **Dependencies:** Consumed via NSS `files` backend by `login`, PAM modules, and libc account/group lookups.
- **Integration role:** Must align with `passwd` primary/supplementary GIDs so login/session setup can resolve group ownership/permissions.
- **Risks:** Inconsistency risk if GIDs diverge from `passwd`; high custom GID values may hide edge cases related to UID/GID range assumptions.
- **Study notes:** No supplementary members listed; fixture appears focused on deterministic baseline rather than group membership behavior.

## [sources/base-system/shadow/tests/login/01_login_prompt/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/login/01_login_prompt/config/etc/gshadow)
- **Purpose:** Shadow-group credential/control fixture (`gshadow(5)`) paired with `etc/group`.
- **Important symbols/configuration:** Most entries use `*` (no valid group password); some use `x` (`crontab`, `Debian-exim`, `myuser`), with empty admin/member lists.
- **Dependencies:** Read by shadow utilities (`gpasswd`, `newgrp`, `sg`) and potentially PAM/group-auth flows.
- **Integration role:** Complements `group` file to emulate realistic local auth DB layout for login-related tests.
- **Risks:** `x`/`*` semantics depend on tool interpretation; mismatches with `group` entries can cause undefined or test-flaky behavior.
- **Study notes:** File is exhaustive vs `group`, suggesting the test wants complete account DB consistency, not minimal stubs.

## [sources/base-system/shadow/tests/login/01_login_prompt/config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/login/01_login_prompt/config/etc/login.defs)
- **Purpose:** Shadow/login policy fixture controlling fallback behavior for `login` and related tools.
- **Important symbols/configuration:**  
- `FAILLOG_ENAB yes`, `FTMP_FILE /var/log/btmp`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60` control failure handling/logging.
- `TTYGROUP tty`, `TTYPERM 0600` set terminal ownership/mode post-login.
- Password aging defaults (`PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`).
- `DEFAULT_HOME yes`, `USERGROUPS_ENAB yes`, `SYSLOG_SU_ENAB yes`.
- UID/GID allocation ranges (`UID_MIN 1000`, `GID_MIN 100`) mostly relevant to account creation tools.
- **Dependencies:** Used by shadow suite binaries; many options are superseded by PAM per comments.
- **Integration role:** Provides deterministic non-PAM/fallback policy surface for the login prompt test harness.
- **Risks:** `ENV_PATH`/`ENV_SUPATH` are commented despite being documented as required; behavior may rely on defaults or external PAM/env setup.
- **Study notes:** Heavy Debian-oriented commentary indicates this fixture likely mirrors distro defaults to reproduce real-world behavior.

## [sources/base-system/shadow/tests/login/01_login_prompt/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/login/01_login_prompt/config/etc/passwd)
- **Purpose:** Primary account database fixture (`passwd(5)`) for login prompt test cases.
- **Important symbols/configuration:**  
- `myuser:x:424242:424242::/home/:/bin/sh` is the main non-system test user.
- `testsuite::424243:424243::/home:/bin/bash` has an **empty password field** (not `x`), which is atypical and likely intentional for edge-case behavior.
- System/service users mostly shell-locked or non-login (`/bin/false`, `/bin/sh` with service homes).
- **Dependencies:** Joined with `shadow`, `group`, `gshadow` through NSS `files`.
- **Integration role:** Supplies usernames, UID/GID, home/shell metadata used at prompt/auth/session setup.
- **Risks:** `testsuite` missing `x` and lacking matching `shadow` entry can trigger fallback/legacy auth paths or login rejection depending on configuration.
- **Study notes:** Presence of both `myuser` and `testsuite` suggests coverage of normal shadow-backed auth plus malformed/legacy account record handling.

## [sources/base-system/shadow/tests/login/01_login_prompt/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/login/01_login_prompt/config/etc/shadow)
- **Purpose:** Secure password-aging/auth data fixture (`shadow(5)`) for accounts in `passwd`.
- **Important symbols/configuration:**  
- `root` and `myuser` have real hashed passwords using `$1$` (MD5 crypt format).
- Most system accounts are locked with `*`; `Debian-exim` locked with `!`.
- Aging fields are broadly uniform (`0:99999:7`).
- **Dependencies:** Read by `login`/PAM (`pam_unix`) and shadow tools for password verification and aging checks.
- **Integration role:** Defines which accounts are authentically usable during login prompt tests (`myuser` likely positive path).
- **Risks:** MD5 crypt is weak by modern standards (acceptable in test fixtures but not production-like security). `testsuite` has no shadow entry despite existing in `passwd`.
- **Study notes:** Hash-bearing entries are minimal, indicating the test likely isolates prompt/auth transitions rather than broad account-matrix validation.

