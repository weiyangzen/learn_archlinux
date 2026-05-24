## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-clog` (bytes 3145728–3407872)

### Purpose
This chunk is generated numeric reference output for `clog` (complex natural log) tests in glibc’s libm test corpus.  
It enumerates expected results across rounding modes and floating-point formats.

### Important symbols / structure
- Primary record form:
  - `= clog <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : inexact-ok`
- Rounding modes seen:
  - `downward`, `tonearest`, `towardzero`, `upward`
- FP formats seen:
  - `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status field:
  - `inexact-ok` dominates this chunk, indicating inexact results are expected/accepted.
- Occasional header-like lines:
  - `clog <hex> <hex>` appears to start a new input block/case family.

### Dependencies
- Depends on glibc/libm test harness parsing this exact textual schema.
- Depends on IEEE-754 rounding-mode control and per-architecture FP format behavior.
- Coupled to complex math implementation behavior (`clog`) and platform long-double ABI variants.

### Integration role
- Acts as oracle data for automated libm regression/accuracy testing.
- Provides cross-format, cross-rounding expected outputs used to validate correctness and rounding-direction behavior on different targets.

### Risks
- High brittleness: tiny ULP-level changes can invalidate many lines.
- Architecture-specific formats (`intel96`, `m68k96`, `ibm128`) can diverge subtly and create false positives if environment/config is mismatched.
- Generated bulk data is hard to review manually; anomalies can be buried.
- Chunk is partial (mid-file), so local interpretation may miss surrounding case metadata.

### Study notes
- Read this file as blocks: one `clog <...>` header followed by a matrix of rounding-mode × format expectations.
- Focus on near-boundary tests where outputs differ by last hex digit across rounding modes (good indicators of correctly directed rounding).
- Very small outputs (e.g., deep negative exponents like `p-208`/`p-212`) indicate cancellation/near-equality stress cases.
- For auditing, verify monotonic rounding behavior per format within each case before comparing across formats.
