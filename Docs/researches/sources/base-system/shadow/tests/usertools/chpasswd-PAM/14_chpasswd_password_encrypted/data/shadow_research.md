# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/14_chpasswd_password_encrypted/data/shadow

Source group: `group-007605-54c332125cb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/14_chpasswd_password_encrypted/data/shadow`

### Purpose
Test fixture for a `shadow` database used by `chpasswd` + PAM tests, specifically the scenario where input passwords are already encrypted (`14_chpasswd_password_encrypted`).

### Important Symbols / Configuration
- Shadow entry format: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- `root` has an MD5-crypt hash (`$1$...`), indicating pre-encrypted password material is present.
- Many system accounts use `*` or `!` in password field:
  - `*` means login disabled via password auth.
  - `!` (e.g., `Debian-exim`) indicates locked password.
- `lp` and `nobody` use clear placeholders (`test2`, `test`) with `@TODAY@` in `lastchg`, implying templated substitution at test runtime.
- Aging defaults mostly `0:99999:7` (no minimum age, very long max age, 7-day warning).

### Dependencies
- Consumed by shadow-utils test harness for `chpasswd`/PAM behavior.
- Depends on preprocessing that resolves `@TODAY@` into an actual day count.
- Semantics depend on Linux shadow password conventions and crypt hash prefixes.

### Integration Role
- Serves as baseline account state before running the encrypted-password update test.
- Lets the test verify how `chpasswd` handles mixed account states (hashed, locked, disabled, placeholder passwords) without touching real system `/etc/shadow`.

### Risks / Edge Cases
- If `@TODAY@` is not substituted, parser/test logic may fail or behave unpredictably.
- MD5 hash (`$1$`) is legacy/weak in real systems; acceptable in tests but could confuse security expectations.
- Plaintext-like fixture values (`test`, `test2`) are test-only; accidental reuse outside isolated tests would be unsafe.
- Subtle behavior differences may occur if PAM/crypt defaults on host differ from expected test environment.

### Study Notes
- Key learning point: this fixture is about **input interpretation** (encrypted vs plaintext) more than password strength.
- Compare with neighboring test cases to see how hash prefixes (`$1$`, `$5$`, `$6$`, etc.) and PAM settings alter expected outcomes.
- Track where `@TODAY@` substitution happens in the test framework to understand deterministic aging assertions.

