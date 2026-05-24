## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (partial)

### Purpose
This chunk is an auto-generated expected-results dataset for `lgamma` tests in glibc/libm. It records reference outputs across floating-point formats, rounding modes, and edge-case inputs.

### Important symbols / data conventions
- Test record pattern:  
  `= lgamma <rounding> <type> <input> : <expected_output> <sign> : <status flags>`
- `<sign>` appears to be `signgam` (`1` or `-1`), especially visible for negative non-integer inputs.
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP types covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status flags include:
  - `inexact-ok`
  - `overflow`
  - `errno-erange` / `errno-erange-ok`
  - expected-failure markers like `xfail:*` and `xfail-rounding:*`.

### Dependencies
- Consumed by glibc libm test harness/parsers that understand this exact line grammar and status vocabulary.
- Coupled to platform FP behavior and toolchain/runtime specifics (notably `ibm128-libgcc` expected failures).

### Integration role
- Serves as golden output for regression/conformance checks of `lgamma`.
- Encodes cross-architecture and cross-rounding correctness, including overflow boundary behavior and tiny/subnormal input handling.

### Risks and fragility
- High brittleness: tiny numeric or rounding shifts can cause diffs.
- Platform-specific `xfail` tags can become stale when compiler/libgcc/runtime behavior changes.
- Many cases rely on exact hex float literals; formatting/parser changes would break comparison.
- This chunk ends mid-record, so conclusions are limited to partial file coverage.

### Study notes
- Strong focus areas in this chunk:
  - Overflow transitions near max representable results for each format.
  - Very small magnitudes (`2^-N`) and sign-dependent `signgam` behavior.
  - Differential behavior under four rounding modes.
  - Architecture-specific long-double behavior (`intel96` vs `m68k96`) and `ibm128` anomalies.
- Repeated cases with nearby inputs suggest boundary hunting around representability and overflow thresholds.
