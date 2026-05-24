# Research: sources/base-system/shadow/tests/passwd/20_passwd_user_change_password_same_user/data/shadow

Source group: `group-006898-da57d3c7f860`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/passwd/20_passwd_user_change_password_same_user/data/shadow`

**Purpose**
- Fixture `/etc/shadow` data for a `passwd` test case where a non-root user (`foo`) changes their own password.
- Provides deterministic account/password-aging state before test execution.

**Important symbols / configuration**
- Shadow format fields: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- `foo:@PASS_SHA512 password-foo@:@TODAY@:0:99999:7:::`:
  - `@PASS_SHA512 password-foo@` is a test macro placeholder for a generated SHA-512 hash of `password-foo`.
  - `@TODAY@` is a date macro placeholder for current day count (days since epoch), enabling stable aging logic in tests.
  - `min=0`, `max=99999`, `warn=7` means password changes allowed immediately, effectively no forced expiry in normal test window.
- System/service users mostly use `*` or `!` in password field, representing locked/non-login accounts.
- `root` includes a concrete `$1$...` hash (MD5-crypt style), likely legacy baseline data in fixture.

**Dependencies**
- Test harness that expands `@PASS_SHA512 ...@` and `@TODAY@` before invoking `passwd`.
- `passwd`/`shadow` parsing behavior from the shadow suite under test.
- Likely paired with matching `passwd`/`group` fixture files in the same test directory (not shown here).

**Integration role**
- Serves as input state for test `20_passwd_user_change_password_same_user`.
- Ensures the test validates “same user password change” flow without admin override and without expiry-policy interference.

**Risks / edge cases**
- If macro substitution fails, file is invalid for real `shadow` consumers, causing false test failures.
- Mixed hash schemes (`$1$` for root vs SHA-512 macro for `foo`) could hide algorithm-specific regressions if assertions are weak.
- `@TODAY@` introduces time-coupling; incorrect day computation can break aging-related checks.

**Study notes**
- Focus on how test framework materializes placeholders and whether assertions verify hash algorithm/prefix after change.
- Compare expected `lastchg` updates for `foo` pre/post `passwd` run.
- Confirm locked system accounts remain unchanged to catch unintended side effects.

