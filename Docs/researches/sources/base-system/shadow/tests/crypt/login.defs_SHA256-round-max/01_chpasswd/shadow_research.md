# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-max/01_chpasswd/shadow

Source group: `group-005147-e64c72627253`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-max/01_chpasswd/shadow`

### Purpose
Test fixture for Shadow’s `chpasswd` crypt behavior under the `login.defs_SHA256-round-max` scenario.  
It provides a baseline `/etc/shadow` state with one templated account (`nobody`) intended to be rewritten/validated during the test.

### Important symbols / configuration
- Shadow entry format: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- `root:$1$...`:
  - `$1$` indicates an MD5-crypt hash (legacy baseline account in fixture).
- System accounts mostly use `*` or `!` in password field:
  - `*` = password login disabled.
  - `!` = locked account.
- `nobody:@PASS_SHA256 test@:@TODAY@:0:99999:7:::`:
  - `@PASS_SHA256 test@` is a template token, likely replaced by harness with a SHA256-based hash output for this test case.
  - `@TODAY@` is a dynamic token for `lastchg` date field.
- Aging policy values (`0:99999:7`) are consistent with typical defaults and likely irrelevant to crypt-round validation except as stable fixture context.

### Dependencies
- Consumed by Shadow test harness for `tests/crypt/.../01_chpasswd`.
- Depends on token-substitution logic for `@PASS_SHA256 test@` and `@TODAY@`.
- Semantics depend on glibc/libxcrypt shadow hash prefixes and `chpasswd` behavior controlled by `login.defs`.

### Integration role
- Acts as input/expected-state anchor in a crypt regression test suite.
- Likely paired with `login.defs` in same scenario directory to assert SHA256 round/max handling during password updates.
- Ensures non-target accounts remain stable while target templated account is evaluated.

### Risks / edge cases
- Placeholder substitution failures (`@PASS_SHA256...`, `@TODAY@`) can create false failures unrelated to crypt logic.
- Mixed hash schemes (MD5 for `root`, SHA256 templated for `nobody`) may obscure assumptions if test scripts infer a single scheme globally.
- Date-sensitive token usage can introduce nondeterminism if timezone/day rollover handling is weak.
- Account lock markers (`*`, `!`) must be preserved exactly; accidental normalization could break fixture fidelity.

### Study notes
- When reviewing related test scripts, confirm where template tokens are expanded and whether expansion happens pre/post `chpasswd`.
- Verify this case specifically checks SHA256 rounds/max behavior from `login.defs`, not just algorithm selection.
- Track whether assertions compare full hash strings or only prefix/round metadata; this affects brittleness across crypt backend versions.

