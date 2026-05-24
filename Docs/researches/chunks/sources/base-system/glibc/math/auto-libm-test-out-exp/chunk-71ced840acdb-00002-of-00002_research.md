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
