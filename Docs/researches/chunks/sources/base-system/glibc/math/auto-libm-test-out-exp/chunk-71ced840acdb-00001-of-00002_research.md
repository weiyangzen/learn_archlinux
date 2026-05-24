## `sources/base-system/glibc/math/auto-libm-test-out-exp` (chunk `00001/00002`)

### Purpose
This chunk is an auto-generated expected-results corpus for `exp` in glibc/libm tests.  
It enumerates reference outputs across rounding modes, floating formats, and edge-case inputs.

### Important symbols / configuration in the data
- Operation tag: `exp <input>`
- Per-case expectation lines: `= exp <rounding> <type> <input> : <expected> : <flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Special values and status tags:
  - Results: `plus_infty`, `0x0p+0`, subnormals, max-finite encodings
  - Flags/conditions: `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`
  - Expected-failure annotations: `xfail:ibm128-libgcc`, `xfail-rounding:ibm128-libgcc`

### Dependencies and integration role
- Depends on a test harness/parser that understands this exact textual schema.
- Integrates with libm validation by acting as the numeric oracle for `exp` under different IEEE-754 rounding modes and ABI-specific long-double/quad formats.
- Encodes platform/toolchain variance explicitly (notably IBM 128-bit + libgcc behavior) through `xfail*` markers.

### Risks / maintenance concerns
- Highly brittle to formatting/schema changes; parser compatibility is critical.
- Large amount of arch/toolchain-specific expectations increases churn and review difficulty.
- `xfail` blocks can hide real regressions if not periodically revalidated.
- Boundary-heavy data means small implementation/rounding changes can trigger wide diffs.
- This is only chunk 1/2, so full coverage/context (including file trailer/metadata) is incomplete here.

### Study notes
- Strong focus on threshold behavior:
  - Overflow frontiers (e.g., around ~`709.x` for `binary64`)
  - Underflow/subnormal frontiers (very negative inputs near denormal cutoffs)
- Includes precision-sensitive “just below/just above” pairs to confirm rounding-direction correctness.
- Tiny-magnitude inputs (`2^-n`, signed zero-adjacent values) verify first-order expansion behavior (`exp(x) ≈ 1+x`) under each mode.
- Repeated `ibm128-libgcc` `xfail` patterns indicate known unresolved rounding/exception mismatches across multiple nearby boundary points.
