# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/21_chpasswd_password_SHA256_rounds_9000/data/shadow

Source group: `group-007629-215dfb40bac5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/21_chpasswd_password_SHA256_rounds_9000/data/shadow`

### Purpose
Fixture/template for a `shadow` database used by the `chpasswd` PAM test case focused on SHA256 with `rounds=9000`. It seeds baseline account entries before the test mutates or validates password hashes.

### Important Symbols / Configuration
- Shadow line format is standard 9-field `/etc/shadow` layout: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- `@PASS_SHA256 test2@` and `@PASS_SHA256 test@` are template tokens (for `lp` and `nobody`) likely expanded by test harness into SHA256 crypt hashes.
- `@TODAY@` token is a dynamic date placeholder for `lastchg`.
- `root` uses a fixed `$1$...` hash (`$1$` = MD5 crypt), likely as a control/non-target user.
- Most system users use `*` or `!` to indicate locked/non-login passwords.

### Dependencies
- Test harness/token expander that resolves `@PASS_SHA256 ...@` and `@TODAY@`.
- `shadow`/`libcrypt` hash semantics (algorithm ID prefixes like `$1$`, `$5$`).
- PAM + `chpasswd` test driver in surrounding `chpasswd-PAM` suite.

### Integration Role
- Provides deterministic initial account state for test `21_chpasswd_password_SHA256_rounds_9000`.
- Enables assertions that selected users (`lp`, `nobody`) receive SHA256 hashes with intended rounds policy after `chpasswd` execution.

### Risks / Fragility
- If token expansion changes, fixture meaning changes silently.
- Mixed hash algorithms (`$1$` + generated SHA256) can confuse assertions if test logic assumes uniform algorithms.
- Date-dependent `@TODAY@` may cause brittle comparisons unless normalized by harness.

### Study Notes
- Verify where `@PASS_SHA256 ...@` is implemented and whether it embeds `rounds=9000` explicitly or via PAM config.
- Cross-check this input fixture against expected-output files in the same test directory to confirm targeted users and exact hash prefix/round encoding.


