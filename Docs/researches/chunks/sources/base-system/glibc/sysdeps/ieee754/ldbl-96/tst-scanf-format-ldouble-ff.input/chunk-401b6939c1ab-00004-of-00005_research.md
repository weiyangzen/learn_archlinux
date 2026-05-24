## Chunk Notes: `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-ff.input` (chunk 4/5)

### Purpose
This chunk is a dense set of `scanf` test vectors for `long double` (`L` length modifier) in the `ldbl-96` target. It stresses parsing behavior with extreme decimal lengths, width limits, special values, sign handling, and assignment suppression.

### Important Symbols / Configuration
- Format patterns seen heavily:
  - `%3LF`, `%5000LF`
  - `%*3LF`, `%*5000LF` (`*` = suppress assignment)
- Input classes:
  - Huge decimal magnitudes (with/without leading zeros), extreme tiny decimals, `.0`, `-.0`, signed forms.
  - `INFINITY`, `NAN()`, `NAN(09A_Zaz)`, signed variants.
- Expected-result fields (inferred from structure):
  - Conversion success/count (`1` vs `0`)
  - Consumed length / parse position
  - Canonical expected value (`inf`, `nan(...)`, hex float like `0x1.fffffffffffffffep16383`, signed zero `-0x0`, min-normal boundary `±0x1p-16382`).

### Dependencies / Integration Role
- This is data-only input for a glibc test harness that reads these vectors and validates `scanf` behavior.
- Tied to `ldbl-96` semantics (x87-style extended precision), so expected hex results are target-specific and used as regression guards for float parser behavior.

### Risks
- Very brittle boundary vectors: tiny parser/rounding changes can flip expected outcomes.
- Width-sensitive cases (`%3LF` vs `%5000LF`) can fail if tokenization rules change.
- Special-token handling (`NAN(...)`, `INFINITY`, sign rules) is portability-sensitive.
- Likely locale-sensitive unless harness forces `C` locale (not visible in this chunk).

### Study Notes
- `%*...` cases confirm “consume but do not assign” semantics.
- Width-3 cases intentionally reject/truncate otherwise valid long tokens.
- Signed-zero expectations are explicitly checked.
- Several vectors appear crafted exactly at overflow/underflow rounding boundaries for 96-bit `long double`.
