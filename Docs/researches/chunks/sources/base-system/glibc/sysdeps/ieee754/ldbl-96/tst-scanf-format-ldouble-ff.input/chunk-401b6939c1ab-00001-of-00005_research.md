## Chunk Notes — `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-ff.input` (`chunk-401b6939c1ab-00001-of-00005`)

- **Purpose**
  - Data-driven test vectors for `scanf`-family parsing of `long double` on `ldbl-96` (Intel 80-bit-in-96-bit storage path).
  - This chunk stresses `%LF` conversion correctness for normal values, extreme magnitudes, overflow boundaries, signed zero, infinities, NaNs (with payload), and very long decimal strings.

- **Important symbols / configuration visible**
  - Format patterns: `%LF`, `%*LF`, `%1LF`, `%*1LF`.
  - Colon-delimited records with fields matching the shared skeleton contract:
    - `format : input : expected_result : expected_count [: expected_value]`
    - `expected_value` appears when conversion is expected to assign.
  - Expected values use canonical forms like:
    - Hex float (`0x1.fffffffffffffffep16383`, `0x1p-16382`)
    - Signed zero (`-0x0`, `0x0`)
    - `inf`, `nan(...)`
  - `%*` rows mirror non-`*` rows to validate assignment suppression separately from token consumption and return/count behavior.
  - `%1LF` rows in this chunk intentionally enforce width-limited parsing (many become non-assignment / partial-consumption outcomes).

- **Dependencies**
  - Parsed by `tst-scanf-format-skeleton.c` record reader/validator.
  - Numeric reference parsing and bit-pattern comparison are handled via `tst-scanf-format-real.h` plus `sysdeps/ieee754/ldbl-96/tst-scanf-format-skeleton-ldouble.c`.
  - Execution wrapper for this variant is provided by `tst-scanf-format-vf.h` (`vfscanf` path).

- **Integration role**
  - Acts as regression corpus for the long-double floating parser path used by `scanf`-family calls.
  - Verifies not only parsed value but also return code and `%lln`-based consumed-character count, which catches tokenizer/width behavior regressions.

- **Risks / fragility**
  - Extremely long literals and boundary exponents are sensitive to rounding-path bugs and performance cliffs.
  - Expectations are ABI-specific to `ldbl-96` representation/bitwise comparison behavior.
  - Locale drift (non-`.` radix) can invalidate many rows if the test environment is not controlled.

- **Study notes**
  - For debugging failures, map each line to: format parse path, conversion success (`result`), consumed length (`count`), then value match.
  - The `%LF` vs `%1LF` pairs are especially useful for isolating width-handling bugs from core numeric conversion bugs.
