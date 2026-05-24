## Source Chunk: `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input` (bytes 262144–524288)

### Purpose
This chunk is test-vector data for glibc `scanf` long-double (`%Lf`) parsing on the `ldbl-96` target. It stresses conversion correctness, rounding, and edge-case handling with very large decimal inputs and special tokens.

### Important Symbols / Data Conventions
- Format patterns in this chunk include `%1Lf`, `%2Lf`, `%3Lf` and assignment-suppressed variants `%*1Lf`, `%*2Lf`, `%*3Lf`.
- Inputs include:
  - Extremely long signed/unsigned decimal strings (many thousands of digits).
  - `infinity`, `+infinity`, `-infinity`.
  - `nan()`, `nan(09A_Zaz)`, signed NaNs.
  - Signed zero forms: `-0.0`, `-.0`, `.0`, very long subnormal-looking zero-prefixed decimals.
- Records are colon-delimited with trailing expected-result fields (for example hex-float-like outputs such as `-0x0`, `0x1.6p3`, `inf`, `nan`), plus numeric status fields. Exact field semantics are not fully visible in this chunk alone.

### Dependencies
- Consumed by a glibc scanf-format test harness for this input file.
- Behavior depends on:
  - glibc `vfscanf`/float parsing implementation,
  - `long double` layout and rounding for `ieee754/ldbl-96`,
  - special-token parsing rules for INF/NAN payloads.

### Integration Role
This file is a golden-input corpus: the test runner reads each row, runs a scan with the provided format/input, and compares scan outcome plus normalized floating result against expected metadata.

### Risks / Fragility
- Very high brittleness: tiny parser or rounding changes can flip expected hex-float outputs.
- Width-limited scans (`%1Lf`, `%2Lf`, `%3Lf`) can be easy to regress due to partial-token consumption rules.
- Signed zero and NaN payload/sign behavior are platform-sensitive.
- Chunk ends mid-record (`%*3Lf:+1189...`), so this view is incomplete and should not be interpreted as a standalone valid dataset.

### Study Notes
- This segment heavily targets boundary behavior rather than typical numeric inputs.
- Repeated paired cases (`%Lf` vs `%*Lf`) verify both conversion semantics and assignment-suppression behavior.
- Presence of both decimal giant literals and special literals suggests coverage of normal conversion path plus fast-path token recognition.
