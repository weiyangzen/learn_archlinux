### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk-22930a98ad9b-00009-of-00020)

**Purpose**
- Generated oracle/output data for `libm` complex arccos (`cacos`) conformance tests.
- Captures expected results across rounding modes, FP formats, and edge-domain inputs near branch points (`Re(z)≈±1`, tiny signed imaginary parts).

**Important symbols/configuration seen**
- Function under test: `cacos`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers: `inexact-ok`, plus cases with `underflow` and `errno-erange-ok`.
- Inputs emphasize:
  - signed zero imag parts (`0x0p+0`, `-0x0p+0`),
  - subnormals/tiny values (`0x8p-152`, `0x4p-1076`, `0xf.8p-16388` and signed variants),
  - real parts at/near critical values (`±1`, `±1.000002`, `±1.0000000000001`, etc.).

**Dependencies / integration role**
- This is not algorithm code; it is test baseline data consumed by glibc’s libm test harness.
- Integrates with architecture-specific floating-point behavior checks (notably long-double variants and alternate 128-bit formats).

**Risks / fragility**
- Highly sensitive to FP environment details (rounding mode, format, errno/exception policy).
- Cross-platform drift risk: `intel96`/`m68k96`/`ibm128` expectations can diverge with toolchain or ABI changes.
- Branch-cut/sign-of-zero behavior is easy to regress silently without these exhaustive cases.

**Study notes**
- Strong focus on boundary behavior:
  - Near `Re(z)=1`: real part tends to `0`, imaginary part tracks signed tiny terms.
  - Near `Re(z)=-1`: real part tends to `π`, with corresponding signed tiny imaginary parts.
  - Around interior boundary values, many outputs cluster near `π/2` with tiny signed imaginary components.
- Repeated +0/-0 imag variants confirm correct branch-side selection for complex logarithm/square-root internals.
- Underflow-tagged rows mainly occur when expected real component is extremely tiny in out-of-domain-adjacent cases (`|Re(z)|>1` with minuscule imaginary part).
