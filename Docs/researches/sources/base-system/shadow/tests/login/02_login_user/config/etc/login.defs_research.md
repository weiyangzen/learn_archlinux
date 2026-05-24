# Research: sources/base-system/shadow/tests/login/02_login_user/config/etc/login.defs

Source group: `group-006583-6609776aa70a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/login/02_login_user/config/etc/group`
- **Purpose:** Static group database for the `shadow` login test fixture; provides canonical GID/name mapping during account resolution.
- **Important entries:** `myuser:x:424242:` aligns with `passwd` primary GID for `myuser`; standard system groups (`root`, `tty`, `sudo`, etc.) create a Debian-like baseline.
- **Dependencies:** Used with `passwd` (primary GID lookup), `gshadow` (secure group metadata), and NSS/libc group resolution in the test runtime.
- **Integration role:** Ensures login/session setup can resolve primary/supplementary groups without relying on host `/etc/group`.
- **Risks / study notes:** `testsuite` has GID `424243` in `passwd` but no matching group here, which can surface behavior differences (fallback numeric GID handling vs strict group-name expectations).

### `sources/base-system/shadow/tests/login/02_login_user/config/etc/gshadow`
- **Purpose:** Secure group shadow database paired with `group`.
- **Important entries:** Most groups are locked with `*`; `crontab`, `Debian-exim`, `myuser` use `x` placeholder (password in gshadow field semantics still effectively non-interactive here).
- **Dependencies:** Parsed by shadow group tools/newgrp; complements `/etc/group` line-for-line.
- **Integration role:** Makes fixture realistic for systems expecting both `group` and `gshadow`.
- **Risks / study notes:** Any mismatch with `/etc/group` membership/admin fields can cause subtle group-management test failures; current file keeps empty member/admin lists consistently.

### `sources/base-system/shadow/tests/login/02_login_user/config/etc/login.defs`
- **Purpose:** Global defaults for shadow/login utilities in the fixture.
- **Important configuration:** `FAILLOG_ENAB yes`, `LOG_UNKFAIL_ENAB no`, `SYSLOG_SU_ENAB yes`, `TTYGROUP tty`, `TTYPERM 0600`, `PASS_MAX_DAYS 99999`, `UID_MIN 1000`, `GID_MIN 100`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`, `DEFAULT_HOME yes`, `USERGROUPS_ENAB yes`.
- **Dependencies:** Interacts with shadow tools and partially with PAM stack; comments explicitly note many knobs are PAM-obsoleted.
- **Integration role:** Supplies deterministic policy defaults so login tests run with known retry/timeout/tty/account-aging behavior.
- **Risks / study notes:** In PAM-enabled runs, several settings may be overridden, so test expectations must distinguish shadow-native vs PAM-enforced behavior.

### `sources/base-system/shadow/tests/login/02_login_user/config/etc/passwd`
- **Purpose:** Account identity database for login test users and baseline system users.
- **Important entries:**  
  `myuser:x:424242:424242::/home/:/bin/sh` (intended login target).  
  `testsuite::424243:424243::/home:/bin/bash` has empty password field in `passwd` and no corresponding `shadow` entry.
- **Dependencies:** Must align with `shadow` for password auth, and with `group` for primary GID resolution.
- **Integration role:** Drives UID/GID/home/shell resolution during login/session initialization.
- **Risks / study notes:** `testsuite` inconsistency (missing in `shadow`, missing group `424243`) is likely an edge-case fixture; can trigger auth/account-path divergence across libc/PAM configurations.

### `sources/base-system/shadow/tests/login/02_login_user/config/etc/shadow`
- **Purpose:** Secure password/auth aging database for accounts in this fixture.
- **Important entries:** `myuser` has a set hash; `root` has a hash; many system users are locked with `*`; `Debian-exim` locked with `!`; aging fields use `:0:99999:7`.
- **Dependencies:** Paired with `passwd`; consumed by PAM `pam_unix`/shadow auth paths.
- **Integration role:** Defines which accounts are actually authenticable in the test (`myuser` expected yes, locked accounts no).
- **Risks / study notes:** `testsuite` is absent despite being in `passwd`, useful for negative-path coverage but easy to misread as fixture corruption unless documented in test intent.

