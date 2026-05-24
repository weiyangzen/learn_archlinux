# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/18_chpasswd_password_DES/config/etc/gshadow

Source group: `group-007615-92a285b9f1ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/18_chpasswd_password_DES/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the `chpasswd-PAM` DES-focused test case; defines system/group namespace and GIDs used by account records.
- **Important symbols/configuration**:
  - Standard `name:x:GID:members` format.
  - Mostly Debian-style system groups (`root`, `daemon`, `www-data`, `sudo`, `nogroup`, etc.).
  - `crontab` (GID 101) and `Debian-exim` (GID 102) are present and align with service accounts in other fixtures.
- **Dependencies**:
  - Must stay consistent with GIDs referenced in `passwd`.
  - Pairs with `gshadow` entries (same group names expected).
- **Integration role**:
  - Provides deterministic group resolution for PAM/shadow tool tests so `chpasswd` behavior is evaluated without host-system variance.
- **Risks**:
  - Any UID/GID mismatch with `passwd` can cause lookup failures or false negatives.
  - Missing groups referenced by users can alter test semantics.
- **Study notes**:
  - Membership lists are empty across the file, so tests likely focus on password update flow, not supplementary group membership behavior.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/18_chpasswd_password_DES/config/etc/gshadow`

- **Purpose**: Secure group-shadow companion fixture for `/etc/group`.
- **Important symbols/configuration**:
  - Format: `group:password:admins:members`.
  - Most groups use `*` (locked/no valid group password).
  - `crontab` and `Debian-exim` use `x` in password field (delegated/placeholder style in this fixture).
- **Dependencies**:
  - Should mirror group names in `group` exactly for predictable NSS/shadow behavior.
- **Integration role**:
  - Ensures tools/libraries that consult `gshadow` do not fail during PAM-backed `chpasswd` tests.
- **Risks**:
  - Divergence from `group` (missing/extra entries) can trigger parsing or auth-edge behavior unrelated to target test.
- **Study notes**:
  - No explicit admins/members configured, reinforcing minimal fixture intent.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/18_chpasswd_password_DES/config/etc/passwd`

- **Purpose**: `/etc/passwd` fixture defining account identities and login shells for the test environment.
- **Important symbols/configuration**:
  - `root` UID/GID `0:0`, shell `/bin/bash`.
  - System/service accounts use `/bin/sh` or non-login shell (`Debian-exim` uses `/bin/false`).
  - `nobody` present with UID/GID `65534`.
- **Dependencies**:
  - Usernames must match entries in `shadow`.
  - Primary GIDs must exist in `group`.
- **Integration role**:
  - Supplies account metadata while secret material is in `shadow`; `chpasswd` updates should target `shadow` while passwd identity map remains stable.
- **Risks**:
  - Username set mismatch with `shadow` can break password update paths.
  - Shell/home choices can accidentally affect tests that invoke login-like code paths.
- **Study notes**:
  - Fixture is intentionally small and service-heavy; likely designed to avoid human-user edge cases except `root`.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/18_chpasswd_password_DES/config/etc/shadow`

- **Purpose**: Password-aging and hashed-password fixture for PAM `chpasswd` test execution.
- **Important symbols/configuration**:
  - `root` has a real hash: `$1$...` (MD5-crypt style prefix).
  - Most accounts use `*` (locked/no password); `Debian-exim` uses `!` (disabled).
  - Aging fields mostly `lastchg:12977/12991`, `min:0`, `max:99999`, `warn:7`.
- **Dependencies**:
  - Must align one-to-one with usernames in `passwd`.
  - Consumed by PAM/shadow stack during `chpasswd` operations.
- **Integration role**:
  - Central artifact for validating whether `chpasswd` writes expected hash format/aging metadata under this test scenario.
- **Risks**:
  - Test directory name says `password_DES`, but current visible seed hash for `root` is MD5-crypt (`$1$`), so expected algorithm likely depends on runtime config/input not shown here.
  - If PAM/encryption defaults differ across environments, result comparison may become fragile.
- **Study notes**:
  - To fully interpret DES expectation, inspect adjacent PAM/`login.defs`/test driver files in the same case directory.

