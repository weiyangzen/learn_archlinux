# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/23_chpasswd_password_SHA512_rounds_900/config/etc/gshadow

Source group: `group-007635-29b77c777fc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/23_chpasswd_password_SHA512_rounds_900/config/etc/group`
- **Purpose**: Static group database fixture for a `chpasswd` PAM test case (`SHA512_rounds_900`), defining baseline GIDs and group names.
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:passwd_placeholder:GID:members`.
  - Mostly `x` in password field (shadowed group passwords expected).
  - Includes system groups (`root`, `daemon`, `sudo`, `shadow`, etc.) plus `crontab` (101) and `Debian-exim` (102).
- **Dependencies**:
  - Must align with `/etc/gshadow` entries for same group names.
  - GIDs should match primary group IDs referenced in `/etc/passwd`.
- **Integration role**:
  - Provides deterministic identity/group context so password update behavior can be tested without group-resolution noise.
- **Risks**:
  - Missing/mismatched group entries vs `passwd` can break account lookups in test harness.
  - If parser expects distro-specific group set, fixture portability may vary.
- **Study notes**:
  - No explicit supplementary members listed; focus is structural completeness, not membership behavior.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/23_chpasswd_password_SHA512_rounds_900/config/etc/gshadow`
- **Purpose**: Shadowed group-password fixture companion to `group`.
- **Important symbols/config**:
  - Format: `name:passwd:admins:members`.
  - Most groups use `*` (locked/disabled group password semantics).
  - `crontab` and `Debian-exim` use `x`, indicating indirection/placeholder handling differs from others.
- **Dependencies**:
  - One-to-one name correspondence with `/etc/group` is expected.
  - Tools under test may consult both files when validating NSS/group state.
- **Integration role**:
  - Ensures group password backend exists and is parseable during PAM-driven user/password operations.
- **Risks**:
  - Divergence from `/etc/group` names/order can trigger failures unrelated to `chpasswd` hashing logic.
- **Study notes**:
  - Empty admin/member lists across all entries keep test scope narrow (no group-admin edge cases).

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/23_chpasswd_password_SHA512_rounds_900/config/etc/passwd`
- **Purpose**: Baseline account database fixture used before/after `chpasswd` operations.
- **Important symbols/config**:
  - Standard fields: `user:x:UID:GID:gecos:home:shell`.
  - Only system/service users plus `root`; no normal interactive non-root user.
  - `Debian-exim` has `/bin/false`, reinforcing non-login service account behavior.
- **Dependencies**:
  - Usernames must exist in `/etc/shadow`.
  - GIDs must exist in `/etc/group`.
- **Integration role**:
  - Supplies account metadata while password hashes are stored/modified in shadow.
- **Risks**:
  - Lack of dedicated test user can limit coverage of non-root password-change scenarios unless created dynamically elsewhere.
- **Study notes**:
  - Password field is `x` for all users, so shadow file is authoritative for credential material.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/23_chpasswd_password_SHA512_rounds_900/config/etc/shadow`
- **Purpose**: Credential-state fixture for PAM/password-hash behavior verification.
- **Important symbols/config**:
  - Root hash is `$1$...` (MD5 crypt prefix), not SHA-512; likely intentional precondition before running `chpasswd`.
  - Most non-root accounts are `*` (locked).
  - `Debian-exim:!` indicates explicit login disable.
  - Aging fields present (`lastchg:min:max:warn`) with consistent `0:99999:7` policy.
- **Dependencies**:
  - Must map exactly to usernames in `/etc/passwd`.
  - `chpasswd` + PAM stack/config should transform hashes according to test target (`SHA512` with rounds `900`).
- **Integration role**:
  - Central artifact expected to change in this test; result inspection likely checks hash prefix/round count encoding after update.
- **Risks**:
  - If test assumes starting hash algorithm differs from target, this is good; if it assumes already-SHA512 baseline, this MD5 root entry could confuse assertions.
  - Aging values may affect edge-case auth flows if test logic includes expiry checks.
- **Study notes**:
  - Key observation for this work item: the scenario name advertises SHA512 rounds, but fixture starts with non-SHA512 root hash, suggesting conversion behavior is under test.

