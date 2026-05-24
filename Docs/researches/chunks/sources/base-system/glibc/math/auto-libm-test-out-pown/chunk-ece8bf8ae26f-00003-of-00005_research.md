## `sources/base-system/glibc/math/auto-libm-test-out-pown` (chunk 3/5)

- **Purpose**
  - This chunk is generated expected-output data for `pown` libm tests (power with integer exponent), not implementation code.
  - It encodes reference results across floating formats, rounding modes, and exception/`errno` expectations for extreme inputs.

- **Important symbols / structure in this chunk**
  - Case headers: lines like `pown <base> <exp>` and grouped stress labels like `pown -min ...`.
  - Result records follow a stable schema:
    - `= pown <rounding> <format> <base> <exp> : <expected> : <status flags>`
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status/expectation tags: `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`, `minus_infty`.
  - Platform-specific expected failures: `xfail:ibm128-libgcc`.

- **Dependencies implied by the data**
  - Depends on IEEE-754 behavior and active floating-point rounding mode control.
  - Depends on glibc/libm test harness parser for this textual format.
  - Depends on target ABI/format support (notably 80-bit extended variants and IBM long double behavior).

- **Integration role**
  - Serves as oracle data for regression/conformance checks of `pown`.
  - Validates both numeric result and floating-point side effects (overflow/underflow/inexact + `errno` handling).
  - Cross-format entries help ensure architecture-specific long-double backends stay consistent with expected semantics.

- **Risks / maintenance concerns**
  - Very sensitive to backend/libgcc differences; `ibm128` `xfail` markers indicate known divergence areas.
  - Rounding-mode-specific expected values make this fragile to parser mistakes or accidental normalization.
  - Large generated datasets can hide regressions if reviewers treat them as opaque blobs.
  - Chunk begins/ends mid-stream, so per-case completeness must be validated against adjacent chunks.

- **Study notes**
  - This slice heavily stresses boundary behavior: near-overflow positive powers, underflow with large negative exponents, sign/parity effects for negative bases, and huge exponents (including 64-bit-scale literals).
  - A practical reading strategy is to compare same `(base, exp, format)` across 4 rounding modes to infer tie-breaking and sticky-bit behavior.
  - `plus_infty` vs max-finite outputs cleanly show when each rounding direction saturates to finite max instead of infinity.
