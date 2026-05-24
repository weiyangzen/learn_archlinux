# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/24_chpasswd_password_SHA512_rounds_9000/data/shadow

Source group: `group-007641-4d779b991d4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/24_chpasswd_password_SHA512_rounds_9000/data/shadow`

**Purpose**
- Fixture `shadow` database used by a `chpasswd` + PAM test case focused on SHA512 hashing with a configured rounds value (`9000`, per directory name).
- Provides controlled pre-test account state for validating password update behavior.

**Important symbols / configuration**
- Standard `/etc/shadow` fields are present: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- `@PASS_SHA512 test2@` and `@PASS_SHA512 test@` are template tokens (for `lp` and `nobody`) that should resolve to SHA512 password hashes for known plaintexts.
- `@TODAY@` is a template token for the current day count used in `lastchg`.
- `*` and `!` in password field mark locked/non-login accounts (e.g., `daemon`, `Debian-exim`).
- `root` uses a fixed `$1$...` hash (MD5 marker), likely as a stable control record not targeted by this test input.

**Dependencies**
- Depends on test harness/template expansion that replaces `@PASS_SHA512 ...@` and `@TODAY@` before execution.
- Depends on shadow-utils test framework and PAM/chpasswd path under `tests/usertools/chpasswd-PAM`.

**Integration role**
- Acts as baseline credential store loaded by the specific test case `24_chpasswd_password_SHA512_rounds_9000`.
- Supports assertions that `chpasswd` writes/validates SHA512-format hashes under PAM policy with the expected rounds configuration.

**Risks / edge concerns**
- If template expansion fails, file contents are invalid for real shadow parsing (`@...@` tokens remain literal).
- Mixed hash schemes in fixture (`$1$` plus SHA512 placeholders) can confuse analysis if expected-updated users are not clearly scoped.
- Day-based token (`@TODAY@`) can make golden-output comparisons brittle unless normalized by harness logic.

**Study notes**
- Correlate with this test’s PAM config and expected output to confirm where `rounds=9000` is enforced (PAM policy vs `chpasswd` options).
- Verify which accounts are actually updated in the test (likely `lp`/`nobody`) and which are control-only.
- Check sibling test cases in `chpasswd-PAM` for pattern reuse (`@PASS_SHA*`, `@TODAY@`) to understand fixture templating conventions.

