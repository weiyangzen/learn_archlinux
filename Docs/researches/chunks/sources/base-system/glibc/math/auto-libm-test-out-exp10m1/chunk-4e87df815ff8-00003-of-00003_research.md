## `sources/base-system/glibc/math/auto-libm-test-out-exp10m1` (chunk `4e87df815ff8-00003-of-00003`)

### Purpose
This chunk is machine-generated reference data for `exp10m1` (`10^x - 1`) correctness testing.  
It records expected results for many floating-point formats under all rounding modes, plus allowed FP exception behavior.

### Important symbols / configuration in this chunk
- Record pattern:  
  `= exp10m1 <rounding-mode> <fp-format> <input> : <expected-output> : <exception-tag>`
- Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats present: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Exception tag is consistently `inexact-ok` in this excerpt.
- Inputs are hex floats near `0xb.2eca...p-4`; outputs cluster near `0x3.ffdcc...p+0`, with 1-ULP-scale differences by mode/format.

### Dependencies
- Depends on IEEE-754 style rounding semantics and hex-float literal parsing.
- Depends on platform-specific long-double encodings (`intel96`, `m68k96`, `ibm128`) being modeled by the test framework.
- Depends on glibc/libm test harness logic that compares computed vs expected per mode/type.

### Integration role
This file acts as golden output for automated libm regression/accuracy tests.  
The harness uses entries like these to validate `exp10m1` bit-level behavior across architectures and rounding modes.

### Risks / fragility
- Architecture variance risk: extended formats (`intel96`, `m68k96`, `ibm128`) can diverge if toolchain/runtime handling differs.
- Rounding-mode control risk: incorrect runtime mode setup would produce systematic mismatches.
- Very tight boundary cases (adjacent hex inputs) are sensitive to implementation changes and can expose off-by-1-ULP regressions.
- `inexact-ok` focus means this excerpt is not checking broader exception diversity here.

### Study notes
- This chunk appears to stress rounding boundaries: tiny input perturbations produce last-bit output changes.
- `upward` lines frequently differ from `downward/towardzero` in the final hex digit, as expected.
- Good place to study cross-format consistency and where precision width changes observable rounding outcomes.
