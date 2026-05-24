# Research: sources/base-system/shadow/tests/su/09/config/etc/login.defs

Source group: `group-006963-0e287395c115`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/su/09/config/etc/group`
- **Purpose:** Static group database fixture for `shadow` test `su/09`; defines canonical GID map and named system/user groups.
- **Important symbols/configuration:** Standard Debian-like system groups (`root`, `tty`, `sudo`, `nogroup`) plus test-specific `myuser:x:424242:`; uses `x` placeholder for group password field.
- **Dependencies:** Parsed with `/etc/group` semantics by libc NSS (`files`) and shadow tools (`su`, `newgrp`, `sg`).
- **Integration role:** Supplies supplementary/primary group name resolution during test account and privilege transitions.
- **Risks:** If paired files drift, UID/GID lookups can become inconsistent; notable absence of a `424243` group while `passwd` contains `testsuite` with GID `424243`.
- **Study notes:** Cross-check with `passwd` primary GIDs and `gshadow` group entries to understand expected/passive failure behavior.

## `sources/base-system/shadow/tests/su/09/config/etc/gshadow`
- **Purpose:** Shadowed group credential/admin fixture matching `group` for test isolation.
- **Important symbols/configuration:** Most entries `*` (locked group password); `crontab`, `Debian-exim`, `myuser` use `x`; no listed group admins/members (`::`).
- **Dependencies:** Used by shadow-aware group management/auth paths; read with `/etc/gshadow` format rules.
- **Integration role:** Complements `group` so tests can exercise group-password policy handling without real secrets.
- **Risks:** Any mismatch with `group` names can trigger parser or authorization edge cases; no membership lists means tests likely rely on primary groups only.
- **Study notes:** Compare row-for-row with `group`; differences from typical production `gshadow` (admins/members) are likely intentional minimalism.

## `sources/base-system/shadow/tests/su/09/config/etc/login.defs`
- **Purpose:** Policy/config fixture controlling default behavior for login/shadow utilities during `su` tests.
- **Important symbols/configuration:**  
  - `SYSLOG_SU_ENAB yes`, `SYSLOG_SG_ENAB yes` (su/newgrp syslog behavior)  
  - `SU_NAME su` (argv display style for `su -`)  
  - `FTMP_FILE /var/log/btmp`, `FAILLOG_ENAB yes`  
  - `TTYGROUP tty`, `TTYPERM 0600`  
  - Password aging defaults (`PASS_MAX_DAYS 99999`, etc.)  
  - UID/GID allocation ranges (`UID_MIN 1000`, `GID_MIN 100`).
- **Dependencies:** Consumed by shadow tools; partly superseded by PAM per comments, so runtime behavior can depend on PAM stack in test harness.
- **Integration role:** Establishes deterministic non-default toggles relevant to `su` logging/identity presentation while keeping many options commented out.
- **Risks:** Some knobs are documented as obsolete/PAM-overridden; tests can become environment-sensitive if PAM policy leaks in.
- **Study notes:** For `su/09`, the highest-signal keys are `SYSLOG_SU_ENAB` and `SU_NAME`; many other settings are baseline distro defaults.

## `sources/base-system/shadow/tests/su/09/config/etc/passwd`
- **Purpose:** Account identity fixture defining users, UIDs/GIDs, homes, shells for the test scenario.
- **Important symbols/configuration:**  
  - `myuser:x:424242:424242::/home/:/bin/sh` (primary test user)  
  - `testsuite::424243:424243::/home:/bin/bash` (empty passwd field in `passwd`)  
  - System/service users and `root`.
- **Dependencies:** Parsed as `/etc/passwd`; cross-resolved against `shadow` for passwords and `group` for GIDs.
- **Integration role:** Drives who can be target/source account in `su` test flows, including shell selection and home-path effects.
- **Risks:** `testsuite` lacks corresponding `shadow` entry and its GID is absent from `group`; this is either intentional edge coverage or a potential fixture inconsistency.
- **Study notes:** `passwd` password field is mostly `x`, delegating auth to `shadow`; `testsuite` stands out as a deliberate corner-case candidate.

## `sources/base-system/shadow/tests/su/09/config/etc/shadow`
- **Purpose:** Secret/auth aging fixture for accounts in the test environment.
- **Important symbols/configuration:**  
  - `root` and `myuser` contain MD5-crypt hashes (`$1$...`)  
  - Most system accounts are locked with `*`  
  - `Debian-exim` uses `!` (disabled login)  
  - Aging fields mostly `:12977/12991:0:99999:7`.
- **Dependencies:** Used by PAM/shadow auth backends and `su` authentication checks.
- **Integration role:** Defines which accounts are authenticate-able versus locked, enabling controlled pass/fail `su` paths.
- **Risks:** Hashes are weak by modern standards (MD5-crypt) and repository-exposed; acceptable for test fixtures but should never be production-like guidance.
- **Study notes:** No `testsuite` entry here, reinforcing that fixture likely probes missing-shadow-account behavior.

