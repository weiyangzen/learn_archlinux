# Research: sources/base-system/shadow/tests/crypt/login.defs_none/config/etc/login.defs

Source group: `group-005168-05fea6830302`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/crypt/login.defs_none/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for a shadow test scenario; defines system groups and GIDs used during auth/account operations.
- **Important symbols/config**: Standard low-numbered system groups (`root`, `daemon`, `tty`, etc.), service groups (`www-data`, `Debian-exim`), admin/user groups (`sudo`, `users`), and `nogroup` at `65534`.
- **Dependencies**: Must stay consistent with `/etc/passwd` primary GIDs and `/etc/gshadow` group entries.
- **Integration role**: Provides group resolution input for tools/libraries reading NSS-style local files in this test config root.
- **Risks**: Mismatch with `passwd`/`gshadow` can cause lookup or permission-behavior drift in tests.
- **Study notes**: Layout is classic `name:password-placeholder:gid:members`; most member lists are empty.

## `sources/base-system/shadow/tests/crypt/login.defs_none/config/etc/gshadow`

- **Purpose**: Secure group database fixture (`/etc/gshadow`) paired with `group`.
- **Important symbols/config**: Mostly locked entries (`*`), with `crontab` and `Debian-exim` using `x`; no explicit admins/members listed.
- **Dependencies**: One-to-one name alignment expected with `/etc/group`.
- **Integration role**: Supports group-password/admin semantics for tools that consult `gshadow` in addition to `group`.
- **Risks**: Divergence from `/etc/group` can produce inconsistent group metadata handling.
- **Study notes**: Format `group:passwd:admins:members`; empty trailing fields mean no delegated group admins/members in fixture.

## `sources/base-system/shadow/tests/crypt/login.defs_none/config/etc/login.defs`

- **Purpose**: Main login/shadow policy fixture controlling defaults for account creation, login behavior, and password aging.
- **Important symbols/config**:
  - Paths/env: `MAIL_DIR`, `ENV_SUPATH`, `ENV_PATH`
  - Logging/security: `FAILLOG_ENAB yes`, `SYSLOG_SU_ENAB yes`, `SYSLOG_SG_ENAB yes`, `LOG_UNKFAIL_ENAB no`
  - Terminal/login: `TTYGROUP tty`, `TTYPERM 0600`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`
  - Account defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, `UID_MIN 1000`, `GID_MIN 100`, `USERGROUPS_ENAB yes`
  - Behavior toggle: `DEFAULT_HOME yes`
  - Crypto knobs like `ENCRYPT_METHOD` are commented out.
- **Dependencies**: Consumed by shadow/login utilities and interacts with PAM policy (many options explicitly marked PAM-obsoleted).
- **Integration role**: Defines baseline policy context for this test case under `crypt/login.defs_none`.
- **Risks**:
  - Test ambiguity if code path expects missing/altered `login.defs` semantics but this file is present.
  - Legacy defaults (e.g., MD5 hash appears in `shadow`) may not match modern hardening expectations.
- **Study notes**: File is Debian-style and heavily annotated; comments indicate many historical options are no longer authoritative under PAM.

## `sources/base-system/shadow/tests/crypt/login.defs_none/config/etc/passwd`

- **Purpose**: `/etc/passwd` fixture with system/service accounts for identity and shell/home mapping.
- **Important symbols/config**: `root` uses `/bin/bash`; many service accounts use `/bin/sh`; `Debian-exim` uses `/bin/false`; `nobody` uid/gid `65534`.
- **Dependencies**: Username/GID consistency with `/etc/group`; password state delegated to `/etc/shadow`.
- **Integration role**: Primary identity source for account lookup in test execution.
- **Risks**: Missing user entries for names referenced elsewhere would break deterministic auth/account tests.
- **Study notes**: Password field is `x` for shadow-backed accounts; reflects a minimal Debian-like system account set.

## `sources/base-system/shadow/tests/crypt/login.defs_none/config/etc/shadow`

- **Purpose**: `/etc/shadow` fixture carrying password hashes/locks and aging data.
- **Important symbols/config**:
  - `root` has an actual hash: `$1$...` (MD5-crypt format).
  - Most system users are locked with `*`.
  - `Debian-exim` uses `!` (disabled login).
  - Aging fields generally `:12977:0:99999:7:::`.
- **Dependencies**: Username alignment with `/etc/passwd`; behavior influenced by `login.defs` aging defaults and tool logic.
- **Integration role**: Auth credential source for crypt/login tests in this fixture set.
- **Risks**:
  - MD5-crypt for root is weak by modern standards (acceptable only as controlled test data).
  - Any username mismatch with `passwd` causes auth lookup failures.
- **Study notes**: Mix of hash/lock markers (`$1$`, `*`, `!`) is useful for testing different account accessibility states.

