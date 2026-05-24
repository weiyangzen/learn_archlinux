# Research: sources/security/openssl/test/recipes/04-test_params_conversion_data/native_types.txt

Source group: `group-027128-0be70e978e21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/04-test_params_conversion_data/native_types.txt`

### Purpose
Defines table-driven test vectors for OpenSSL parameter type conversion behavior across native numeric types.  
Each block sets a source `type` and expected conversion outcomes into `int32`, `int64`, `uint32`, `uint64`, and `double`.

### Important symbols / configuration
- `type=<...>`: source parameter type under test (`int32`, `uint32`, `int64`, `uint64`, `double`).
- Target assignments (`int32=...`, etc.): expected converted value or `invalid`.
- `invalid`: conversion must fail (range/sign/precision/representation constraints).
- Commented boundary markers document critical thresholds:
  - Signed 32-bit edges: `±2^31`, `2^31-1`
  - Unsigned 32-bit edges: `2^32-1`, `2^32`
  - IEEE-754 integer-precision edge: `2^53-1`, `2^53`
  - 64-bit signed boundary: `2^63-1`, `2^63`
  - Non-integer and special doubles: `0.5`, `inf`, very large magnitudes (`1e100`, `-1e100`)

### Dependencies
- Consumed by OpenSSL test recipe logic for params conversion (this file is data-only).
- Depends on parser conventions for:
  - block separation by blank lines
  - `key=value` format
  - `#` comments
  - literal `invalid` and numeric tokens including `inf`.

### Integration role
Acts as a conformance oracle for conversion semantics:
- Ensures sign safety (negative to unsigned rejected).
- Ensures width/range checks across 32/64-bit domains.
- Ensures float-to-integer constraints and double precision limits are enforced.
- Verifies behavior for special/unsupported floating-point forms.

### Risks
- A duplicated comment label near `9223372036854775808` says `# 2^63-1` though value is `2^63`; this can mislead maintainers.
- Coverage is numeric-focused; NaN/negative zero/subnormal handling is not represented here.
- If parser/token rules change (e.g., handling of `inf`), expectations may silently drift unless test harness validates syntax strictly.

### Study notes
- This file encodes policy, not implementation: use it to infer intended conversion contract before reading conversion code.
- The `2^53` pass/fail split is the key signal for exact-integer requirements when mapping through `double`.
- Compare this dataset with sibling conversion-data files to confirm consistency for non-native/BIGNUM/string-backed param paths.

