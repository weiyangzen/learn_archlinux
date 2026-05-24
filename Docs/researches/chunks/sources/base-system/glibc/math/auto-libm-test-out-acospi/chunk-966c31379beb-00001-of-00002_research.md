## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-acospi` (partial, chunk 1/2)

### Purpose
This is generated **test oracle/output data** for glibc `libm` testing of `acospi(x)` (`acos(x)/pi`).  
It records expected results across rounding modes and floating-point formats, not executable logic.

### Important symbols / configuration visible
- Function under test: `acospi`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Case labels include canonical and boundary inputs: `0`, `-0`, `1`, `-1`, `±0.5`, near-`±1`, tiny powers (`0x1p-...`), `min`, `min_subnorm`, and negatives.
- Record shape is consistent:
  - `= acospi <rounding> <format> <input> : <expected-hex-float> : inexact-ok`

### Dependencies
- glibc/libm test harness and its auto-generated expected-output pipeline.
- IEEE-754 behavior (rounding mode control, format-specific precision/ULP behavior).
- Platform-specific long-double encodings (`intel96`, `m68k96`, `ibm128`, `binary128`).

### Integration role
- Serves as a **golden baseline** for regression tests of `acospi`.
- Validates cross-format/cross-rounding correctness and expected exception tolerance (`inexact-ok`).
- Helps catch numeric drift from algorithm/compiler/target changes.

### Risks
- Large generated data is hard to review manually; subtle diffs can be missed.
- Baseline is sensitive to FP environment/toolchain/platform representation details.
- `inexact-ok` tolerates inexact status, so strict flag regressions may be less visible unless separately checked.
- This chunk is incomplete (ends mid-record), so conclusions must be limited to observed portion.

### Study notes
- Observed mathematical anchors are correct in this chunk:
  - `acospi(1) = 0`, `acospi(-1) = 1`, `acospi(±0) ≈ 0.5`.
- Near zero:
  - positive tiny inputs produce values just below `0.5`;
  - negative tiny inputs produce values just above `0.5`;
  - rounding-mode-dependent last-bit movement is explicit.
- Near `+1`/`-1`:
  - outputs transition to tiny values near `0` (for `+1`) and near `1` (for `-1`) with format-specific granularity.
- The dataset is highly systematic and likely machine-generated from a common test template.
