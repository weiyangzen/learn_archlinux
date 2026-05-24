# Research: sources/base-system/shadow/tests/crypt/login.defs_MD5/config/etc/login.defs

Source group: `group-005144-1226a45d406b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_MD5/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for the `login.defs_MD5` crypt test scenario in `shadow`.
- **Important symbols/configuration**:
  - Canonical system groups (`root`, `daemon`, `tty`, `sudo`, `users`, `nogroup`) with fixed GIDs.
  - Includes service groups like `www-data`, `crontab`, `Debian-exim`.
  - Password field is `x`, implying group secrets are stored in `gshadow`.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and with `gshadow` group names.
- **Integration role**:
  - Provides group namespace for account/tool behavior during test execution.
- **Risks**:
  - Name/GID drift versus `passwd`/`gshadow` can cause group resolution failures in tests.
- **Study notes**:
  - This looks like a Debian-like baseline snapshot used as deterministic test input.

### `sources/base-system/shadow/tests/crypt/login.defs_MD5/config/etc/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture for protected group password/admin/member data.
- **Important symbols/configuration**:
  - Most entries use `*` (locked/unusable group password).
  - `crontab` and `Debian-exim` use `x` here, distinct from other entries.
  - Empty admin/member fields across groups.
- **Dependencies**:
  - Group names must match `/etc/group` one-to-one.
- **Integration role**:
  - Enables tests to exercise tools expecting split public/private group databases.
- **Risks**:
  - Any mismatch with `/etc/group` will break group DB consistency assumptions.
- **Study notes**:
  - Uniform locked state reduces noise; test likely focuses on user password hashing, not group auth.

### `sources/base-system/shadow/tests/crypt/login.defs_MD5/config/etc/login.defs`
- **Purpose**: Core test configuration controlling `shadow` account defaults, with explicit MD5 password hashing.
- **Important symbols/configuration**:
  - `ENCRYPT_METHOD MD5` is the key setting under test.
  - Account policy defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - ID allocation ranges: `UID_MIN 1000..UID_MAX 60000`, `GID_MIN 100..GID_MAX 60000`.
  - Login/security behavior: `FAILLOG_ENAB yes`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`, `SYSLOG_SU_ENAB yes`.
  - Path/environment defaults: `ENV_SUPATH`, `ENV_PATH`.
  - Terminal defaults: `TTYGROUP tty`, `TTYPERM 0600`.
- **Dependencies**:
  - Consumed by `shadow` utilities (`useradd`, `passwd`, etc.); PAM may override many knobs (explicitly noted in comments).
- **Integration role**:
  - Drives crypt-format behavior for this fixture set; expected to produce/validate MD5-style hashes in `shadow`.
- **Risks**:
  - MD5 is legacy/weak; acceptable for fixture compatibility but unsafe as modern production default.
  - Commented “obsoleted by PAM” options can confuse test intent if someone expects them to be active.
- **Study notes**:
  - File is intentionally verbose/documented; only a subset is likely effective in this test, especially `ENCRYPT_METHOD`.

### `sources/base-system/shadow/tests/crypt/login.defs_MD5/config/etc/passwd`
- **Purpose**: Public account database fixture (`/etc/passwd`) paired with shadowed passwords.
- **Important symbols/configuration**:
  - Password field is `x` for all entries, delegating secrets to `/etc/shadow`.
  - System/service users mapped to expected UIDs/GIDs; includes `root` and daemon/service principals.
  - `Debian-exim` uses `/bin/false`, indicating non-login service account semantics.
- **Dependencies**:
  - Must match `/etc/shadow` usernames and `/etc/group` GID mappings.
- **Integration role**:
  - Supplies account identities/shells/homes used by account-management and lookup paths in tests.
- **Risks**:
  - Username or UID/GID mismatch versus shadow/group fixtures can invalidate auth/account tests.
- **Study notes**:
  - No regular human users (UID >= 1000), reinforcing this as a minimal system-fixture dataset.

### `sources/base-system/shadow/tests/crypt/login.defs_MD5/config/etc/shadow`
- **Purpose**: Secret password/aging database fixture validating MD5 hashing mode behavior.
- **Important symbols/configuration**:
  - `root` hash uses `$1$...` prefix, which is MD5 crypt format.
  - Most non-root accounts are `*` (locked/no password auth); `Debian-exim` is `!` (explicitly locked).
  - Aging fields are populated (`lastchg`, min/max/warn), matching `login.defs` defaults (`0:99999:7` pattern).
- **Dependencies**:
  - Username parity with `/etc/passwd`; crypt method expectation tied to `login.defs` `ENCRYPT_METHOD MD5`.
- **Integration role**:
  - Primary verification target for this test scenario: whether generated/parsed hashes follow MD5 crypt semantics.
- **Risks**:
  - If test code assumes stronger hash prefixes (`$5$`, `$6$`, yescrypt), this fixture will fail by design.
- **Study notes**:
  - Root entry is the only active password-auth sample; others are deliberately non-authenticating to isolate crypt logic.

