# Research: sources/base-system/shadow/tests/failures/chage/02_chage_openRO_passwd_failure/config/etc/login.defs

Source group: `group-005176-6b0db677fe3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Group database fixture for `chage` failure test case `02_chage_openRO_passwd_failure`; provides canonical `/etc/group` content during test setup.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) with fixed low GIDs.
  - Test-relevant regular group: `foo:x:1000:`.
  - `nogroup:x:65534:` for nobody-style mappings.
- **Dependencies**:
  - Must stay consistent with `/etc/passwd` primary GIDs (notably `foo:1000` and service users).
  - Paired with `/etc/gshadow` for shadow-group metadata.
- **Integration role**:
  - Ensures NSS/group lookups are deterministic when `chage` runs in isolated test config.
- **Risks**:
  - Any UID/GID drift from `/etc/passwd` can create misleading failures unrelated to the read-only passwd scenario.
  - Missing group entries for passwd users can change tool behavior under test.
- **Study notes**:
  - This file is mostly baseline Debian-like fixtures plus one synthetic user/group (`foo`) for test targeting.

### `config/etc/gshadow`
- **Purpose**: Shadowed group-password fixture corresponding to `/etc/group`.
- **Important symbols/config**:
  - Mostly `*` locked group passwords.
  - `crontab:x::` and `Debian-exim:x::` explicitly use `x` marker.
  - `foo:*::` present for test user completeness.
- **Dependencies**:
  - 1:1 name alignment with `/etc/group` expected.
  - Parsed by shadow utilities when group shadow support is enabled.
- **Integration role**:
  - Keeps group security metadata present so tests run in realistic account-db conditions.
- **Risks**:
  - Name mismatches with `/etc/group` can trigger parse/account-management errors that mask target failure mode.
- **Study notes**:
  - No administrators/members listed; this is a minimal, controlled fixture.

### `config/etc/login.defs`
- **Purpose**: Global shadow/login policy fixture used by account-management tools (`chage`, `useradd`, etc.) during tests.
- **Important symbols/config**:
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - UID/GID ranges: `UID_MIN 1000`, `GID_MIN 100`.
  - Environment paths: `ENV_SUPATH`, `ENV_PATH`.
  - Login behavior knobs (`FAILLOG_ENAB`, `LOGIN_RETRIES`, `DEFAULT_HOME`, etc.).
- **Dependencies**:
  - Consumed by shadow suite binaries; interacts with `/etc/passwd`/`/etc/shadow` aging fields.
  - PAM comments indicate many options are legacy/overridden in real systems, but still parseable config here.
- **Integration role**:
  - Provides deterministic policy context so `chage` behavior is stable and not host-dependent.
- **Risks**:
  - Changing aging defaults can alter expected `chage` output/exit behavior across tests.
  - Deprecated/obsolete keys may generate warnings in newer shadow versions.
- **Study notes**:
  - This is a Debian-style verbose template; only a subset matters for `chage`, primarily PASS_* values.

### `config/etc/passwd`
- **Purpose**: Account identity fixture for the failure scenario; defines users and shells/homes.
- **Important symbols/config**:
  - System/service users plus test user `foo:x:1000:1000::/nonexistent:/bin/sh`.
  - `nobody`/`nogroup` style mapping via UID/GID 65534.
  - `Debian-exim` disabled shell `/bin/false`.
- **Dependencies**:
  - Must align with `/etc/group` GIDs and `/etc/shadow` username set.
  - `chage` targets users from this database and writes aging changes via shadow/passwd stack.
- **Integration role**:
  - Central file in this test: case name indicates failure path when passwd is opened read-only (`openRO_passwd_failure`).
- **Risks**:
  - Inconsistencies with shadow entries can cause user-lookup failures instead of the intended RO-open failure.
  - Shell/home choices can affect auxiliary tool behavior if tests invoke login-like checks.
- **Study notes**:
  - `foo` appears to be the controlled non-system subject account for mutation attempts.

### `config/etc/shadow`
- **Purpose**: Secure password/aging fixture paired with `/etc/passwd`; primary data source for `chage` aging operations.
- **Important symbols/config**:
  - Aging tuple format present for all users: `lastchg:min:max:warn:inactive:expire`.
  - `foo:!:` and `Debian-exim:!:` indicate locked passwords.
  - `root` has a hashed password; most service users use `*` (non-login).
- **Dependencies**:
  - Username parity with `/etc/passwd` required.
  - Aging defaults correlate with `login.defs` PASS_* policy.
- **Integration role**:
  - `chage` reads/modifies fields here; this fixture is essential to trigger and validate failure behavior around account-db file handling.
- **Risks**:
  - Wrong field counts/order break parser expectations and can invalidate test semantics.
  - If `foo` entry is missing/altered, test may fail for lookup reasons rather than read-only passwd handling.
- **Study notes**:
  - Locked-password `foo` still supports aging metadata updates; lock state and aging are orthogonal for `chage` paths.

