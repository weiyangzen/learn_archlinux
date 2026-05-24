# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/23_chpasswd_password_SHA512_rounds_900/data/shadow

Source group: `group-007637-e344bad26df1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/23_chpasswd_password_SHA512_rounds_900/data/shadow`

### Purpose
Test fixture for `/etc/shadow` used by the `chpasswd` PAM test case focused on SHA-512 password handling with a configured rounds value (`...SHA512_rounds_900...`). It seeds account states before the test runs.

### Important Symbols / Configuration
- Shadow entry format is standard 9-field `:`-separated records.
- Placeholder tokens indicate templating by the test harness:
  - `@PASS_SHA512 test2@` (for user `lp`)
  - `@PASS_SHA512 test@` (for user `nobody`)
  - `@TODAY@` for last password change date.
- `root` has a fixed `$1$...` hash (MD5-style identifier), likely intentional baseline/control.
- Service/system users mostly use `*` or `!` to represent locked/non-login passwords.
- Password aging defaults commonly set to `0:99999:7` across entries.

### Dependencies
- Depends on test framework token substitution for `@PASS_SHA512 ...@` and `@TODAY@`.
- Depends on `chpasswd` + PAM stack behavior in the surrounding test case.
- Implies helper logic that can generate deterministic SHA-512 hashes for fixture replacement.

### Integration Role
- Serves as input state for one specific test scenario under `chpasswd-PAM`.
- Provides mixed account types (real hash, locked accounts, templated SHA-512 targets) so assertions can verify only intended entries are changed and with correct hash policy/metadata.

### Risks / Edge Cases
- If token replacement fails, fixture becomes invalid for runtime checks.
- `root` using MD5 while test targets SHA-512 could confuse analysis if assertions are too broad.
- Day-based `@TODAY@` substitution may introduce non-determinism if test assertions don’t account for date changes.
- Minor formatting drift (extra whitespace/newlines) could break strict parser-based tests.

### Study Notes
- In this fixture, `$1$` is a useful marker to distinguish legacy MD5-style hash from SHA-512 test-generated hashes (typically `$6$`).
- `lp` and `nobody` are the key subjects for SHA-512 substitution/verification.
- Review companion test script/assertions to confirm whether it validates rounds directly in resulting `$6$...rounds=900...` hash text.

