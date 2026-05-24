### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00003-of-00020)

**Purpose**
- This chunk is generated expected-output data for `casinh` (complex inverse hyperbolic sine) tests in glibc `libm`.
- It encodes per-case reference results across rounding modes and floating-point formats, including expected exception/errno behavior.

**Important symbols / configuration visible in this chunk**
- Test record pattern:
  - `= casinh <rounding> <format> <real_in> <imag_in> : <real_out> <imag_out> : <status...>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers: `inexact-ok`, `underflow`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
- Inputs heavily target branch/edge zones:
  - real/imag near `±1`, signed zeros, subnormals (`0x4p-1076`, `0x8p-152`, etc.), and ultra-small magnitudes (`p-10000`, `p-16388`).

**Dependencies**
- Depends on IEEE-754 mode control and multi-format libm implementations.
- Depends on platform-specific long-double behavior (`intel96`, `m68k96`, `ibm128`) and libgcc behavior for IBM 128-bit paths.
- Consumed by glibc math test harness that compares runtime outputs against this oracle text.

**Integration role**
- Acts as golden-output baseline for regression testing `casinh` numerical correctness and exception semantics.
- Validates consistency across architectures/ABIs and rounding modes, not just nominal value accuracy.

**Risks / hotspots**
- Branch-cut-sensitive points around imaginary parts near `±1` and signed-zero handling can regress subtly.
- Underflow + errno expectations vary by type/ABI; `ibm128` has known expected failures (`xfail:ibm128-libgcc`), so test interpretation must preserve these annotations.
- Any formatting/parser drift in this auto-output format can break harness consumption.

**Study notes**
- Read this as an oracle table, not algorithm source.
- Focus on patterns:
  - Imaginary component near `±π/2` (`0x1.921fb...`) around `±1` inputs.
  - Directional last-bit changes across rounding modes.
  - Where underflow is expected to still carry `inexact-ok` and sometimes `errno-erange-ok`.
- For root-cause debugging, pair this file with:
  - casinh implementation source,
  - auto-test generator scripts,
  - test harness parser/driver for these `auto-libm-test-out-*` files.
