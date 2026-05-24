## `sources/base-system/glibc/math/auto-libm-test-out-atan2pi` (chunk `00004/00006`)

### Purpose
This chunk is generated reference output for `atan2pi` libm tests (`atan2(y, x)/pi`), not implementation code.  
It records expected results per floating-point format and rounding mode for many edge-case inputs.

### Important symbols / configuration visible in chunk
- Test record pattern:  
  `= atan2pi <rounding> <format> <y> <x> : <expected> : inexact-ok`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats/ABIs covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Scenario labels include extreme-value groups such as:
  - `atan2pi -min_subnorm min_subnorm`
  - `atan2pi min min_subnorm`
  - `atan2pi min -min_subnorm`
  - `atan2pi ... -max`
- Numeric style is hex float (`0x...p...`), including very large exponents (e.g. near `p-16496`, `p+16380`).
- Many entries are tagged `inexact-ok`, indicating expected inexact exceptions are acceptable.

### Dependencies
- Depends on glibc/libm test-generation tooling and platform floating-point definitions.
- Depends on architecture-specific long-double variants (`intel96`, `m68k96`, `ibm128`) and IEEE formats.

### Integration role
- Acts as a golden-output artifact for automated libm regression testing.
- Used by the test harness to verify per-format/per-rounding correctness and corner-case behavior of `atan2pi`.

### Risks / maintenance concerns
- High brittleness to tiny rounding changes: one ULP differences across formats/modes can change many lines.
- Architecture-specific baselines increase divergence risk across toolchains/CPUs.
- Large generated text makes manual review difficult; accidental edits are hard to detect semantically.
- This is a partial chunk; context boundaries (file header/footer, generator metadata) are not visible here.

### Study notes
- This chunk is dominated by subnormal/min/max and sign/quadrant boundary behavior.
- Outputs cluster near expected normalized angles (`~±0.25`, `~±0.5`, `~±0.75`, `~±1.0`) with mode-dependent last-bit differences.
- Cross-format comparison is explicit: same logical case repeated across all supported binary formats and rounding modes.
