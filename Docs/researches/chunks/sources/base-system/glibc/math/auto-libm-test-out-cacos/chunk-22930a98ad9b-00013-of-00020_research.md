## `sources/base-system/glibc/math/auto-libm-test-out-cacos` (CHUNK `chunk-22930a98ad9b-00013-of-00020`)

- **Purpose**
  - Generated expected-output dataset for glibc `libm` complex arccos tests (`cacos`), used to validate correctly rounded results, exception behavior, and errno behavior across FP formats and rounding modes.

- **Important symbols / structure**
  - Case header lines like `cacos <real> <imag>`.
  - Result lines follow a stable schema:  
    `= cacos <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status...>`.
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats covered repeatedly: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status tags observed: `inexact-ok`, `underflow`, `errno-erange-ok`.

- **What this chunk emphasizes**
  - Dense coverage of tiny/subnormal and signed-zero inputs (`±0x0p+0`, `±0x8p-152`, `±0xf.8p-1028`, `0x4p-1076`, etc.).
  - Boundary-near-`±1` behavior (`0x0.ffffffffffffffffp0`, `-0x0.ffffffffffffffffp0`) and tiny imaginary perturbations (`±0x1p-63`).
  - Sign-sensitive imaginary output checks (including preservation/flip around `±0` imaginary parts).
  - Cross-format ULP-level differences in least-significant hex digits by rounding mode.

- **Dependencies / configuration context (implied by content)**
  - Depends on glibc libm test generator + runner, IEEE-754 rounding-mode control, and per-target FP ABI (notably distinct long-double encodings: x87/m68k/IBM128/IEEE128).
  - Depends on errno/exception policy in test harness (`ERANGE` expected on some underflow paths for some formats).

- **Integration role**
  - Acts as oracle data consumed by automated libm regression tests; catches numerical regressions in `cacos` implementations across architectures/toolchains.
  - Provides architecture-format-specific acceptance criteria rather than a single universal numeric answer.

- **Risks / maintenance concerns**
  - High brittleness: tiny backend/compiler/FPU behavior shifts can trigger many diffs.
  - Mixed underflow+errno expectations vary by format; easy to break when changing exception handling.
  - File is extremely repetitive and large; manual edits are error-prone and likely incorrect.
  - Chunk ends mid-record, so interpretation must avoid assuming case completeness.

- **Study notes**
  - Treat this as generated artifact, not hand-authored logic.
  - For debugging failures, first group by `<format, rounding mode, status tags>`, then inspect ULP/sign deltas.
  - Prioritize patterns near branch points (`±0`, near `±1`, subnormal imaginary parts), since this chunk concentrates there.
