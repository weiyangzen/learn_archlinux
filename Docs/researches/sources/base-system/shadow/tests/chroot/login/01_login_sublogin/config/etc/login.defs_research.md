# Research: sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config/etc/login.defs

Source group: `group-004725-1028bcb8ec01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config/etc/group`
- **Purpose:** Static group database fixture for the `login/01_login_sublogin` chroot test environment.
- **Important symbols/configuration:** Mostly Debian-style system groups plus custom `myuser:x:424242:`; `users` at GID 100 and `nogroup` at 65534 are present.
- **Dependencies:** Must align with [`.../etc/passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config/etc/passwd) primary GIDs and with [`.../etc/gshadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config/etc/gshadow) group names.
- **Integration role:** Supplies name↔GID resolution and supplemental group definitions during login/sublogin test execution.
- **Risks:** Any mismatch with `passwd`/`gshadow` can cause auth/session setup failures; high custom GID `424242` is unusual and may expose assumptions in code under test.
- **Study notes:** Good fixture for validating parser handling of broad legacy/system group sets and non-default numeric IDs.

### `sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config/etc/gshadow`
- **Purpose:** Shadowed group credential/admin file paired with `group` for the same chroot fixture.
- **Important symbols/configuration:** Most entries use `*` (locked/no usable group password); a few use `x` (`crontab`, `Debian-exim`, `myuser`) with empty admin/member lists.
- **Dependencies:** Group names must match [`.../etc/group`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config/etc/group) exactly.
- **Integration role:** Enables group-security code paths (group password/ownership metadata) for login tools that consult gshadow.
- **Risks:** Mixed `*`/`x` markers may trigger edge-case behavior in strict validators; missing/extra group entries would desynchronize identity state.
- **Study notes:** Useful for testing that tools tolerate empty admin/member fields and mixed lock markers.

### `sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config/etc/login.defs`
- **Purpose:** Main login/shadow behavior configuration fixture for the test chroot.
- **Important symbols/configuration:**  
  - `MAIL_DIR /var/mail`, `FAILLOG_ENAB yes`, `FTMP_FILE /var/log/btmp`.  
  - `SYSLOG_SU_ENAB yes`, `SYSLOG_SG_ENAB yes`, `SU_NAME su`.  
  - `TTYGROUP tty`, `TTYPERM 0600`.  
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.  
  - ID ranges: `UID_MIN 1000..60000`, `GID_MIN 100..60000`.  
  - Login controls: `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`, `DEFAULT_HOME yes`, `USERGROUPS_ENAB yes`.
- **Dependencies:** Consumed by shadow/login utilities; many knobs are documented as PAM-obsoleted, so effective behavior also depends on PAM stack in chroot.
- **Integration role:** Provides deterministic defaults for account/login flows during test execution, especially su/newgrp logging, tty perms, retry/timeout behavior.
- **Risks:** Test expectations may drift if PAM overrides these settings; comments indicate several options are legacy/no-op in PAM-enabled setups.
- **Study notes:** Distinguish “parsed but overridden by PAM” vs “actively enforced by shadow tools” when interpreting test outcomes.

### `sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config/etc/passwd`
- **Purpose:** User account database fixture for login tests.
- **Important symbols/configuration:**  
  - Standard system users plus custom `myuser` (UID/GID `424242`) and `testsuite` (UID/GID `424243`).  
  - `Debian-exim` shell `/bin/false` (non-login service account).  
  - `myuser` line uses shell `*/bin/sh` (nonstandard-looking token).  
  - `testsuite` has empty password field in `passwd` and no corresponding `shadow` entry in provided file set.
- **Dependencies:** UID/GID and names must map to [`.../etc/group`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config/etc/group); shadow-backed auth expected via [`.../etc/shadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config/etc/shadow) for users present there.
- **Integration role:** Drives account lookup, home/shell resolution, and login eligibility paths for test scenarios.
- **Risks:** Potentially malformed/edge-case fields (`*/bin/sh`, empty passwd field, absent shadow entry) can cause parser or auth-path divergence; likely intentional but fragile.
- **Study notes:** This file appears designed to exercise mixed account states (system locked users, real user, service account, edge-case test user).

### `sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config/etc/shadow`
- **Purpose:** Secure password/aging database fixture paired with `passwd`.
- **Important symbols/configuration:**  
  - `root` and `myuser` have MD5-style hashes (`$1$...`).  
  - Most system accounts are locked with `*`; `Debian-exim` is locked with `!`.  
  - Aging values mostly `:12977/12991:0:99999:7`.
- **Dependencies:** Must correspond to usernames in [`.../etc/passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config/etc/passwd); missing users there are ignored, missing shadow entries may trigger fallback/denial depending on NSS/PAM config.
- **Integration role:** Provides actual credential material and expiration policy for login/sublogin auth tests.
- **Risks:** MD5 hashes are weak by modern standards (acceptable for fixtures, unsafe for real systems); root hash presence in repo fixture would be critical if reused outside isolated tests.
- **Study notes:** Good source for testing lock-state interpretation differences (`*` vs `!`) and shadow aging parsing.

