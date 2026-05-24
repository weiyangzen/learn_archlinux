# Research: sources/base-system/shadow/tests/login/03_login_check_tty/config/etc/login.defs

Source group: `group-006585-7ac817ccc14e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/login/03_login_check_tty/config/etc/group`
- **Purpose**: Static group database fixture for the `login` test scenario (`03_login_check_tty`), providing canonical system groups plus test-specific identities.
- **Important symbols/configuration**:
  - `tty:x:5:` defines the tty group expected by `TTYGROUP tty` in `login.defs`.
  - `myuser:x:424242:` gives a high, test-specific GID aligned with `passwd`.
  - Standard Debian-like system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.) create realistic baseline behavior.
- **Dependencies / integration role**:
  - Consumed with `/etc/passwd` for primary/supplementary group resolution.
  - Works with `/etc/login.defs` tty ownership settings during terminal permission checks.
- **Risks / edge cases**:
  - If `tty` group were missing or renamed, tty ownership assertions would fail.
  - High custom IDs (`424242`) are stable for tests but nonstandard for real deployments.
- **Study notes**:
  - Focus on how `login` maps tty device group ownership to `tty` and whether this fixture is used inside a chrooted test root.

### `sources/base-system/shadow/tests/login/03_login_check_tty/config/etc/gshadow`
- **Purpose**: Shadowed group-password/admin/member companion file for `group`, included to keep group handling complete in the test root.
- **Important symbols/configuration**:
  - Most entries use `*` (group password locked).
  - `crontab`, `Debian-exim`, `myuser` use `x` in the password field (placeholder-style value in this fixture).
  - Admin/member lists are empty across entries.
- **Dependencies / integration role**:
  - Complements `/etc/group`; tools expecting shadow group metadata can parse consistently.
- **Risks / edge cases**:
  - Mixed `*` and `x` semantics may be intentional fixture variance; behavior can differ across tooling expectations.
- **Study notes**:
  - Verify whether the specific `login` test path actually consults `gshadow` or only requires its presence for consistency.

### `sources/base-system/shadow/tests/login/03_login_check_tty/config/etc/login.defs`
- **Purpose**: Main behavior control file for shadow `login`, with tty-related directives central to this test case.
- **Important symbols/configuration**:
  - `TTYGROUP tty` and `TTYPERM 0600` are the key settings for tty ownership/permission checks.
  - `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`, `DEFAULT_HOME yes` influence login flow defaults.
  - `FTMP_FILE /var/log/btmp`, `FAILLOG_ENAB yes`, `SYSLOG_SU_ENAB yes` enable logging-related behavior.
  - `PASS_*` and UID/GID ranges provide standard account policy defaults.
- **Dependencies / integration role**:
  - Interacts with entries in `group` (`tty`) and account files (`passwd`/`shadow`).
  - Some options are marked PAM-obsoleted in comments, so effective runtime behavior can depend on PAM stack in test harness.
- **Risks / edge cases**:
  - TTY behavior may differ if PAM or build options override legacy `login.defs` handling.
  - Misalignment between `TTYGROUP` and actual group DB would break expected terminal perms.
- **Study notes**:
  - For this case, prioritize tracing code paths that apply `TTYGROUP/TTYPERM` and when they are skipped due to PAM/runtime conditions.

### `sources/base-system/shadow/tests/login/03_login_check_tty/config/etc/passwd`
- **Purpose**: Account identity fixture for the test root, including privileged/system users and test users.
- **Important symbols/configuration**:
  - `root:x:0:0:...:/bin/bash` standard root account.
  - `myuser:x:424242:424242::/home/:/bin/sh` target test user with custom UID/GID.
  - `testsuite::424243:424243::/home:/bin/bash` has an empty password field and no `x` indirection to shadow.
  - Service/system accounts mostly use `/bin/sh`, some non-login shells (`Debian-exim` uses `/bin/false`).
- **Dependencies / integration role**:
  - Works with `shadow` for password-auth accounts using `x`.
  - Group linkage depends on matching GIDs in `group`.
- **Risks / edge cases**:
  - `testsuite` entry format is atypical in shadow-enabled setups and may intentionally test fallback/error behavior.
  - `/home/` for `myuser` (trailing slash, minimal metadata) may surface path-handling assumptions.
- **Study notes**:
  - Check whether `testsuite` is used as a control account in this scenario or only as fixture noise for parser robustness.

### `sources/base-system/shadow/tests/login/03_login_check_tty/config/etc/shadow`
- **Purpose**: Password and aging data for accounts that use shadow authentication in this test fixture.
- **Important symbols/configuration**:
  - `root` and `myuser` have MD5-crypt style hashes (`$1$...`), enabling password-auth testability.
  - Most system accounts are locked with `*`; `Debian-exim` is locked with `!`.
  - Aging fields are set uniformly (`...:0:99999:7:::` pattern).
- **Dependencies / integration role**:
  - Consumed with `passwd` entries where password field is `x`.
  - Provides realistic auth-state diversity (valid hash vs locked accounts).
- **Risks / edge cases**:
  - `testsuite` has no corresponding shadow entry, which can trigger account lookup/auth edge handling depending on code path.
  - Legacy hash type (MD5-crypt) is weak by modern standards, though acceptable for deterministic tests.
- **Study notes**:
  - Useful to map which accounts are expected to authenticate in this specific test (`myuser` likely candidate) versus locked/system accounts intended to be rejected.

