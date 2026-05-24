# Research: sources/base-system/shadow/tests/crypt/login.defs_DES/07_chgpasswd/gshadow

Source group: `group-005135-42ca14272351`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/crypt/login.defs_DES/07_chgpasswd/group`
- **Purpose**: Baseline `/etc/group` fixture for a `shadow` test case (`07_chgpasswd`) under `login.defs_DES`.
- **Important symbols/config**:
  - Format: `group_name:password_field:GID:members`.
  - Most entries use `x` in password field, indicating real group-password data is expected in `gshadow`.
  - System and service groups are pre-seeded (`root`, `shadow`, `sudo`, `www-data`, `Debian-exim`, etc.).
- **Dependencies**:
  - Must stay consistent with `gshadow` entries (same group names/order expectations).
  - GIDs should align with user primary/secondary group expectations from `passwd`.
- **Integration role**: Input state for `chgpasswd` test execution; likely used to verify group-password update behavior without mutating canonical system files.
- **Risks**:
  - Any mismatch with `gshadow` (missing groups, different names) can cause parser/update failures.
  - Test fragility if code assumes exact entry presence or ordering.
- **Study notes**: This fixture is distro-flavored (Debian-like defaults), useful for realistic compatibility coverage.

## `sources/base-system/shadow/tests/crypt/login.defs_DES/07_chgpasswd/gshadow`
- **Purpose**: Baseline `/etc/gshadow` fixture paired with `group` for the same test.
- **Important symbols/config**:
  - Format: `group_name:passwd:admins:members`.
  - Most groups use `*` (no usable group password).
  - `crontab` and `Debian-exim` use `x` (non-standard in strict `/etc/gshadow`, but valid as test data).
  - `nogroup:@PASS_DES test@::` is the key test marker; this looks like a tokenized expected DES-hash placeholder tied to `login.defs_DES`.
- **Dependencies**:
  - Coupled to `group` by group-name parity.
  - Coupled to test harness/template-expansion logic if `@PASS_DES ...@` is replaced dynamically.
- **Integration role**: Primary artifact for validating group password hashing/encoding behavior in `chgpasswd` flow.
- **Risks**:
  - Placeholder syntax can break if tokenizer/expander changes.
  - Ambiguous `x` vs `*` semantics may hide edge-case behavior differences across platforms/tools.
- **Study notes**: Focus on how test harness interprets `@PASS_DES ...@`; that likely encodes the core assertion.

## `sources/base-system/shadow/tests/crypt/login.defs_DES/07_chgpasswd/passwd`
- **Purpose**: `/etc/passwd` fixture providing account identities and UID/GID mapping context.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:GECOS:home:shell`.
  - Password field is uniformly `x`, deferring actual secrets to `shadow`.
  - Includes standard system accounts and service users (`www-data`, `Debian-exim`, `nobody`).
- **Dependencies**:
  - Must align with `shadow` usernames.
  - GID references should exist in `group`.
- **Integration role**: Supporting identity database for authentication/account-management test runs; gives `chgpasswd` a realistic account namespace.
- **Risks**:
  - Username drift vs `shadow` causes lookup/update errors.
  - Service-user shell/home choices may affect ancillary tests if reused outside this case.
- **Study notes**: This file seems mostly contextual; the password-crypto assertions likely live in `shadow/gshadow` checks.

## `sources/base-system/shadow/tests/crypt/login.defs_DES/07_chgpasswd/shadow`
- **Purpose**: `/etc/shadow` fixture containing hashed-password and aging policy state.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual hash (`$1$...`, MD5-crypt style), while most system accounts use `*` (locked/no login) and `Debian-exim` uses `!` (locked).
  - Aging values are consistent (`min=0,max=99999,warn=7`) across entries.
- **Dependencies**:
  - Username parity with `passwd`.
  - Test logic may compare pre/post hash format relative to `login.defs_DES` policy.
- **Integration role**: Baseline credential state for user-password side effects during `chgpasswd` tests.
- **Risks**:
  - Mixed hash schemes (MD5-looking root hash vs DES-focused test directory) can confuse assertions if tests assume uniform algorithm.
  - Realistic-looking hashes in fixtures can be mistaken for reusable secrets (even if test-only).
- **Study notes**: Verify whether this test targets **group** password hashing only (`gshadow`) or both user+group paths; the directory name suggests DES policy coverage, but fixture content is intentionally mixed.

