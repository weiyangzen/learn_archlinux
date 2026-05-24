## CHUNK Research Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-add` (`chunk-144f4defb0ae-00006-of-00010`)

- **Purpose**
  - This chunk is an auto-generated **expected-results dataset** for floating-point `add` tests in glibc/libm, focused on “narrow add” behavior (adding tiny values to near-1.0 values and sign variants).

- **Observed structure / symbols**
  - Repeating line schema:
    - `= add <rounding-mode> <fp-format>:arg_fmt(...) <lhs> <rhs> : <expected> : <flags>`
  - Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Frequent flag: `inexact`.
  - Scenario markers appear inline, e.g. `add ... min`, `add ... -min`, `add ... min_subnorm`, `add ... -min_subnorm`.

- **Configuration semantics visible in data**
  - `arg_fmt(...)` tuples vary by exponent/precision-like parameters (exact meaning not defined in this chunk), systematically sweeping boundary exponents (`-126`, `-1022`, `-16382`, `-16383`, `-969`, `-149`, `-1074`, etc.).
  - Expected outputs differ by rounding mode and format precision (e.g., `upward` nudges to the next representable value).

- **Dependencies (inferred from content)**
  - Depends on IEEE-754 rounding semantics and exception behavior.
  - Depends on architecture-specific long-double encodings (`intel96`, `m68k96`, `ibm128`) in addition to standard binary FP types.
  - Consumed by glibc math test tooling that parses this text format.

- **Integration role**
  - Serves as regression oracle for libm add behavior across formats/modes, especially around tiny increments/decrements and subnormal edges.
  - Helps catch cross-architecture differences in rounding and inexact signaling.

- **Risks / maintenance concerns**
  - File is very large and repetitive; manual review is error-prone.
  - Parser robustness is critical; this chunk begins/ends mid-token (`ownward...`, trailing `towardze`), so chunked processing must tolerate split lines.
  - Small formatting drift can create noisy failures even when numeric intent is unchanged.

- **Study notes**
  - Read by grouping around scenario headers (`add X min`, `add X -min_subnorm`) rather than per-line.
  - Compare one `(lhs,rhs,arg_fmt)` across all four rounding modes to understand expected directionality.
  - Compare same case across formats to see precision/encoding effects (e.g., larger ULP steps in lower-precision formats).
