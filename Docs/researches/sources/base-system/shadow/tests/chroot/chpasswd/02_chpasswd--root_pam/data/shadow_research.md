# Research: sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/data/shadow

Source group: `group-004677-66dab383a377`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/data/shadow`

**Purpose**
- Test fixture for an `/etc/shadow`-style file used by the `chpasswd` chroot test case (`02_chpasswd--root_pam`).
- Provides controlled account/password-aging state before the test runs.

**Important symbols / configuration**
- Standard shadow fields appear as: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` and `myuser` use fixed `$1$...` hashes (MD5-crypt format).
- `lp` and `nobody` use template tokens:
  - `@PASS_SHA512 test2@`, `@PASS_SHA512 test@` (expected to be expanded to SHA-512 hashes by test preprocessing).
  - `@TODAY@` (expected to be replaced with current day count).
- Many system users have `*` (no login password), and `Debian-exim` has `!` (locked).

**Dependencies**
- Depends on shadow-utils test harness/template expansion for `@PASS_SHA512 ...@` and `@TODAY@`.
- Depends on Linux shadow file semantics (`/etc/shadow` parser behavior in tools under test).

**Integration role**
- Serves as input state for a PAM-root/chroot `chpasswd` scenario, mixing:
  - pre-hashed static passwords,
  - dynamically generated hashes/dates,
  - locked/system accounts.
- Enables assertions about password update behavior without needing live account setup.

**Risks / edge cases**
- If token expansion fails, file becomes invalid for expected auth behavior.
- Mixed hash algorithms (MD5 + SHA-512 token outputs) can hide algorithm-policy issues if assertions are weak.
- Date-sensitive token (`@TODAY@`) can cause nondeterminism if test comparisons assume fixed values.
- Real-looking hashes in fixtures can confuse reviewers into treating this as production credential policy (it is test data).

**Study notes**
- Verify where `@PASS_SHA512 ...@` and `@TODAY@` are expanded in this test suite.
- Check whether the test explicitly validates algorithm choice or only successful password change.
- Confirm whether root PAM path under test is expected to preserve or replace existing hash formats.

