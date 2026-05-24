# Research: sources/base-system/shadow/tests/chroot/chpasswd/01_chpasswd--root_nopam/config_chroot/etc/login.defs

Source group: `group-004670-c99f5b26bf8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config_chroot/etc/group`
- **Purpose:** Static group database for the chroot fixture used by `shadow` `chpasswd` tests (`01_chpasswd--root_nopam`).
- **Important symbols/configuration:** Canonical system groups (`root`, `daemon`, `tty`, etc.), Debian-style service groups (`www-data`, `Debian-exim`), test-specific `myuser:x:424242:`.
- **Dependencies:** Must align with `/etc/passwd` primary/supplementary GIDs and `/etc/gshadow` group names.
- **Integration role:** Provides deterministic GID/name resolution when `chpasswd` runs against `--root` test rootfs.
- **Risks:** Mismatch risk if passwd/gshadow diverge; unusual ordering and duplicate-style maintenance burden can hide drift.
- **Study notes:** Includes both low system GIDs and high test GIDs; useful for validating behavior with nonstandard IDs.

### `config_chroot/etc/gshadow`
- **Purpose:** Shadowed group metadata companion to `/etc/group` in the test chroot.
- **Important symbols/configuration:** Most groups have `*` (locked/no group password); selected entries (`crontab`, `Debian-exim`, `myuser`) use `x`.
- **Dependencies:** Name-level consistency with `/etc/group` is required; tools reading group security fields depend on this file.
- **Integration role:** Ensures group security semantics are present even in a minimal non-PAM test environment.
- **Risks:** Any missing/extra group relative to `/etc/group` can cause group-management test flakiness.
- **Study notes:** Membership/admin fields are empty across entries, indicating fixture is focused on account/password mechanics, not group admins.

### `config_chroot/etc/login.defs`
- **Purpose:** Baseline `shadow`/login-suite policy file inside chroot fixture.
- **Important symbols/configuration:** `MAIL_DIR`, `ENV_SUPATH`, `ENV_PATH`, `UMASK 022`, `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, `UID_MIN/GID_MIN 1000`, `LOGIN_RETRIES 5`, `USERGROUPS_ENAB yes`.
- **Dependencies:** Read by shadow utilities (especially account creation/aging tools); many auth controls are explicitly marked PAM-obsoleted in comments.
- **Integration role:** Stabilizes default policy expectations for tools invoked in tests, even when test focus is `chpasswd`.
- **Risks:** Comments warn many knobs are overridden by PAM; in `nopam` scenarios behavior may differ from modern host defaults if assumptions leak.
- **Study notes:** File is Debian-flavored and intentionally verbose; useful as a compatibility fixture more than a strict security profile.

### `config_chroot/etc/passwd`
- **Purpose:** User account identity map for the chroot test rootfs.
- **Important symbols/configuration:** `root` plus standard system accounts; test users `myuser` (UID/GID 424242) and `testsuite` (UID/GID 424243, empty password field in passwd entry).
- **Dependencies:** Must correspond to `/etc/shadow` for password hashes and `/etc/group` for GIDs.
- **Integration role:** Defines which users `chpasswd` can target and how numeric IDs resolve under `--root`.
- **Risks:** `testsuite` appears in passwd but not in shadow, which can trigger edge-case behavior depending on tool/path used.
- **Study notes:** `myuser` has home `/home/` (not `/home/myuser`), suggesting fixture is minimal and not focused on home-directory correctness.

### `config_chroot/etc/shadow`
- **Purpose:** Password hash and aging database for accounts in the test chroot.
- **Important symbols/configuration:** `root` and `myuser` use MD5 crypt hashes (`$1$...`); many service accounts are `*` (locked), `Debian-exim` is `!` (disabled); aging fields mostly `:0:99999:7`.
- **Dependencies:** Must match usernames in `/etc/passwd`; hash interpretation depends on libc/crypt support.
- **Integration role:** Core state mutated/validated by `chpasswd` tests under chroot.
- **Risks:** Legacy MD5 hashes are weak by modern standards (acceptable for fixture); passwd/shadow divergence exists (`testsuite` missing here).
- **Study notes:** Good fixture for testing transitions between locked, disabled, and hashed-password states without PAM involvement.

