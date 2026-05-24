## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-casin` (bytes 2359296–2621440)

### Purpose
This chunk is generated **test output data** for `casin` (complex arc-sine) in glibc’s libm test suite, not implementation code.  
It records expected/accepted results for many edge and near-edge inputs across rounding modes and floating-point formats.

### Important symbols / configuration visible
- Function under test token: `casin`.
- Per-case header form: `casin <real> <imag>`.
- Result rows use:
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status tags: `inexact-ok`, and in underflow cases `underflow errno-erange-ok`.
- Numeric literals are hex floats (e.g. `0x1.000002p+0`, `-0x8p-152`) to pin exact bit-level expectations.

### Dependencies
- Depends on glibc/libm auto-test harness conventions (line grammar and status tags).
- Depends on platform-specific long-double representations (`intel96`, `m68k96`, `ibm128`) and IEEE rounding behavior.
- Implicitly depends on `fenv`/rounding-mode handling and errno/exception policy used by the test framework.

### Integration role
- Acts as a **reference oracle/output baseline** for regression testing `casin`.
- Verifies consistency of results across architectures and rounding modes, especially near branch cuts and boundary values.
- Supports CI/port validation when libm internals, compiler, or target ABI behavior changes.

### Risks / fragility
- Highly sensitive to last-bit rounding differences; benign toolchain/CPU changes can cause noisy diffs.
- Large generated files are hard to review manually and easy to misinterpret as source logic.
- Cross-format divergence is expected in ulp-level details; incorrect normalization/comparison rules can produce false failures.
- Boundary-heavy cases (`±1`, tiny imaginary parts, signed zero, subnormals) are easy spots for regressions.

### Study notes
- This slice heavily targets:
  - Inputs near `Re(z)=±1` with tiny `Im(z)` perturbations.
  - Signed-zero combinations (`0.0`, `-0.0`) to validate sign propagation.
  - Small/subnormal real or imaginary parts causing `underflow` + `errno-erange-ok`.
  - Symmetry checks across sign flips (`z`, `-z`, conjugate-like variants).
- The repeated pattern across all rounding modes/formats is the key structure to understand before comparing failures.
