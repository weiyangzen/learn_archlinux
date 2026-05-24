# Research: sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/config_chroot/etc/login.defs

Source group: `group-004665-47049814aba0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/config_chroot/etc/group`
- **Purpose:** Group database fixture for the chrooted `chgpasswd` root-mode test.
- **Important symbols/configuration:** Standard system groups (`root`, `daemon`, `tty`, etc.), test-specific regular group `myuser:x:424242:`, `nogroup:x:65534:`, and Debian-style service groups (`Debian-exim`, `www-data`).
- **Dependencies:** Must align with `passwd` primary GIDs and with `gshadow` group-name coverage.
- **Integration role:** Provides group existence/GID mapping so password-change flows can resolve user->group metadata inside chroot.
- **Risks:** If any user’s primary GID in `passwd` is missing here, account handling can fail or behave inconsistently. High numeric test IDs reduce collision risk but can hide assumptions in code paths.
- **Study notes:** Compare group-name set against `gshadow`; verify `myuser` GID `424242` consistency with `passwd`.

### FILE: `sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/config_chroot/etc/gshadow`
- **Purpose:** Shadowed group security file fixture paired with `etc/group`.
- **Important symbols/configuration:** Most entries use `*` (locked/no group password). `crontab`, `Debian-exim`, `myuser` use `x` placeholder.
- **Dependencies:** Entry names should match `group`; tools expecting synchronized group databases may validate both.
- **Integration role:** Lets test environment mimic real group-password metadata layout while focusing on user password updates.
- **Risks:** `group` includes `disk`, but `gshadow` excerpt does not include `disk`; this mismatch may be intentional for robustness coverage, but could also trigger strict-consistency checks.
- **Study notes:** Confirm whether the test expects tolerant behavior for missing `gshadow` records.

### FILE: `sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/config_chroot/etc/login.defs`
- **Purpose:** Policy/config fixture for shadow utilities in the chroot.
- **Important symbols/configuration:**  
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`  
  - UID/GID auto-allocation ranges: `UID_MIN/GID_MIN 1000`, max `60000`  
  - Logging knobs (`SYSLOG_SU_ENAB yes`, `FAILLOG_ENAB yes`)  
  - Shell/TTY/PATH defaults (`ENV_SUPATH`, `ENV_PATH`, `TTYGROUP tty`, `TTYPERM 0600`)  
  - `USERGROUPS_ENAB yes`, `UMASK 022`
- **Dependencies:** Read by multiple shadow tools; effective behavior may still be PAM-driven for some options (as comments note).
- **Integration role:** Supplies deterministic defaults so behavior under chroot is reproducible during tests.
- **Risks:** Many options are marked obsolete/PAM-overridden; tests relying on them may differ across build/runtime environments.
- **Study notes:** For `chgpasswd`, focus on whether aging/hash-related defaults are consulted directly or bypassed by command flags/PAM path.

### FILE: `sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/config_chroot/etc/passwd`
- **Purpose:** User account database fixture for chroot test.
- **Important symbols/configuration:**  
  - `root` with `/bin/bash`; many system users with `/bin/sh`  
  - `Debian-exim` shell `/bin/false`  
  - `myuser:x:424242:424242` test account  
  - `testsuite::424243:424243` has empty password field in `passwd` (non-shadow style marker)
- **Dependencies:** Must align with `shadow` for password material and with `group` for GIDs.
- **Integration role:** Defines target users that `chgpasswd` may update, including non-root test identities.
- **Risks:** `testsuite` appears in `passwd` but not in `shadow`; behavior depends on whether utilities expect complete shadow coverage. Empty password field can be security-relevant outside isolated tests.
- **Study notes:** Track how `chgpasswd` handles users lacking a shadow entry in this fixture.

### FILE: `sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/config_chroot/etc/shadow`
- **Purpose:** Password hash/aging fixture backing `passwd` entries.
- **Important symbols/configuration:**  
  - `root` and `myuser` have MD5-crypt hashes (`$1$...`)  
  - Most system users are locked with `*`  
  - `Debian-exim` uses `!` (disabled login)  
  - Aging fields mostly `:12977:0:99999:7:::`
- **Dependencies:** Correlates with `passwd` usernames; hash algorithm compatibility may interact with tool defaults and libc `crypt`.
- **Integration role:** Primary data `chgpasswd` updates when shadow mode is active.
- **Risks:** MD5-crypt is weak by modern standards (acceptable only as test fixture). Missing `testsuite` shadow entry vs `passwd` may intentionally test edge handling.
- **Study notes:** Verify expected post-test mutation points (likely `myuser`/target accounts) and whether the test asserts hash prefix transitions or only update success.

