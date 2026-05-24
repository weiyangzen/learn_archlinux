# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/19_chpasswd_password_SHA256/data/shadow

Source group: `group-007621-4c3b70399ad2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/usertools/chpasswd-PAM/19_chpasswd_password_SHA256/data/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/19_chpasswd_password_SHA256/data/shadow)

- **Purpose**: Static test fixture for `/etc/shadow`-style account data used by the `chpasswd-PAM/19_chpasswd_password_SHA256` test case. It defines baseline account states and tokenized expected password/date fields for validation.
- **Important symbols/configuration**:
  - Shadow record format is standard `name:passwd:lastchg:min:max:warn:inactive:expire:flag`.
  - `@PASS_SHA256 test2@` (user `lp`) and `@PASS_SHA256 test@` (user `nobody`) are harness placeholders for SHA-256 password hashes.
  - `@TODAY@` is a harness placeholder for current day-count (`lastchg` field).
  - `root` has a literal `$1$...` hash (MD5-style prefix), likely as unchanged control data.
  - Many system users use `*` or `!` to indicate locked/non-login passwords.
- **Dependencies**:
  - Depends on test harness macro substitution for `@PASS_SHA256 ...@` and `@TODAY@`.
  - Depends on `chpasswd` + PAM behavior under SHA-256 configuration in this test directory.
- **Integration role**:
  - Acts as expected/seed shadow content to verify that `chpasswd` updates target accounts with SHA-256 hashes and sets change date fields correctly while preserving unrelated account entries.
- **Risks**:
  - Placeholder expansion failures can produce false negatives unrelated to `chpasswd` logic.
  - Hash algorithm mismatches (`SHA256` expectation vs system/pam defaults) can invalidate assertions.
  - Date sensitivity (`@TODAY@`) can cause flaky results if day computation differs across environments/timezones.
- **Study notes**:
  - Correlate with sibling test driver/scripts to confirm whether this file is an input fixture, expected output, or both.
  - Track which accounts are mutation targets (`lp`, `nobody`) vs control rows (`root`, locked system accounts) when analyzing test failures.

