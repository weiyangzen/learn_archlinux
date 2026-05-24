# Research: sources/base-system/shadow/tests/usertools/chpasswd/04_chpasswd_no_shadow_entry/config/etc/login.defs

Source group: `group-007692-9237fe86bd41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/chpasswd/04_chpasswd_no_shadow_entry/config/etc/group`

- **Purpose**: Group database fixture for the `chpasswd` test environment; provides canonical GID/name mappings used when account tools resolve primary/supplementary groups.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `shadow`, `tty`, etc.) plus Debian-style service groups (`www-data`, `Debian-exim`).
  - Includes `nogroup:x:65534:`.
- **Dependencies**:
  - Must stay coherent with `/etc/passwd` GID references.
  - Paired with `/etc/gshadow` for shadowed group security metadata.
- **Integration role**:
  - Supports account resolution during test execution; ensures `chpasswd` runs in a realistic base-system namespace.
- **Risks/observations**:
  - Group list is broader than current `/etc/passwd` users (normal for system fixtures).
  - `nogroup` exists here but not in provided `gshadow`, a deliberate or tolerated inconsistency that may affect strict validation paths.
- **Study notes**:
  - Check whether test harness expects tolerant handling of `group`/`gshadow` mismatches.

## `sources/base-system/shadow/tests/usertools/chpasswd/04_chpasswd_no_shadow_entry/config/etc/gshadow`

- **Purpose**: Shadow-group fixture controlling group passwords/admin/member lists for the test rootfs.
- **Important symbols/config**:
  - Most entries are locked with `*`.
  - `crontab` and `Debian-exim` use `x` in password field (placeholder semantics in fixture context).
  - Format is `group:passwd:admins:members`.
- **Dependencies**:
  - Should align line-by-line with `/etc/group` for strict tools.
- **Integration role**:
  - Provides secure-group metadata for utilities that touch group auth/admin state while `chpasswd` runs.
- **Risks/observations**:
  - Missing `nogroup` entry compared with `/etc/group`; may be intentional to exercise robustness.
- **Study notes**:
  - If failures appear in unrelated account operations, first diff `group` vs `gshadow` membership/entry parity.

## `sources/base-system/shadow/tests/usertools/chpasswd/04_chpasswd_no_shadow_entry/config/etc/login.defs`

- **Purpose**: Policy fixture read by shadow utilities; influences password hashing defaults, aging, UID/GID ranges, and login behavior.
- **Important symbols/config**:
  - `ENCRYPT_METHOD DES` (not modern; likely chosen for deterministic/legacy test behavior).
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - UID/GID allocation bounds: `UID_MIN 1000`, `GID_MIN 100`.
  - Logging/login flags (`FAILLOG_ENAB`, `SYSLOG_SU_ENAB`, `LOGIN_TIMEOUT`, etc.).
- **Dependencies**:
  - Consumed by shadow tools (`chpasswd`, `useradd`, etc.); interaction with PAM may override some settings.
- **Integration role**:
  - Establishes deterministic behavior for test runs, especially hash method and policy fallbacks.
- **Risks/observations**:
  - DES setting can surprise if expected hash algorithm differs; may cause test-specific hash outputs.
  - Many options are marked obsolete-by-PAM; effective behavior depends on test harness isolation from PAM.
- **Study notes**:
  - For `chpasswd` result discrepancies, verify whether command flags override `login.defs` encryption policy.

## `sources/base-system/shadow/tests/usertools/chpasswd/04_chpasswd_no_shadow_entry/config/etc/passwd`

- **Purpose**: Primary account database fixture for the test case.
- **Important symbols/config**:
  - System/service users only (`root`, `daemon`, `www-data`, `Debian-exim`, etc.); no regular human user entries.
  - Password field is `x`, indicating shadow passwords are expected in `/etc/shadow`.
- **Dependencies**:
  - Must map to `/etc/shadow` entries for password operations.
  - UID/GID values should resolve via `/etc/group`.
- **Integration role**:
  - Defines which accounts `chpasswd` can target and whether shadow lookups are required.
- **Risks/observations**:
  - Fixture is intentionally minimal; attempts to update non-existent users should trigger clear error paths.
- **Study notes**:
  - In a “no shadow entry” test, the target condition is likely created by input/harness mutation rather than obvious baseline absence here.

## `sources/base-system/shadow/tests/usertools/chpasswd/04_chpasswd_no_shadow_entry/config/etc/shadow`

- **Purpose**: Shadow password fixture paired with `/etc/passwd`; source of actual password hashes/lock states.
- **Important symbols/config**:
  - `root` has an MD5-style hash (`$1$...`).
  - Most system accounts are locked with `*`; `Debian-exim` locked with `!`.
  - Aging fields are populated (last-change day values around `12977`/`12991`).
- **Dependencies**:
  - Must correspond to `/etc/passwd` usernames for `chpasswd` updates.
  - `login.defs` may affect new hash generation when entries are modified.
- **Integration role**:
  - Core file for this test theme: `chpasswd` behavior when shadow data is missing/incomplete is validated against this baseline.
- **Risks/observations**:
  - Hash algorithm mismatch potential: existing root hash is MD5 while `login.defs` requests DES for new operations.
  - No obvious missing entry relative to current `/etc/passwd`; test condition likely introduced during execution.
- **Study notes**:
  - Useful diagnostic: compare pre/post `shadow` to confirm whether tool creates missing entries, errors out, or partially updates.

