# Research: `sources/arch-packaging/arch-install-scripts/test/test_valid_number_of_base`

## Purpose
Verifies numeric-string validation helper across multiple bases, ensuring accepted digit ranges align with declared radix.

## Important Symbols / Config
- Function under test: `valid_number_of_base <base> <string>` from `fstab-helpers`.
- Base-16 cases:
- Accept: `feedfacebeef`, `1234567890`.
- Reject: `feedsfacebeef` (`s` invalid in hex).
- Base-10 cases:
- Accept: `1234567890`.
- Reject: `1234.567890` (decimal point), `1234567890abcdef` (alpha digits invalid).
- Base-18 cases:
- Accept: `1234567890abcdefgh`.
- Reject: `1234567890abcdefghi` (`i` exceeds base-18 max digit set).

## Dependencies
- `bash`.
- `./fstab-helpers` for validator implementation.
- `./test/common` for expectation macros.

## Integration Role
Protects input-validation behavior likely used for parsing numeric mount or configuration values. Prevents silent acceptance of malformed base-specific values.

## Risks
- Coverage is character-set focused; does not test empty strings, uppercase letters, sign prefixes, whitespace trimming, or very large lengths.
- Assumes lowercase alphabetic digits; case-handling policy is not documented in this test.

## Study Notes
- Add boundary tests for highest allowed digit per base (e.g., base-2, base-36) and invalid base arguments themselves.
- Pair with property-style generation to stress validator consistency.
