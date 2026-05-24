# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/01_chpasswd/shadow

Source group: `group-005155-8337ef3de766`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/01_chpasswd/shadow`

### Purpose
Test fixture for a Shadow test case (`crypt/login.defs_SHA256-round-min/01_chpasswd`) that defines expected `/etc/shadow`-style account records during/after a `chpasswd` flow.

### Important symbols / configuration
- File uses standard shadow fields: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- `nobody` password field is templated: `@PASS_SHA256 test@`.
  - This strongly indicates the test harness injects a SHA-256 crypt result for the literal input `test`.
- `nobody` `lastchg` is templated: `@TODAY@` (day count substitution at runtime).
- Most system users use `*` (non-login/locked), while `Debian-exim` uses `!` (locked marker).
- `root` has a fixed hash starting with `$1$...` (MD5-crypt format marker), likely serving as unchanged baseline data.

### Dependencies
- Shadow suite test harness/template expander (for `@PASS_SHA256 ...@`, `@TODAY@`).
- `chpasswd` behavior under `login.defs` policy.
- `crypt(3)` algorithm handling and hash prefix conventions.
- Date/day-count computation used by tests.

### Integration role
Acts as a golden/reference shadow database snapshot for this specific crypt-policy test scenario, validating password hashing and account aging field updates for target account(s), especially `nobody`.

### Risks / fragility
- Placeholder substitution failures would cause false negatives.
- Hash algorithm-policy mismatch risk: fixture mixes fixed `$1$` root hash with SHA256-templated target account.
- Day-based `@TODAY@` handling can be brittle if timezone/day-rollover logic differs across environments.
- Semantics of `*` vs `!` lock markers must match tool expectations.

### Study notes
- Verify whether this file is expected output or initial state in the test script.
- Cross-check companion test inputs (`login.defs`, passwd input payload) to confirm SHA256-round-min assertions.
- Confirm harness replacement rules for `@PASS_SHA256 ...@` and exact comparison mode (literal vs normalized).

