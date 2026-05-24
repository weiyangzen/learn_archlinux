# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/02_chpasswd_multiple_users/data/shadow

Source group: `group-007565-1aabd19ac8ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/chpasswd-PAM/02_chpasswd_multiple_users/data/shadow`

### Purpose
Static fixture for a `chpasswd` PAM test case (`02_chpasswd_multiple_users`).  
It represents an `/etc/shadow`-style input state with mixed account types and tokenized expected values.

### Important symbols / configuration
- Shadow record format used throughout:  
  `login:passwd:lastchg:min:max:warn:inactive:expire:flag`
- Placeholder tokens:
  - `@PASS_DES test2@` for user `lp`
  - `@PASS_DES test@` for user `nobody`
  - `@TODAY@` in `lastchg` for those same users
- Account password markers present:
  - `*` (locked/no login password) on many system users
  - `!` on `Debian-exim`
  - `$1$...` (MD5-crypt hash style) for `root`

### Dependencies
- Consumed by the shadow test harness for this test directory.
- Depends on token expansion/substitution logic in the test framework for `@PASS_DES ...@` and `@TODAY@`.
- Semantics rely on shadow-utils parsing rules for `/etc/shadow` entries.

### Integration role
- Provides baseline account database state for validating multi-user password update behavior via `chpasswd` under PAM.
- Inclusion of both normal/system/locked users helps verify that only targeted accounts are modified and formatting stays valid.

### Risks / edge cases
- Test fragility if token replacement is missing or changes (`@PASS_DES`, `@TODAY@` left literal).
- Hash algorithm assumptions (`DES` placeholders, explicit MD5 hash for `root`) may become incompatible with stricter PAM/hash policy defaults.
- Date-sensitive assertions can fail if `@TODAY@` handling differs across environments/timezones.

### Study notes
- Compare with sibling test fixtures to see which users are expected to change after `chpasswd`.
- Confirm whether this file is pre-state, expected post-state, or both depending on harness phase.
- Track how placeholder macros are generated to understand portability across libc/PAM configurations.

