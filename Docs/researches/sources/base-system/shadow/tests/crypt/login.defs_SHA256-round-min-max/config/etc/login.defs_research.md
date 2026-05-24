# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min-max/config/etc/login.defs

Source group: `group-005154-69df2b1a4609`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min-max/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for shadow test environment; defines canonical system groups and GIDs.
- **Important symbols/config**: Standard low-ID system groups (`root`, `daemon`, `tty`, `sudo`, etc.), plus `crontab` (101) and `Debian-exim` (102); `nogroup` at `65534`.
- **Dependencies**: Must stay consistent with `/etc/gshadow` names/GIDs and with primary/supplementary GIDs referenced by `/etc/passwd`.
- **Integration role**: Provides group database input to group-aware shadow tools during crypt/login.defs test runs.
- **Risks**: Name/GID drift vs `gshadow` or `passwd` can break account/group resolution in tests.
- **Study notes**: File appears Debian-like and intentionally minimal; no explicit member lists are populated.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min-max/config/etc/gshadow`
- **Purpose**: Secure group-password companion fixture to `/etc/group`.
- **Important symbols/config**: Most entries use `*` (locked/no group password); `crontab` and `Debian-exim` use `x`, indicating external password handling semantics in this fixture.
- **Dependencies**: Group names must match `/etc/group` exactly.
- **Integration role**: Enables shadow suite to exercise behavior with both public and shadowed group records present.
- **Risks**: Any mismatch with `/etc/group` can cause tool warnings/failures; unusual `x` usage may confuse assumptions if a test expects all-locked entries.
- **Study notes**: Empty admin/member fields across all groups keep focus away from membership logic.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min-max/config/etc/login.defs`
- **Purpose**: Main policy fixture for login/shadow behavior; this test variant targets SHA256 round bounds.
- **Important symbols/config**:
  - `ENCRYPT_METHOD SHA256`
  - `SHA_CRYPT_MIN_ROUNDS 3000`
  - `SHA_CRYPT_MAX_ROUNDS 10000`
  - Supporting auth/account defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, `UID_MIN 1000`, `GID_MIN 100`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`.
- **Dependencies**: Consumed by shadow utilities (e.g., password-changing/account tools). Comments note many behaviors are PAM-handled, so runtime effect depends on PAM stack.
- **Integration role**: Core knob source for crypt parameter tests; directory name suggests this fixture validates min/max SHA rounds enforcement.
- **Risks**:
  - PAM may override or bypass some `login.defs` settings, making tests environment-sensitive.
  - Mixed legacy/obsolete options could mislead if interpreted as active controls.
- **Study notes**: This file is the key artifact for the work item; other files mostly provide baseline account/group context.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min-max/config/etc/passwd`
- **Purpose**: Public account database fixture for system users.
- **Important symbols/config**: Standard service users; `root` shell `/bin/bash`; many service accounts use `/bin/sh`; `Debian-exim` uses `/bin/false`.
- **Dependencies**: UID/GID linkage to `/etc/group`; secure password data expected in `/etc/shadow`.
- **Integration role**: Supplies account identities so shadow tools can resolve users during crypt/login.defs-related operations.
- **Risks**: UID/GID inconsistency with group/shadow files would invalidate fixture integrity.
- **Study notes**: No regular human user (`UID >= 1000`) is present; fixture is service/system-account-focused.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min-max/config/etc/shadow`
- **Purpose**: Secure password-aging fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - `root` has a hash string beginning `$1$...` (MD5-crypt format indicator).
  - Most system users are locked (`*`); `Debian-exim` is disabled with `!`.
  - Aging fields broadly align with `PASS_*` defaults (`0:99999:7` pattern).
- **Dependencies**: Username parity with `/etc/passwd`; aging semantics informed by `login.defs`.
- **Integration role**: Provides existing credential state against which new hash-generation behavior can be tested.
- **Risks**:
  - Existing MD5-style root hash differs from `ENCRYPT_METHOD SHA256`; tests must distinguish “existing hash format” vs “new hash generation policy.”
  - Any parser assumptions around lock markers (`*` vs `!`) can affect outcomes.
- **Study notes**: Useful to check whether the target test asserts only newly generated hashes/rounds rather than retrofitting preexisting entries.

