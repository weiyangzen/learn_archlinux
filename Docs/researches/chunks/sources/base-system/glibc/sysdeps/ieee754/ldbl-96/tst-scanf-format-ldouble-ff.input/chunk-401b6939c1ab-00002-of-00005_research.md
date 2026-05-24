## Chunk Research Notes: `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-ff.input` (chunk `00002/00005`)

- **Purpose**
  - Data-driven test vectors for `scanf`-family parsing of `long double` in the `ldbl-96` ABI path.
  - This chunk stresses extreme decimal lengths, signed zero forms, `INFINITY`, `NAN(...)`, optional sign prefixes, and width-limited formats (`%1LF`, `%2LF`, `%3LF`) plus assignment suppression (`%*...`).

- **Important symbols / structure**
  - Repeating record shape appears as: `format : input : expected-fields...` (exact column meaning is inferred from pattern only).
  - Format tokens seen heavily:
    - `%1LF`, `%2LF`, `%3LF` (field width before `L` length and `F` conversion)
    - `%*1LF`, `%*2LF`, `%*3LF` (assignment suppression)
  - Expected outputs include canonical forms like `0x0`, `-0x0`, `inf`, `nan`, and many large hex-float values (`0x1...p...`), indicating exact-result checking.
  - Uses many syntactic variants: `.0`, `0.0`, `+0.0`, `-0.0`, `-NAN()`, `NAN(09A_Zaz)`, `+INFINITY`, etc.

- **Dependencies / coupling**
  - Coupled to glibc `scanf` floating parser behavior and long-double conversion/rounding on IEEE754 extended precision (`ldbl-96`).
  - Likely consumed by a companion test driver (not shown in chunk) that parses each colon-delimited line and validates return count / value / end position.

- **Integration role**
  - Acts as a regression corpus for edge-case numeric text parsing, especially:
    - overflow/underflow boundaries
    - sign preservation for zero
    - NaN/Inf token acceptance rules
    - field-width truncation behavior
    - interaction of assignment suppression with match count

- **Risks / fragility**
  - Very large literals and dense records are hard to audit manually; small transcription errors are difficult to spot.
  - Behavior can be sensitive to exact parser rules and locale assumptions (decimal point appears fixed as `.`).
  - Partial-chunk view ends mid-record (`%*3LF:+1189...`), so local consistency cannot be fully verified here.

- **Study notes**
  - To understand semantics, inspect the beginning of file for column definitions and the associated `tst-scanf-format-ldouble-ff*` test driver.
  - Pay special attention to how expected “return/match count” differs between `%LF` and `%*LF`, and to cases where forms like `+.0` are accepted/rejected by width.
