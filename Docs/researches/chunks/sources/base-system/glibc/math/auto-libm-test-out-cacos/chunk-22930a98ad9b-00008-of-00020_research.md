## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-cacos` (bytes `1835008-2097152`)

- **Purpose**
  - This chunk is generated golden-output data for `cacos` (complex arc-cosine) in glibc libm tests. It records expected results per floating format and rounding mode, including exception/errno expectations.

- **Important symbols/configuration observed**
  - Record pattern:  
    `= cacos <rounding> <fp-format> <real-in> <imag-in> : <real-out> <imag-out> : <status>`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status tags include `inexact-ok`, `underflow`, `errno-erange-ok`.
  - Inputs stress branch boundaries and signed-zero behavior: around `±1`, `±0`, tiny/subnormal values (`0x8p-152`, `0xf.8p-1028`, `0x1p-113`, `0x1.fp-16385`), and slightly out-of-domain reals (`1.00000...p+0` with tiny imaginary parts).

- **Dependencies**
  - Depends on glibc libm test harness output format and on target FP ABI behavior (notably long-double variants: x87-style `intel96`, `m68k96`, IBM long double, IEEE quad).
  - Implicitly depends on IEEE-754 rounding semantics and libc errno/exception conventions.

- **Integration role**
  - Acts as a platform-sensitive oracle used by automated libm regression tests to verify `cacos` numerics and floating-point side effects across architectures/rounding modes.

- **Risks**
  - Extremely brittle to tiny last-bit changes in algorithms or FPU behavior.
  - Cross-architecture false deltas are likely if type mapping/ABI assumptions differ.
  - Chunk starts/ends mid-stream (e.g., truncated leading token), so local parsing without full file context can misclassify boundaries.

- **Study notes**
  - Clear symmetry checks are embedded: sign flips for imaginary input and signed zero, behavior near branch cuts at `Re(z)=±1`, and expected real part tending toward `0`, `π/2`, or `π` depending on region.
  - Useful for deriving parser rules and for targeted differential testing of edge-case `cacos` implementations.
