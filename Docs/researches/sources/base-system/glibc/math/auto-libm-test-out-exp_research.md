# Research: sources/base-system/glibc/math/auto-libm-test-out-exp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-exp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-exp/chunk-71ced840acdb-00001-of-00002_research.md` |
| 2 | 262144-434047 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-exp/chunk-71ced840acdb-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-71ced840acdb-00001-of-00002`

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

### Chunk 2: `chunk-71ced840acdb-00002-of-00002`

### `sources/base-system/glibc/math/auto-libm-test-out-exp` (chunk `00002/00002`)

**Purpose**
- Auto-generated expected-results dataset for `exp` in glibc/libm tests.
- This chunk is dominated by boundary/rounding conformance cases, especially overflow and underflow edges.

**Important symbols / configuration encoded in lines**
- Record shape: `= exp <rounding> <fp-format> <input> : <expected> : <status-flags>`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers repeatedly used:
  - `inexact-ok`
  - `overflow` / `underflow`
  - `errno-erange` and `errno-erange-ok`
  - `plus_infty`
  - `xfail:ibm128-libgcc` (known expected failures for IBM long double/libgcc path)

**What this chunk specifically stresses**
- Positive overflow boundaries around inputs like `0x2.c5c85fdf...p+12`, with rounding-mode-dependent finite-max vs `plus_infty`.
- Negative extreme inputs around `-0x2.c5b2319c...p+12` and `-0x2.c5bd48...p+12`, validating underflow to zero/subnormal minima and errno behavior.
- Tiny-magnitude arguments (`min`, `-min`, `min_subnorm`, `-min_subnorm`) checking that `exp(x)` rounds to `1` or nearest representable adjacent value by mode.
- Hard-to-round near-threshold decimal/hex literals with 1-ulp neighbor probes (e.g., `...600f`, `...600fca`, `...600fcc`, `...601p+12`).

**Dependencies / integration role**
- Depends on libm test harness infrastructure that parses these expectation lines and executes `exp` under controlled rounding modes and FP types.
- Serves as architecture/ABI-specific oracle data in regression testing, especially for long double variants and errno/exception semantics.

**Risks / maintenance concerns**
- `xfail:ibm128-libgcc` can hide real regressions if not periodically revalidated.
- Large repeated blocks increase risk of unnoticed generator or sync issues.
- Semantics of `errno-erange` vs `errno-erange-ok` are subtle; parser/tooling mistakes here would produce false pass/fail outcomes.
- Chunk starts mid-token (`ward intel96...`), confirming this is partial context and should not be treated as independently complete.

**Study notes**
- Prioritize reading boundary clusters as transition tests (finite max ↔ infinity, subnormal ↔ zero) rather than isolated values.
- Compare same input across rounding modes first, then across FP formats; that reveals intended tie-breaking and range-limit behavior fastest.
- Treat `intel96` vs `m68k96` differences as expected format/rounding representation effects, not immediate bugs.
