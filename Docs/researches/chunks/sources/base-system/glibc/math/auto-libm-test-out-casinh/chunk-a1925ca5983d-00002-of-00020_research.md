### CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (bytes 262144–524288)

**Purpose**
- This chunk is generated reference output for glibc `libm` tests of complex inverse hyperbolic sine, `casinh`.
- It records expected results per floating-point format and rounding mode, including FP/errno exception expectations.

**Important symbols/configuration seen**
- Function under test: `casinh`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags: `inexact-ok`, `underflow`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
- Record pattern appears as:
  - Case header: `casinh <real> <imag>`
  - Expected line: `= casinh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`

**Dependencies**
- Depends on glibc math test generator/harness (`auto-libm-test` pipeline).
- Depends on platform FP semantics (`fenv` rounding behavior, long double format variants, quad/IBM128 behavior).
- Depends on libgcc/runtime behavior for some `ibm128` paths (explicit `xfail:ibm128-libgcc` markers).

**Integration role**
- Serves as a golden-output artifact used by libm regression tests.
- Encodes cross-architecture expected numerics, exception behavior, and signed-zero handling, enabling deterministic comparison in CI/toolchain validation.

**Risks / caveats**
- Generated numeric baselines are extremely sensitive to rounding, ABI, and libgcc changes; false positives/negatives are possible if toolchain shifts.
- `xfail` lines can hide real regressions if not periodically revalidated.
- Underflow/errno expectations are implementation-sensitive and easy to break during refactors.
- This is a partial chunk (ends mid-record), so complete case grouping/context is not fully visible here.

**Study notes**
- Heavy focus in this slice: tiny/subnormal real or imaginary parts combined with values near branch-sensitive regions (`±1`, `±1.5`), plus signed-zero variants.
- Consistent checks for:
  - signed zero propagation (`±0x0p+0` in outputs),
  - tiny imaginary parts causing `underflow` + `errno-erange-ok`,
  - per-rounding last-bit differences across all formats.
- Good quick sanity anchors in this chunk:
  - around `(0.5, ±1.0)`, `(1.0, ±0.5)`, `(1.0, ±0.25)`,
  - around tiny imag/real (`0x1.fp-10`, `0x1.fp-30`, `0x1.fp-100`, `0x1.fp-129`, `0x1.fp-1000`),
  - `ibm128` special-case `xfail` behavior for extreme-underflow cases.
