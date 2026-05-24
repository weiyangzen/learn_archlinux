# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/22_chpasswd_password_SHA512/data/shadow

Source group: `group-007633-c2f6ebf70c4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/22_chpasswd_password_SHA512/data/shadow`

**Purpose**
- Fixture `shadow` file for a `chpasswd` + PAM test case targeting SHA-512 password hashing behavior.
- Provides baseline account entries where selected passwords are tokenized for test-time substitution.

**Important symbols / configuration**
- Shadow entry format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- Placeholder tokens:
  - `@PASS_SHA512 test2@` for user `lp`
  - `@PASS_SHA512 test@` for user `nobody`
  - `@TODAY@` in `lastchg` field for those same users
- Locked/system accounts use `*` or `!` in password field (non-login).
- `root` is pre-filled with `$1$...` (MD5-crypt style), which contrasts with the test’s SHA-512 target and likely serves as control/background data.

**Dependencies**
- Test harness/template engine that replaces `@PASS_SHA512 ...@` and `@TODAY@` before execution.
- `shadow`/`chpasswd` tooling and PAM stack behavior under test.
- Hash-generation helper for SHA-512 crypt strings (likely `$6$...` output after substitution).

**Integration role**
- Input data fixture consumed by the `22_chpasswd_password_SHA512` scenario.
- Validates that updated/generated password hashes for designated accounts match SHA-512 expectations while preserving unrelated account rows.

**Risks / edge cases**
- If token substitution fails, the file becomes invalid for auth tooling and test signal is misleading.
- Mixed hash schemes (`root` MD5 vs expected SHA-512 for targets) can confuse assertions if checks are too broad.
- Date token (`@TODAY@`) introduces time sensitivity; improper date normalization can cause flaky comparisons.
- Literal spaces in token payload (`test2`, `test`) require robust parser handling.

**Study notes**
- Confirm whether assertions are scoped to `lp`/`nobody` only or all accounts.
- Check how `@PASS_SHA512 ...@` is expanded (salt policy, deterministic vs random).
- Verify whether `lastchg` is asserted exactly or only checked as “updated/non-empty.”

