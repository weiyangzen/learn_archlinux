# Research: sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config_chroot/etc/login.defs

Source group: `group-004726-b834349bbd38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Work Item `group-004726-b834349bbd38`

### FILE: [etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config_chroot/etc/group)
- **Purpose:** Chroot test fixture for UNIX group database used by `login`/`su`/`sg` path resolution.
- **Important symbols/config:** Standard system groups plus `myuser:x:424242:`; passwords are placeholder `x` (group secrets delegated to `gshadow`).
- **Dependencies:** Must align with `passwd` primary GIDs and `gshadow` group-name entries.
- **Integration role:** Provides group IDs/names during authentication session setup and supplementary-group mapping.
- **Risks:** `passwd` contains `testsuite` with GID `424243`, but this GID/group is absent here; behavior may vary (numeric fallback, lookup failure, or test-intended edge case).
- **Study notes:** Check group-name parity with `gshadow` and verify whether missing `testsuite` group is deliberate for this test.

### FILE: [etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config_chroot/etc/gshadow)
- **Purpose:** Shadowed group security metadata fixture.
- **Important symbols/config:** Format `group:passwd:admins:members`; most groups use `*` (locked/no group password), a few use `x` (`crontab`, `Debian-exim`, `myuser`), with empty admin/member lists.
- **Dependencies:** Group names should match `etc/group`; tools like `newgrp`/`sg` and shadow libs consume this.
- **Integration role:** Supports test coverage of group-password/admin paths without granting broad group-password access.
- **Risks:** `x` in group password field depends on consumer semantics and is easy to misread; no explicit members means all membership comes from other sources.
- **Study notes:** Validate expected behavior for `myuser` group transitions if sublogin tests invoke `newgrp`/`sg`.

### FILE: [etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config_chroot/etc/login.defs)
- **Purpose:** Policy knobs for shadow/login utilities in the chroot.
- **Important symbols/config:** `FAILLOG_ENAB yes`, `SYSLOG_SU_ENAB yes`, `SYSLOG_SG_ENAB yes`, `FTMP_FILE /var/log/btmp`, `TTYGROUP tty`, `TTYPERM 0600`, `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`, `DEFAULT_HOME yes`, `USERGROUPS_ENAB yes`.
- **Dependencies:** Interacts with PAM stack and shadow tools; many legacy options are explicitly marked obsolete/PAM-handled.
- **Integration role:** Makes login/sublogin behavior deterministic in tests (retry, timeout, tty perms, aging defaults, logging toggles).
- **Risks:** `ENV_PATH`/`ENV_SUPATH` are commented though header calls them required; runtime behavior may depend on binary defaults/PAM environment handling.
- **Study notes:** For failures around env/path or auth policy, inspect `pam.d` in the same fixture since this file delegates many controls to PAM.

### FILE: [etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config_chroot/etc/passwd)
- **Purpose:** User account map for the login chroot test.
- **Important symbols/config:** `root` and service accounts; `myuser:x:424242:424242::/home/:/bin/sh`; `testsuite::424243:424243::/home:/bin/bash` (empty passwd field, no `x`).
- **Dependencies:** `x` entries depend on `etc/shadow`; GID fields depend on `etc/group`.
- **Integration role:** Defines principals exercised by login/sublogin scenarios, especially high UID/GID (`424242+`) test identities.
- **Risks:** `testsuite` has no matching group entry and no shadow linkage; may trigger password-source edge behavior. `myuser` home is `/home/` (not `/home/myuser`), which may affect shell startup expectations.
- **Study notes:** Correlate with test scripts to confirm whether `testsuite` is intentionally non-shadow/password-empty for negative/edge-case coverage.

### FILE: [etc/securetty](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config_chroot/etc/securetty)
- **Purpose:** Root-login terminal allowlist for `login`/`pam_securetty`.
- **Important symbols/config:** Includes `console`, X displays (`:0`, `:1`, etc.), full virtual tty range (`tty1`-`tty63`), and extensive serial/virtual console device list.
- **Dependencies:** Enforced by root login path in `login` and/or PAM (`pam_securetty`) depending on stack.
- **Integration role:** Prevents root login tests from failing due to missing tty authorization in emulated/chroot environments.
- **Risks:** Very permissive for real systems; acceptable for fixture but weakens security realism.
- **Study notes:** If a test expects root denial by tty, this file must be tightened for that case.

### FILE: [etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config_chroot/etc/shadow)
- **Purpose:** Password hashes and aging metadata backing `passwd` accounts.
- **Important symbols/config:** `root` and `myuser` use `$1$...` (MD5-crypt) hashes; most service users are locked via `*`; `Debian-exim` is locked via `!`; aging defaults mostly `:0:99999:7`.
- **Dependencies:** Used when `passwd` has `x` in password field; policy influenced by `login.defs` and PAM auth modules.
- **Integration role:** Supplies actual authentication material for test logins while keeping service accounts non-interactive.
- **Risks:** MD5-crypt is legacy/weak (fine for tests, poor for production). `testsuite` lacks a shadow record, matching its non-`x` passwd field and creating an intentional/accidental edge.
- **Study notes:** Confirm expected plaintext credentials in test harness for `root`/`myuser`; mismatched hash algorithm assumptions can break reproducibility.

