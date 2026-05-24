### CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00008-of-00020)

**Purpose**
- This chunk is generated expected-output data for `casinh` (complex inverse hyperbolic sine) tests, not implementation code.
- It records reference results across floating-point formats, rounding modes, and exception/errno expectations.

**Important symbols / structure observed**
- Repeated record form:  
  `= casinh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status-flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers include: `inexact-ok`, `underflow`, `errno-erange-ok`.

**Key numeric/configuration coverage in this chunk**
- Dense focus near branch-sensitive points:
  - Real parts near `±1` (`0x1p+0`, `0x1.000002p+0`, `0x1.0000000000001p+0`, etc.).
  - Imaginary parts at `±0`, tiny subnormals (`0x8p-152`, `0xf.8p-1028`, `0x1p-113`).
  - Purely imaginary inputs near `±1i` with outputs near `±pi/2` in imaginary component.
- Explicit signed-zero behavior is tested (`0.0` vs `-0.0`) in both input and output components.
- Architecture/format-specific exception behavior appears, especially `ibm128` showing expected `underflow errno-erange-ok` in cases where others only show `inexact-ok`.

**Dependencies / integration role**
- Depends on glibc/libm test generation conventions and per-format math ABI behavior.
- Serves as oracle data for automated libm regression tests; test harness likely compares runtime results/flags against these exact entries.

**Risks / maintenance concerns**
- Extremely brittle to parser or formatting changes (textual golden-file style).
- Cross-architecture divergence is intentional; naive normalization could break valid expectations.
- Errno/underflow semantics differ by format/platform; easy source of false regressions if environment assumptions change.
- High density around branch cuts means tiny numeric drift can cause many diffs.

**Study notes**
- Treat this as conformance data, not algorithm insight.
- When debugging failures, first classify by:
  1. rounding mode,
  2. FP format,
  3. signed-zero path,
  4. exception/errno expectations.
- Special attention points in this chunk: near `|z|` around `1` on imaginary axis, and tiny imaginary perturbations around zero.
