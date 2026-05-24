# Research: sources/base-system/shadow/tests/crypt/login.defs_MD5/01_chpasswd/gshadow

Source group: `group-005142-172288e58cec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_MD5/01_chpasswd/group`

- **Purpose**: Group database fixture for a `shadow` test case targeting `chpasswd` with MD5-related config (`login.defs_MD5` path context).
- **Important symbols/config**:
  - Standard `/etc/group` 4-field format: `name:passwd:GID:members`.
  - Mostly system groups with fixed low GIDs (`root:0`, `daemon:1`, etc.) plus `users:100`, `nogroup:65534`.
  - `crontab` and `Debian-exim` included, matching Debian-like baseline data.
- **Dependencies**:
  - Must align with `passwd` primary GIDs.
  - Paired with `gshadow` for secure group password metadata.
- **Integration role**: Provides deterministic group resolution during auth/account-management test execution.
- **Risks**:
  - Fixture assumes Debian-flavored account/group set; portability to other distro defaults may break expectations.
  - Inconsistency risk if `group` and `gshadow` diverge.
- **Study notes**: No explicit members listed (empty member lists), so test focus is likely password hashing/account file updates, not group membership mutation.

---

### `sources/base-system/shadow/tests/crypt/login.defs_MD5/01_chpasswd/gshadow`

- **Purpose**: Secure group password fixture corresponding to `group`.
- **Important symbols/config**:
  - `/etc/gshadow` format: `group:passwd:admins:members`.
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` placeholders.
- **Dependencies**:
  - Group names must match `group` one-to-one.
  - Consumed by shadow utilities when validating group security data.
- **Integration role**: Completes the account DB quartet (`passwd`, `shadow`, `group`, `gshadow`) needed for realistic test environment.
- **Risks**:
  - `x` vs `*` semantics can be implementation-sensitive in edge checks.
  - Any missing/misaligned group entry can cause tool errors unrelated to MD5 test intent.
- **Study notes**: No admin/member assignments; fixture intentionally minimal for crypt-path testing.

---

### `sources/base-system/shadow/tests/crypt/login.defs_MD5/01_chpasswd/passwd`

- **Purpose**: Public account database fixture for the same `chpasswd` test.
- **Important symbols/config**:
  - `/etc/passwd` 7-field records with system users and shells.
  - Password field is `x` (shadowed passwords expected in `shadow`).
  - Includes `nobody` and `Debian-exim`; service accounts mostly `/bin/sh`, `Debian-exim` uses `/bin/false`.
- **Dependencies**:
  - UID/GID mapping must match `group`.
  - Password state delegated to `shadow`.
- **Integration role**: Supplies identity and login shell metadata while password hashes are validated/updated in `shadow`.
- **Risks**:
  - Cross-file UID/GID mismatch would invalidate test outcomes.
  - Legacy/service-account assumptions may differ across environments.
- **Study notes**: Appears crafted as stable baseline data, not user-management edge cases (no custom users beyond system-style accounts).

---

### `sources/base-system/shadow/tests/crypt/login.defs_MD5/01_chpasswd/shadow`

- **Purpose**: Sensitive password-aging fixture central to MD5 crypt behavior verification.
- **Important symbols/config**:
  - `/etc/shadow` fields include hash and aging (`lastchg:min:max:warn...`).
  - `root` hash starts with `$1$...` (`$1$` indicates MD5-crypt).
  - `nobody` uses tokens `@PASS_MD5 test@` and `@TODAY@`, indicating template substitution during test setup.
  - `*` and `!` markers represent locked/non-login password states for various accounts.
- **Dependencies**:
  - Consumed with `passwd`; username sets must match.
  - Depends on test harness/token expansion for `@PASS_MD5 ...@` and `@TODAY@`.
  - Behavior likely tied to `login.defs` crypt method settings (from directory name).
- **Integration role**: Primary assertion surface for `chpasswd` encryption output and password-aging timestamp updates.
- **Risks**:
  - MD5 is cryptographically weak; acceptable only for backward-compat test coverage.
  - If template tokens are not expanded, fixture becomes invalid and may cause false failures.
  - Date-sensitive substitution (`@TODAY@`) can introduce nondeterminism if harness handling changes.
- **Study notes**: This file is the key evidence target when verifying whether `chpasswd` honors MD5 policy in this scenario.

