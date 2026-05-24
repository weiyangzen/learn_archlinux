## `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input` (chunk 1/5)

### Purpose
Test-vector data for glibc `scanf` floating parsing with `long double` (`%Lf`) on the `ldbl-96` ABI.  
This chunk is mostly edge/rounding and special-value coverage, not executable code.

### Important symbols / configuration in this chunk
- Record pattern appears to be colon-delimited:
  `format : input : expected_return : expected_chars_consumed : expected_value`
  (for suppressed assignments, value field is empty).
- Format variants:
  - `%Lf` normal assignment.
  - `%*Lf` assignment suppression.
  - `%1Lf` width-limited parse behavior.
- Special inputs covered:
  - `infinity`, `-infinity`, `+infinity`, `inf`
  - `nan()`, `nan(payload)`, signed NaNs
  - signed zero forms (`-0.0`, `-.0`, `+.0`, etc.)
- Extreme numeric boundaries:
  - very large decimal strings expected to round to max finite (`0x1.fffffffffffffffep16383`)
  - tiny decimal strings near min-normal threshold (`0x1p-16382`)
  - large positive/negative decimal stress cases with and without leading zero.

### Dependencies
- Consumed by glibc scanf-format test harness for `long double` (the `.input` data file is interpreted by test driver code).
- Depends on `ldbl-96` long-double semantics and scanner/strto* rounding behavior in libc.
- Assumes C-locale decimal syntax (`.`).

### Integration role
Acts as architecture-specific oracle data for regression testing parse correctness, return value semantics, consumed-length accounting, and canonicalized result formatting for `%Lf`.

### Risks / fragility
- Highly ABI-specific expected values: unsuitable for non-`ldbl-96` long-double formats.
- Locale sensitivity if harness locale setup regresses.
- Extremely long literals are hard to review/edit and easy to accidentally truncate.
- This chunk ends mid-record, so full-file case coverage/order cannot be concluded from this part alone.

### Study notes
- Read cases in families: `%Lf` then `%*Lf`, then `%1Lf` mirrors.
- Use `expected_chars_consumed` to diagnose scanner stop points.
- `expected_return = -1` cases likely represent input failure/EOF semantics in harness logic.
- Width-1 cases are useful for confirming early termination and non-conversion behavior.
