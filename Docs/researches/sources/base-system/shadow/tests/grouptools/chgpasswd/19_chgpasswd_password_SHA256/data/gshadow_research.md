# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/19_chgpasswd_password_SHA256/data/gshadow

Source group: `group-005709-59b82c5e9b29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/19_chgpasswd_password_SHA256/data/gshadow`

### Purpose
Test fixture for `chgpasswd` group-password behavior when SHA-256 hashing is expected.  
This `gshadow` snapshot defines baseline secure-group entries before/after test-driven substitution/comparison.

### Important symbols / configuration
- `group:password:admins:members` format is used throughout.
- Most system groups use `*` (locked/no usable group password).
- Two entries use placeholder tokens in the password field:
  - `lp:@PASS_SHA256 test2@::`
  - `nogroup:@PASS_SHA256 test@::`
- `crontab:x::` and `Debian-exim:x::` keep literal `x`, indicating non-locked placeholder style in this fixture.

`@PASS_SHA256 ...@` is likely a test harness macro that gets replaced with deterministic SHA-256 crypt strings for comparison.

### Dependencies
- Consumed by Shadow’s `grouptools/chgpasswd` test framework.
- Depends on fixture/macro expansion logic that understands `@PASS_SHA256 <plaintext>@`.
- Coupled to expected hashing algorithm configuration for this specific test case (`19_chgpasswd_password_SHA256`).

### Integration role
Acts as canonical input/expected data for validating that `chgpasswd` writes group passwords using SHA-256 and preserves unrelated group entries unchanged.

### Risks / fragility
- If macro expansion rules change, this fixture may fail without `chgpasswd` itself being broken.
- Mixed password markers (`*`, `x`, macro-expanded hashes) can hide semantic mismatches if assertions are too loose.
- Group-order sensitivity: tests may break if comparator requires exact ordering and upstream fixture generation changes order.

### Study notes
- Verify where `@PASS_SHA256 ...@` is resolved (likely common test helper) to confirm whether this file is input, expected output, or both.
- Cross-check sibling tests (`SHA512`, `MD5`, etc.) to understand algorithm-selection coverage and shared invariants.
- Confirm whether `x` in this suite is treated as valid placeholder vs. locked-state differences in group-password logic.

