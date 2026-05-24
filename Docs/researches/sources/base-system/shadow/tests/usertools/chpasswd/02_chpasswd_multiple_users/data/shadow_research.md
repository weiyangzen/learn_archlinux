# Research: sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/data/shadow

Source group: `group-007687-6d608f0d6da2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/data/shadow`

**Purpose**
- Test fixture `shadow` file used by the `chpasswd` usertools test case for “multiple users.”
- Encodes expected pre/post password state for several accounts so test logic can verify multi-user password updates.

**Important symbols / configuration**
- Standard `/etc/shadow`-style colon fields appear: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- Placeholder macros indicate template substitution during test setup:
  - `@PASS_DES test2@` for `lp`
  - `@PASS_DES test@` for `nobody`
  - `@TODAY@` in `lastchg` fields for those users
- `root` has a fixed MD5-crypt hash (`$1$...`), likely a control account that should remain unchanged.
- Most system accounts use `*` (locked/no password), `Debian-exim` uses `!` (disabled login marker).

**Dependencies**
- Depends on the test harness/template engine that replaces `@PASS_DES ...@` and `@TODAY@`.
- Depends on `chpasswd` behavior and shadow-utils parsing semantics for password markers (`*`, `!`, hashed strings).

**Integration role**
- Serves as canonical test data for a specific scenario where multiple users get password updates in one operation.
- Helps validate that only intended accounts are updated and password-aging metadata (`lastchg`) is set correctly.

**Risks / edge cases**
- Hard dependency on DES-hash generation macro; failures occur if hashing algorithm/config differs.
- Date-sensitive placeholder (`@TODAY@`) can cause flaky comparisons if timezone/day-boundary handling is inconsistent.
- Different interpretations of lock markers (`*` vs `!`) across environments could affect portability.

**Study notes**
- Compare this fixture against corresponding `passwd`, input vectors, and expected-output files in the same test directory to confirm which users are targeted.
- Verify whether tests assert exact hashes or only structural validity after macro expansion.
- Track whether `root` hash is intentionally immutable in this test to detect accidental broad updates.

