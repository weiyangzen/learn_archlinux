## `sources/base-system/glibc/math/auto-libm-test-out-narrow-add` (chunk `chunk-144f4defb0ae-00007-of-00010`)

- **Purpose**
  - This chunk is generated test oracle data for `add` in glibc/libm narrow-format testing.
  - It records expected results for many operand pairs under all IEEE rounding modes, plus expected exception flags (mostly `inexact` in this slice).

- **Important symbols / configuration seen**
  - `arg_fmt(...)`: per-case format metadata (appears to encode radix/sign/exponent-range/precision-style parameters used by the generator/harness).
  - Rounding modes covered explicitly: `downward`, `tonearest`, `towardzero`, `upward`.
  - Target FP formats covered per case: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Scenario markers like:
    - `add -0x1.00000000000008p0 min_subnorm`
    - `add ... -min_subnorm`
    - `add 0x1.0000000000000001p0 min`
    - `add ... -min`
  - Output record pattern is consistent:  
    `= add <rounding> <format>:arg_fmt(...) <x> <y> : <expected> : <flags>`.

- **Dependencies / assumptions**
  - Depends on IEEE-754 semantics, per-arch long-double encodings, and rounding-mode control (`fenv` behavior).
  - Consumed by glibc math test tooling as baseline expected output (not runtime algorithm code).

- **Integration role**
  - Serves as architecture-sensitive golden data to validate that addition respects rounding direction and tiny-operand handling (subnormals/minimum increments) across floating formats.
  - Helps catch regressions in soft-fp/hardware/libm interaction for edge-case rounding.

- **Risks / fragility**
  - **High brittleness to environment/config**: any change in format definitions, long-double ABI, or test generator can invalidate many lines.
  - **Parser sensitivity**: line grammar is dense and repetitive; small format drift can break diff/parsing tooling.
  - **Cross-arch divergence risk**: expected values intentionally differ by format (`intel96` vs `ibm128` etc.); incorrect normalization of these differences can produce false failures.

- **Study notes**
  - Focus first on sign+rounding asymmetry: negative near-1 plus tiny values often flips which directed mode moves to the next representable.
  - Group cases by operand class (`min`, `min_subnorm`, sign of tiny addend) to understand expected monotonic behavior.
  - If building analysis scripts, normalize into columns: `op`, `round`, `fmt`, `arg_fmt`, `x`, `y`, `expected`, `flags`, then diff by rounding mode and format.
