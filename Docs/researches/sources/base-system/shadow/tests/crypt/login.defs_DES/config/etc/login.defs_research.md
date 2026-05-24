# Research: sources/base-system/shadow/tests/crypt/login.defs_DES/config/etc/login.defs

Source group: `group-005140-e4da1e6adfc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/config/etc/group`
- **Purpose:** Static group database fixture for a shadow test environment, modeling Debian-like system groups and fixed GIDs.
- **Important symbols/configuration:** Canonical low-ID system groups (`root:0`, `tty:5`, `sudo:27`, `users:100`, `nogroup:65534`), plus service groups (`www-data`, `Debian-exim`).
- **Dependencies:** Must align with `/etc/passwd` primary GIDs and with `/etc/gshadow` group names.
- **Integration role:** Provides group resolution context for account/auth tooling under `tests/crypt/login.defs_DES`.
- **Risks:** Name/GID drift across `group`, `gshadow`, and `passwd` can cause lookup or permission-test failures.
- **Study notes:** This fixture includes many traditional distro groups, likely to emulate realistic NSS/group behavior rather than minimal test-only groups.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/config/etc/gshadow`
- **Purpose:** Shadowed group credential/admin metadata companion to `/etc/group`.
- **Important symbols/configuration:** Most groups use `*` (locked/unusable group password); `crontab` and `Debian-exim` use `x` placeholder.
- **Dependencies:** Group names must match `/etc/group` exactly; parsed by shadow/group management tools.
- **Integration role:** Completes group security database expected by tools that read both `group` and `gshadow`.
- **Risks:** Inconsistent password-field conventions (`*` vs `x`) can be fragile if test code assumes one style.
- **Study notes:** Empty admin/member lists throughout suggest this fixture focuses on baseline parsing/auth semantics, not group membership administration.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/config/etc/login.defs`
- **Purpose:** Core policy fixture driving shadow/login defaults, especially password/encryption behavior for this test scenario.
- **Important symbols/configuration:**
  - `ENCRYPT_METHOD DES` (key scenario switch for this test directory).
  - Account aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - UID/GID allocation: `UID_MIN 1000..60000`, `GID_MIN 100..60000`.
  - Login/security defaults: `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`, `TTYGROUP tty`, `TTYPERM 0600`.
  - Path/env defaults: `ENV_SUPATH`, `ENV_PATH`.
- **Dependencies:** Consumed by shadow utilities and some login/su behavior; comments note multiple options are PAM-obsoleted, so effective behavior depends on PAM stack in test harness.
- **Integration role:** Acts as the configuration lever for crypt-related tests in this fixture set.
- **Risks:** Potential ambiguity between `login.defs` intent and PAM-overridden reality; tests may become environment-sensitive if PAM behavior leaks in.
- **Study notes:** The file is intentionally verbose and Debian-like, likely to validate parser compatibility and legacy option handling in addition to encryption method selection.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/config/etc/passwd`
- **Purpose:** Baseline account database fixture with system/service users and shells/home paths.
- **Important symbols/configuration:** `root` interactive shell, many daemon-style `/bin/sh` users, `nobody` at `65534`, `Debian-exim` with `/bin/false`.
- **Dependencies:** UID/GID relationships must match `/etc/group`; password placeholders (`x`) require `/etc/shadow`.
- **Integration role:** Supplies identity records for auth/account tests alongside shadow/group data.
- **Risks:** Any UID/GID mismatch with other files can break account resolution; service account shell/home semantics may affect login-path tests.
- **Study notes:** No regular human user (UID >=1000) is present, indicating focus on system-account/auth parser behavior rather than interactive user lifecycle flows.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/config/etc/shadow`
- **Purpose:** Secret password/aging backend for `/etc/passwd` entries in the test fixture.
- **Important symbols/configuration:**
  - `root` has an actual hash (`$1$...`, MD5-crypt format).
  - Most system accounts are locked with `*`; `Debian-exim` uses `!`.
  - Aging fields generally `:12977:0:99999:7:::`.
- **Dependencies:** Username alignment with `/etc/passwd`; encryption interpretation influenced by tooling and `login.defs`.
- **Integration role:** Provides concrete crypt strings and lock states for crypt/auth verification.
- **Risks:** Notable potential mismatch: fixture directory emphasizes DES via `login.defs`, but `root` hash prefix `$1$` indicates MD5-crypt format; if tests assume strict algorithm coupling, behavior can be non-obvious.
- **Study notes:** Distinct lock markers (`*` vs `!`) are useful for testing nuanced account-disabled semantics across shadow consumers.

