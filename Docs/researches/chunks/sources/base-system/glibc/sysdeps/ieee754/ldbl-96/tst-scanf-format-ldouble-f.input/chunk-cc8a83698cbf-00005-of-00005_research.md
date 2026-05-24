### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input` (chunk `00005/00005`)

- **Purpose**
  - Tail of a generated test-vector file for `scanf` `%f`-family parsing on `long double` (`%Lf`) in the `ldbl-96` sysdeps path.
  - Focuses on extreme-width decimal inputs and boundary values (very large finite values, max finite long double, and `infinity`).

- **Important symbols / configuration seen in this chunk**
  - Format strings: ``%5000Lf`` and ``%*5000Lf``.
  - Width `5000` is intentionally huge to stress width-limited scanning logic.
  - Assignment suppression (`*`) variant validates consumption/parsing without storing.
  - Hex-float expectations appear in records, including:
    - `0x1.1a2b3c4d5e6f7808p12346`
    - `0x1.fffffffffffffffep16383` (near max finite extended precision)
    - `inf`
  - Decimal strings include very long mantissas, sign/zero-padding variants, and explicit `.0`.

- **Likely record structure (inferred from repeated pattern)**
  - Colon-delimited fields encode: input token, expected assignment count, consumed length, expected normalized result text.
  - Suppressed-conversion lines (`%*5000Lf`) consistently show assignment count `0`.
  - Non-suppressed lines (`%5000Lf`) show assignment count `1` for successful conversions.

- **Dependencies**
  - Consumed by the corresponding `tst-scanf-format-ldouble-f` test harness (same basename).
  - Semantics depend on glibc `scanf` float parser and `long double` representation in `ldbl-96`.
  - Assumes C-locale style tokens (`.` decimal point, `inf` spelling).

- **Integration role**
  - Provides golden input/expected-output vectors for regression testing of parser correctness, rounding/overflow handling, and width behavior under massive numeric tokens.
  - This tail chunk specifically anchors overflow/saturation and special-token behavior (`infinity`).

- **Risks / fragility**
  - High runtime/CPU cost from very long digit strings and very large field widths.
  - Platform/ABI sensitivity: expectations are tied to `ldbl-96`; mismatched `long double` formats will diverge.
  - Locale-sensitive parsing could break if test environment is not forced to C locale.
  - Off-by-one bugs in width/consumed-length accounting are easy to miss without these vectors.

- **Study notes**
  - Compare paired `%5000Lf` vs `%*5000Lf` cases to isolate assignment-count behavior from token-consumption behavior.
  - `+infinity` cases at the end are useful quick checks: successful parse, finite consumed length (`10`), expected canonical output `inf`.
  - Max-finite cases (`p16383`) are key for distinguishing overflow-to-inf vs correctly representable boundary values.
