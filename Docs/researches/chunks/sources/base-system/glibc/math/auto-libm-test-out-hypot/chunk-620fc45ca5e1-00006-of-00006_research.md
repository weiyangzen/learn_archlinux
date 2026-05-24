## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-hypot` (chunk `00006/00006`)

### Purpose
This chunk is generated expectation data for `hypot` in glibc/libm tests. It encodes expected outputs and floating-point exception behavior across many input edge cases, precisions, and rounding modes.

### Important symbols / configuration in this chunk
- Case headers like `hypot min_subnorm min_subnorm`, `hypot 0x1.fp1023 0x1.fp1023`, etc. define scenario groups.
- Per-test lines follow a structured form:
  - `= hypot <rounding> <format> <x> <y> : <expected> : <flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/expectation tags include:
  - `inexact-ok`, `underflow(-ok)`, `overflow`, `errno-erange(-ok)`, `plus_infty`
  - `xfail:ibm128-libgcc`, `xfail-rounding:ibm128-libgcc` (known expected failures).

### Dependencies and integration role
- Depends on glibc math test harness/parsers that consume this textual oracle format.
- Encodes architecture/ABI-sensitive behavior (notably `ibm128`, `intel96`, `m68k96`), so it is part of cross-target regression validation.
- This tail chunk focuses heavily on extreme exponent/subnormal boundaries and overflow transitions, plus rounding-direction sensitivity.

### Risks surfaced by this chunk
- High fragility: tiny rounding/exception changes can invalidate many lines.
- Platform-specific divergence risk is explicit (`xfail:*`), especially for `ibm128` + libgcc rounding/overflow behavior.
- Manual edits are risky; file appears machine-generated and consistency depends on generator + harness semantics.
- Mixed `underflow` vs `underflow-ok`/`errno-erange-ok` expectations can mask regressions if interpretation rules are misunderstood.

### Study notes
- The dataset systematically tests:
  - magnitude-dominance (`hypot(huge, tiny) ≈ huge`)
  - subnormal/minimum interactions
  - overflow boundaries (`plus_infty` vs max finite under directed rounding)
  - operand-order symmetry and sign insensitivity (`hypot(-a,b)` variants).
- When reviewing regressions, first bucket failures by `format + rounding mode + flag type` rather than by raw numeric literal; that matches how expectations are structured here.
