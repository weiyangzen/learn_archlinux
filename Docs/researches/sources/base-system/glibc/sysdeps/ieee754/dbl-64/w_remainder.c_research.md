# Research: sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_remainder.c

Source group: `group-002734-464b54793663`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_llogb.c`
- **Purpose**: Builds the `llogb` wrapper variant by reusing `w_ilogb.c` with a compile-time switch.
- **Important symbols/config**: `#define DEF_AS_LLOGB` controls symbol/entry behavior inside included `w_ilogb.c`.
- **Dependencies**: Direct textual include of `w_ilogb.c`; behavior depends on macro-driven paths in that file.
- **Integration role**: Sysdeps-level specialization to avoid duplicating wrapper logic for `ilogb`/`llogb`.
- **Risks**: Include-and-macro coupling is brittle; changes in `w_ilogb.c` can silently alter `llogb` behavior.
- **Study notes**: Read `w_ilogb.c` next to understand exported symbol names, errno/fenv handling, and edge-case mapping.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_log.c`
- **Purpose**: Stub marker (`/* Not needed. */`) indicating no dbl-64-specific wrapper file is required here.
- **Important symbols/config**: None.
- **Dependencies**: Relies on another implementation selected by glibc sysdeps resolution.
- **Integration role**: Prevents duplicate/unused wrapper in this sysdeps layer.
- **Risks**: If upstream build logic changes, missing local wrapper could become a linkage gap.
- **Study notes**: Confirm where active `log` wrapper/entrypoint is resolved in higher-priority or generic sysdeps.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_log2.c`
- **Purpose**: Same pattern as `w_log.c`; explicit “not needed” placeholder.
- **Important symbols/config**: None.
- **Dependencies**: Delegates to resolved implementation elsewhere.
- **Integration role**: Documents intentional absence of a dbl-64 local wrapper.
- **Risks**: Resolution assumptions can break if sysdeps ordering changes.
- **Study notes**: Trace final `log2` object source in build artifacts/sysdeps map.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_pow.c`
- **Purpose**: Placeholder indicating no dedicated wrapper needed for `pow` in this directory.
- **Important symbols/config**: None.
- **Dependencies**: External to this file; selected from other sysdeps/generic sources.
- **Integration role**: Keeps directory complete while deferring implementation.
- **Risks**: Hidden coupling to build-system selection.
- **Study notes**: Verify where `pow` wrapper and core implementation are actually provided.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_remainder.c`
- **Purpose**: Placeholder “Not needed”.
- **Important symbols/config**: None.
- **Dependencies**: Handled by other source path.
- **Integration role**: Signals intentional no-op override in dbl-64 layer.
- **Risks**: Same sysdeps-resolution fragility as other stubs.
- **Study notes**: Check active `remainder` wrapper for exception/rounding semantics.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_sinh.c`
- **Purpose**: Placeholder “Not needed”.
- **Important symbols/config**: None.
- **Dependencies**: Delegates to non-local implementation.
- **Integration role**: Avoids redundant wrapper source.
- **Risks**: Potential mismatch if expected wrapper behavior changes globally.
- **Study notes**: Inspect resolved `sinh` path for platform-specific accuracy/error handling.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/x2y2m1.c`
- **Purpose**: Computes `x^2 + y^2 - 1` with reduced cancellation error near 1.
- **Important symbols/config**:
  - `__x2y2m1(double x, double y)` main exported helper.
  - `add_split` uses Dekker-style exact-sum split (`hi + lo`).
  - `mul_split` (from `<mul_split.h>`) splits products into high/low parts.
  - `SET_RESTORE_ROUND(FE_TONEAREST)` enforces round-to-nearest during critical arithmetic.
  - `compare` + `qsort` sorts by absolute value to improve stable summation.
- **Dependencies**: `<math.h>`, `<math_private.h>`, `<fenv_private.h>`, `<mul_split.h>`, `<stdlib.h>`.
- **Integration role**: Numerical kernel used where `x^2 + y^2 - 1` is ill-conditioned (e.g., argument-reduction/transform paths needing high relative accuracy).
- **Risks**:
  - Preconditions are strict (`1 > X >= Y >= eps/2`, `X^2+Y^2>=0.5`); misuse outside range may degrade accuracy guarantees.
  - `qsort` in a small fixed loop adds overhead and depends on strict comparator behavior for floating values.
  - Rounding-mode control is correctness-critical; portability depends on fenv internals.
- **Study notes**: Key idea is compensated product + ordered summation of 5 terms (`x*x hi/lo`, `y*y hi/lo`, `-1`) to suppress catastrophic cancellation.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/x2y2m1f.c`
- **Purpose**: Float version of `x^2 + y^2 - 1` with a simpler stable form.
- **Important symbols/config**:
  - `__x2y2m1f(float x, float y)`.
  - Promotes to double (`dx`, `dy`) and evaluates `(dx - 1)*(dx + 1) + dy*dy`.
- **Dependencies**: `<math.h>`, `<math_private.h>`, `<float.h>`.
- **Integration role**: Lightweight single-precision helper balancing accuracy and cost.
- **Risks**:
  - Accuracy relies on documented input constraints; not a fully compensated algorithm like double version.
  - Final cast back to `float` may hide intermediate precision benefits in extreme edge cases.
- **Study notes**: Uses algebraic rewrite of `x^2 - 1` to reduce cancellation; double intermediates provide extra guard digits at low complexity.

