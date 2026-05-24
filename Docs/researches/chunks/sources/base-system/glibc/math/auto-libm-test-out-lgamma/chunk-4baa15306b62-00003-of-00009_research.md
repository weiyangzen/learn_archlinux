## `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (chunk `4baa15306b62-00003-of-00009`)

- **Purpose**
  - This chunk is auto-generated reference data for `lgamma`, not implementation code.
  - It records expected outputs for many inputs under multiple FP formats and rounding modes, including expected inexact behavior.

- **Important symbols / structure**
  - Repeated record shape:  
    `= lgamma <rounding> <format> <input> : <result> <sign> : inexact-ok`
  - Key fields visible here:
    - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
    - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
    - `<sign>` is `±1` (gamma sign tracking paired with `lgamma`)
    - Hex-float literals for inputs/results (high-precision, architecture-specific)
    - Status marker `inexact-ok`

- **What this chunk specifically covers**
  - Dense sweep of negative non-integer arguments (roughly `-23` to `-60` range in quarter steps).
  - Pole-neighborhood stress cases near `-1`, `-2`, `-3` with epsilon offsets in several precisions (`...ffff`, `...0001` style inputs).
  - Frequent last-bit differences across rounding modes/formats, as expected.

- **Dependencies / integration role**
  - Depends on libm test harness conventions (rounding-mode control + per-format execution).
  - Acts as golden-output input for regression checks of glibc `lgamma` across platforms/ABIs.
  - Encodes cross-architecture expected behavior, especially extended/quad formats.

- **Risks / maintenance concerns**
  - Extremely brittle to tiny numerical drift (ULP-level changes can fail tests).
  - Near-pole cases are highly sensitive; any algorithm/constant change may cause broad diffs.
  - Format-specific baselines (`intel96`, `ibm128`, etc.) increase porting and CI complexity.
  - This chunk is truncated at the end, so local interpretation must avoid assuming continuity.

- **Study notes**
  - Treat as **oracle data**, not readable logic.
  - When reviewing failures, first classify by: rounding mode, format, and pole proximity.
  - Expect many “false-alarm-looking” diffs that are actually rounding-direction effects.
