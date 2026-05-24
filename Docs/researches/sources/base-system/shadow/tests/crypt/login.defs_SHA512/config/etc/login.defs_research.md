# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA512/config/etc/login.defs

Source group: `group-005164-2baba8069c54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA512/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for a shadow test environment; defines system and service groups with fixed GIDs.
- **Important symbols/config**:
  - Canonical system groups (`root`, `daemon`, `tty`, `sudo`, `shadow`, etc.).
  - High-value IDs: `users:x:100`, `nogroup:x:65534`, service groups like `crontab:101`, `Debian-exim:102`.
  - Empty member lists for all groups.
- **Dependencies**:
  - Must stay consistent with [`passwd`](#file-sourcesbase-systemshadowtestscryptlogindefs_sha512configetcpasswd) primary GIDs.
  - Paired with [`gshadow`](#file-sourcesbase-systemshadowtestscryptlogindefs_sha512configetcgshadow).
- **Integration role**: Provides group database input for account/group resolution during crypt/login-related tests.
- **Risks**:
  - GID drift vs `passwd` would break expected ownership/group mapping behavior.
  - Missing group entries for service accounts can cause test failures unrelated to crypt logic.
- **Study notes**: This file is Debian-like baseline data, useful for reproducible account metadata in tests.

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA512/config/etc/gshadow`

- **Purpose**: Shadowed group-password fixture (`/etc/gshadow`) matching the test `group` database.
- **Important symbols/config**:
  - Format `group:passwd:admins:members`.
  - Most entries use `*` (group password disabled); `crontab` and `Debian-exim` use `x`.
  - No admins/members explicitly assigned.
- **Dependencies**:
  - One-to-one name alignment with [`group`](#file-sourcesbase-systemshadowtestscryptlogindefs_sha512configetcgroup) is required.
- **Integration role**: Supplies secure group metadata expected by shadow utilities in a full `/etc` fixture.
- **Risks**:
  - Name/order mismatches with `group` can trigger parser or validation issues in utilities/tests.
  - Mixed `*` vs `x` semantics may affect edge-case behavior if tests inspect lock/password-state handling.
- **Study notes**: Primarily structural completeness for test realism; not carrying active group-password workflows.

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA512/config/etc/login.defs`

- **Purpose**: Main shadow/login policy fixture; key target is crypt policy via `ENCRYPT_METHOD SHA512`.
- **Important symbols/config**:
  - **Crypt policy**: `ENCRYPT_METHOD SHA512` (round settings commented out).
  - **Password aging defaults**: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - **UID/GID allocation**: `UID_MIN 1000..60000`, `GID_MIN 100..60000`.
  - **Auth/login behavior**: `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`, `DEFAULT_HOME yes`.
  - **Logging toggles**: `FAILLOG_ENAB yes`, `SYSLOG_SU_ENAB yes`, `SYSLOG_SG_ENAB yes`.
  - **Environment**: `ENV_SUPATH`, `ENV_PATH`, `MAIL_DIR /var/mail`, terminal perms (`TTYGROUP tty`, `TTYPERM 0600`).
- **Dependencies**:
  - Consumed by shadow tools (`useradd`, `login`, `su`), with many options noted as PAM-obsoleted.
  - Interacts with account files (`passwd`/`shadow`) for defaults vs actual stored values.
- **Integration role**: Central config under test scenario `login.defs_SHA512`; likely used to verify hash-method selection and related defaults.
- **Risks**:
  - Large set of obsolete/PAM-overridden knobs can create false assumptions in tests if behavior is PAM-driven.
  - Commented SHA round parameters means non-explicit round count behavior.
- **Study notes**: Treat this as policy intent fixture; actual effective behavior depends on tool path and PAM usage.

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA512/config/etc/passwd`

- **Purpose**: `/etc/passwd` fixture listing system/service users with UID/GID, homes, shells.
- **Important symbols/config**:
  - `root` uses `/bin/bash`; many service accounts use `/bin/sh`.
  - Non-login account example: `Debian-exim` with `/bin/false`.
  - UID/GID alignment with `group` (`www-data`, `backup`, `gnats`, etc.).
  - Includes `nobody` with UID/GID `65534`.
- **Dependencies**:
  - Must align with [`group`](#file-sourcesbase-systemshadowtestscryptlogindefs_sha512configetcgroup) for primary groups.
  - Password state delegated to [`shadow`](#file-sourcesbase-systemshadowtestscryptlogindefs_sha512configetcshadow).
- **Integration role**: Account identity layer for login/crypt tests; provides users that map to shadow hashes/locks.
- **Risks**:
  - UID/GID mismatch vs `group` can distort test outcomes.
  - Shell/homedir choices affect login-path behavior if tests exercise full auth/session flows.
- **Study notes**: Service-heavy user table, minimal interactive-user coverage besides `root`.

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA512/config/etc/shadow`

- **Purpose**: `/etc/shadow` fixture with password hashes/locks and aging metadata.
- **Important symbols/config**:
  - `root` has hash `$1$...` (MD5-crypt format prefix).
  - Most system users have `*` (no password login), `Debian-exim` has `!` (locked).
  - Aging fields mostly `:12977:0:99999:7:::`; `root` day differs (`12991`).
- **Dependencies**:
  - Usernames must match [`passwd`](#file-sourcesbase-systemshadowtestscryptlogindefs_sha512configetcpasswd).
  - Compared against `login.defs` crypt policy in test logic.
- **Integration role**: Ground-truth password store used by crypt/auth tooling in this fixture environment.
- **Risks**:
  - Notable policy/data mismatch: `login.defs` says `SHA512`, but existing `root` hash is MD5-crypt (`$1$`), which can be intentional for migration/compat tests but is easy to misread.
  - Very old day counters suggest synthetic historical data; avoid interpreting as real expiry timelines.
- **Study notes**: Key file for validating whether tests check **new hash generation policy** vs **legacy hash verification compatibility**.

