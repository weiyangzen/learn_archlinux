# Research: sources/base-system/shadow/tests/crypt/login.defs_none/01_chpasswd/shadow

Source group: `group-005166-8dfede5897e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_none/01_chpasswd/shadow`

### Purpose
Test fixture for Shadow suite `chpasswd` crypto behavior when `login.defs` is effectively “none”/unset (`login.defs_none`).  
It provides a baseline `/etc/shadow` state used by the test harness.

### Important symbols / configuration
- Shadow entry format is standard 9-field colon-separated:
  `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`
- `root` has a concrete hash:
  - `$1$...` prefix indicates **MD5-crypt** format.
- Most system/service accounts use `*` or `!` in password field:
  - `*` = login via password disabled/no valid hash
  - `!` = locked password entry
- `nobody` entry uses harness placeholders:
  - `@PASS_DES test@` likely means “expected DES-crypt hash for password `test`”
  - `@TODAY@` likely templated to current day count at runtime
- Aging defaults are mostly `0:99999:7` (min/max/warn).

### Dependencies
- Consumed by Shadow test infrastructure (likely shell/perl scripts in adjacent test dirs).
- Depends on template substitution logic for tokens like `@TODAY@` and `@PASS_DES ...@`.
- Depends on `chpasswd` and crypt backend behavior under “no login.defs policy” scenario.

### Integration role
- Acts as input state for a crypto-focused `chpasswd` regression/behavior test.
- Lets the suite verify hash generation/retention and account aging handling without relying on host `/etc/shadow`.

### Risks / edge cases
- Placeholder substitution failures (`@TODAY@`, `@PASS_DES ...@`) can produce false negatives.
- MD5-crypt (`$1$`) is legacy/insecure for production; here it is acceptable as test data but can confuse readers.
- Locked/disabled semantics (`*` vs `!`) are subtle; incorrect assumptions can break assertions.

### Study notes
- To understand exact expectations, inspect sibling test driver/assertion files under:
  `.../tests/crypt/login.defs_none/01_chpasswd/`.
- Confirm how `@PASS_DES` is expanded (actual DES hash algorithm/rounding/salt rules).
- Verify whether the test validates only `nobody` mutation or broader file invariants.

