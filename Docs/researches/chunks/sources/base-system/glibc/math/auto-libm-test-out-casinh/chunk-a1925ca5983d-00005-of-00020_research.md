## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00005-of-00020)

### Purpose
This chunk is generated expectation data for `casinh` complex-math tests in glibc’s libm test corpus. It records exact per-case outputs (hex floats) plus expected floating-point exception behavior.

### Important symbols / configuration observed
- Function under test: `casinh`.
- Test dimensions encoded in each line:
  - Rounding mode: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP ABI/format: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Complex input/output as hex real+imag pairs.
  - Status markers: `inexact-ok`, `underflow`, `errno-erange-ok`.
- Strong focus on boundary/conditioning cases:
  - Real parts near `±1` and nearby representable neighbors (`0x1.0000000000001p+0`, `0x1.000002p+0`).
  - Imaginary parts at `±0`, tiny subnormals, and extreme tiny exponents (`0x8p-152`, `0x4p-1076`, `0xf.8p-16388`).
  - Signed-zero preservation (`0x0p+0` vs `-0x0p+0`) and sign symmetry checks.
  - Near-branch behavior with imaginary outputs around `±0x1.921fb...p+0` (near `±π/2`).

### Dependencies and integration role
- Depends on the libm auto-test harness parser that consumes this exact textual format.
- Integrates as architecture-sensitive oracle data: validates that `casinh` implementation and FP environment handling match expected rounding/exception semantics across supported long-double formats.

### Risks / fragility
- Extremely brittle to formatting and least-significant-bit differences; tiny toolchain/FPU changes can cause widespread diffs.
- Cross-architecture variance is intentional here; treating one format’s output as universal would create false failures.
- Exception expectations (`underflow`, `errno-erange-ok`) are coupled to libc/FP-mode behavior and can regress subtly.

### Study notes
- Read this file as a conformance matrix, not algorithm code.
- For debugging failures, compare by tuple: `(rounding mode, format, input pair)` before comparing value bits.
- The repeated sign/near-zero permutations indicate this dataset is heavily exercising branch-cut and signed-zero semantics for complex inverse hyperbolic sine.
