### `tst-scanf-format-ldouble-ff.input` (chunk `00004/00005`)

- **Purpose (inferred):** Data vectors for glibc `scanf` long-double parsing tests on `ldbl-128` targets, stressing `%LF` conversion correctness with extreme decimal strings, width limits, sign handling, `inf`/`nan`, overflow, and near-zero behavior.
- **Key symbols/configuration seen:**
  - Format variants: `%3LF`, `%5000LF`, `%*3LF`, `%*5000LF`.
  - Width + assignment suppression are heavily exercised (`*` cases consume input but should not assign).
  - Special spellings: `INFINITY`, `+INFINITY`, `-INFINITY`, `NAN()`, `NAN(09A_Zaz)`, signed NaN forms.
  - Expected canonical outputs include hex-float-style long-double strings like `0x1.ffffffff...p16383`, `-0x0`, `0x1p-16382`, and textual `inf`/`nan(...)`.
- **Record structure (inferred from patterns):** `format : input : expected_assign_count : expected_chars_consumed : expected_value` (value often omitted for suppressed assignments or failed conversions).
- **Dependencies/integration role:** This input chunk is consumed by a companion test harness (likely in the same glibc test family) that runs `scanf` and compares return count, consumed length, and parsed long-double value for IEEE-754 binary128 (`sysdeps/ieee754/ldbl-128`).
- **Risks/fragility:**
  - Very long numeric literals and large field widths can be expensive and sensitive to parser edge bugs.
  - Assumes exact `long double` model and canonicalization rules for `ldbl-128`; non-matching ABIs would diverge.
  - NaN payload/sign acceptance and zero-sign expectations (`-0x0`) are implementation-sensitive.
  - Locale-sensitive decimal parsing could affect behavior if harness does not force `C` locale.
- **Study notes:**
  - This chunk is dominated by boundary regressions: max finite vs overflow-to-inf, tiny positive/negative values near minimum normal/subnormal, and sign-preserving zero parsing.
  - `*`-suppressed lines are useful for separating tokenization/consumption behavior from assignment/value behavior.

