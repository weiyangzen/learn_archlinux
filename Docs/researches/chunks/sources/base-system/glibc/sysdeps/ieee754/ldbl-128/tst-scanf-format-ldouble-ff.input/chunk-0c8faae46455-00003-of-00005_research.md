## `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ff.input` (chunk `00003/00005`)

- **Purpose**
  - This chunk is a dense test-vector corpus for `scanf` floating parsing on `ldbl-128` (`long double` IEEE binary128 target).
  - It stresses conversion correctness for decimal text into `%LF` with extreme magnitudes, width limits, signs, `INF/INFINITY`, `NAN(...)`, and zero/subnormal edge cases.

- **Important symbols/configuration seen**
  - Format patterns: `%3LF`, `%*3LF`, `%4935LF`, `%*4935LF`, `%5000LF`, `%*5000LF`.
  - Widths (`3`, `4935`, `5000`) are intentional stress knobs: tiny width truncation and very large width parsing.
  - Inputs include:
    - Very long signed decimals (thousands of digits).
    - `INFINITY`, `+INFINITY`, `-INFINITY`.
    - `NAN()`, `NAN(09A_Zaz)` and signed variants.
    - `0.0`, `.0`, `-0.0`, plus extremely long zero strings.
  - Expected numeric outputs are expressed in hex-float style (`0x1....p16383`, `0x1p-16382`, `-0x0`, `nan(...)`, `inf`), indicating exact expected `long double` result.
  - Each line is colon-delimited and appears to encode: `format : input : expected-assignment-count : consumed-length : expected-value` (with some fields empty for no-assignment cases).

- **Dependencies**
  - Consumed by the glibc test harness for `tst-scanf-format-ldouble-ff` (not shown in this chunk).
  - Relies on libc `scanf`/floating parser behavior for binary128 long double.
  - Implicitly assumes C-locale decimal formatting (`.` as radix) and case-insensitive handling of `inf`/`nan`.

- **Integration role**
  - Acts as data-driven verification input for architecture-specific `sysdeps/ieee754/ldbl-128` behavior.
  - Validates both assignment and suppression (`*`) semantics plus character-consumption counts, not just final numeric value.

- **Risks / fragility**
  - Very high precision and boundary expectations can be toolchain/architecture sensitive if binary128 handling differs.
  - Width/consumed-count checks are brittle if parser behavior changes subtly.
  - Locale leakage could break `.`-based cases.
  - Huge literals can make failures hard to triage without helper tooling.

- **Study notes**
  - Confirm exact field schema from the matching test driver before interpreting failures.
  - Pay attention to overflow/near-overflow expectations (`...p16383`) versus infinity transitions.
  - Compare `%4935LF` and `%5000LF` cases to understand width clipping effects on both parsed value and consumed count.

