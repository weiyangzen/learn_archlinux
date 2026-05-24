### Chunk Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-add` (bytes `1048576-1310720`)

**Purpose**
- This chunk is generated oracle/output data for `add` tests in glibc/libm “narrow” floating-point scenarios.
- It records expected results per rounding mode and floating format, not implementation code.

**Important symbols / configuration seen**
- Repeated record shape:  
  `= add <rounding-mode> <format>:arg_fmt(...) <lhs> <rhs> : <expected> : inexact`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Scenario markers include boundary-value labels like:
  - `add ... min`
  - `add ... min_subnorm`
  - and signed variants (`-min`, `-min_subnorm`).
- `arg_fmt(...)` tuples vary (e.g. `(...,-126,24)`, `(...,-1074,1)`, `(...,-16494,25)`), indicating parameterized edge-case classes.

**Dependencies / coupling**
- Depends on a parser/runner in the libm test harness that interprets this textual schema.
- Coupled to target FP ABI families (notably long-double variants `intel96`, `m68k96`, `ibm128`) and IEEE rounding semantics.

**Integration role**
- Acts as expected-reference data for regression testing `add` behavior across precisions and architectures.
- Validates ULP-direction behavior when adding tiny magnitudes to values near `±1` and near minimum normal/subnormal scales.
- Confirms exception behavior (`inexact` appears consistently in this slice).

**Risks / maintenance concerns**
- Highly verbose generated data: easy to introduce accidental diff noise.
- Architecture-specific formats mean platform-dependent expectation drift is a risk.
- Mis-parsing one token (mode/format/hex literal) can invalidate large portions of tests.
- This chunk only shows `inexact`; any broader exception coverage is not visible here.

**Study notes**
- Dominant pattern: tiny addends often do not change the rounded result except in direction-sensitive modes (`upward`/`downward`) and sign-dependent cases.
- Negative-value cases mirror positive ones with expected directional inversions.
- This is a mid-file slice; generator metadata/header logic is outside the provided chunk.
