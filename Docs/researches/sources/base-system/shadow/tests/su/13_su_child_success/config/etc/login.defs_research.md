# Research: sources/base-system/shadow/tests/su/13_su_child_success/config/etc/login.defs

Source group: `group-006976-64ac21e7d541`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/su/13_su_child_success/config/etc/group`
- **Purpose:** Group database fixture for `su` test scenario `13_su_child_success`; provides deterministic GID/name mapping.
- **Important symbols/config:** Standard system groups plus test-specific `myuser:x:424242:`. Includes `users:x:100:` and `nogroup:x:65534:`.
- **Dependencies:** Must align with `passwd` primary GIDs and `gshadow` group entries (name parity is critical).
- **Integration role:** Lets `su` child process resolve supplementary/primary groups during account switch.
- **Risks:** Static high GID (`424242`) and Debian-like group set are distro-assumptive; missing or mismatched group names across files can cause NSS lookup failures.
- **Study notes:** This file is mostly completeness scaffolding; the key test-relevant line is the `myuser` group presence.

### FILE: `sources/base-system/shadow/tests/su/13_su_child_success/config/etc/gshadow`
- **Purpose:** Shadow-group fixture paired with `group` for secure group metadata.
- **Important symbols/config:** Most entries use `*` (no group password), while `crontab`, `Debian-exim`, `myuser` use `x` placeholder style.
- **Dependencies:** Name set should match `group` exactly for consistent group resolution semantics.
- **Integration role:** Ensures shadow tools and group parsing in test environment see a valid `gshadow` file.
- **Risks:** Mixed `*` vs `x` styles may reflect parser-path coverage but could mask assumptions if code expects one convention.
- **Study notes:** No explicit admins/members lists are populated, so this fixture is about structural validity, not membership behavior.

### FILE: `sources/base-system/shadow/tests/su/13_su_child_success/config/etc/login.defs`
- **Purpose:** Runtime policy fixture controlling `login`/`su` defaults and logging behavior in test.
- **Important symbols/config:**  
  - `ENV_SUPATH`, `ENV_PATH` define post-`su` PATH behavior.  
  - `SU_NAME su` influences argv[0] style for `su -`.  
  - `SYSLOG_SU_ENAB no`, `SULOG_FILE /var/log/sulog` shape auditing expectations.  
  - `TTYGROUP tty`, `TTYPERM 0600` define tty permissions.  
  - `PASS_*`, `UID/GID_*` provide baseline account policy values.
- **Dependencies:** Consumed by shadow utilities; behavior may still be overridden by PAM stack (explicitly noted in comments).
- **Integration role:** Stabilizes config-sensitive branches so `su` child success test runs with known environment and logging defaults.
- **Risks:** Many options are PAM-obsoleted; test outcomes may differ on systems where PAM policy dominates. Logging paths may not exist in isolated test runners.
- **Study notes:** For `su` behavior analysis, prioritize `ENV_*`, `SU_NAME`, `SYSLOG_SU_ENAB`, and PAM interaction notes.

### FILE: `sources/base-system/shadow/tests/su/13_su_child_success/config/etc/passwd`
- **Purpose:** Account database fixture defining users, shells, homes, UID/GID mapping.
- **Important symbols/config:**  
  - `myuser:x:424242:424242::/home:/bin/bash` is the likely `su` target user.  
  - `testsuite::424243:424243::/home:/bin/bash` has empty passwd field.  
  - `root` and multiple service users mirror Debian-style baseline accounts.
- **Dependencies:** Must align with `shadow` (for password-auth users) and `group` (primary GIDs).
- **Integration role:** Provides identities that `su` resolves before spawning child shell/command.
- **Risks:** `testsuite` lacks corresponding `shadow` entry in provided fixture, which can trigger fallback or failure paths depending on NSS/PAM config; `/home` is generic and may be absent.
- **Study notes:** Distinguish authentication subjects (`myuser`, possibly caller account) from passive system accounts that just fill realistic namespace.

### FILE: `sources/base-system/shadow/tests/su/13_su_child_success/config/etc/shadow`
- **Purpose:** Secret credential/aging fixture for password validation paths in `su`.
- **Important symbols/config:**  
  - `root` and `myuser` have MD5-crypt style hashes (`$1$...`).  
  - Most service accounts are locked with `*`; `Debian-exim` uses `!` (explicitly disabled).  
  - Aging fields are permissive (`0:99999:7` pattern).
- **Dependencies:** Must match `passwd` usernames for shadow-enabled auth resolution.
- **Integration role:** Enables deterministic auth success for target test user while keeping service accounts non-login.
- **Risks:** MD5-crypt is legacy/weak and may be unsupported or policy-rejected in hardened PAM settings; missing `testsuite` entry (present in `passwd`) is a notable edge condition.
- **Study notes:** If debugging auth outcomes, verify hash algorithm support and whether PAM or direct shadow check is in effect in this test harness.

