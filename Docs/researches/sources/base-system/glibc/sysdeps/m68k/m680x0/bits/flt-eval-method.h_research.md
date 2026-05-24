# Research: sources/base-system/glibc/sysdeps/m68k/m680x0/bits/flt-eval-method.h

Source group: `group-002778-1ab966fc7f6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/bits/flt-eval-method.h`

- **Purpose**
  - m68k/m680x0-specific glibc internal header that sets the floating-point evaluation model exposed through `<math.h>`.
  - Documents that m68k FPUs compute in 96-bit format (same format exposed as `long double`).

- **Important symbols / configuration**
  - `__GLIBC_FLT_EVAL_METHOD 2`
    - Indicates expressions are evaluated as `long double` precision/range (matching C `FLT_EVAL_METHOD=2` semantics in practice).
  - Include guard behavior:
    - Requires `_MATH_H` to be defined; otherwise hard error (`Never use <bits/...> directly`).

- **Dependencies**
  - Intended inclusion path is via `<math.h>` only.
  - Depends on glibc’s arch sysdeps selection for m68k/m680x0 so this override is chosen for that target.

- **Integration role**
  - Feeds math-related ABI/semantic constants for code compiled against glibc on m68k.
  - Affects expectations for intermediate FP precision in libm and user code paths relying on standard macros.

- **Risks / caveats**
  - Portability risk: software assuming SSE-like `double` intermediate behavior can see different rounding/exception behavior on m68k.
  - Direct inclusion is prohibited; bypassing `<math.h>` will fail at preprocess time.

- **Study notes**
  - This is a policy header, not an algorithm implementation.
  - Key takeaway: m68k glibc explicitly codifies extended-precision evaluation, which can materially change numerical reproducibility across architectures.

---

### `sources/base-system/glibc/sysdeps/m68k/m680x0/bits/fp-logb.h`

- **Purpose**
  - m68k-specific definition of glibc internal macros controlling `logb*` edge-case semantics exposed through `<math.h>`.

- **Important symbols / configuration**
  - `__FP_LOGB0_IS_MIN 1`
    - `logb(0)` behavior is classified as returning the minimum finite exponent value constant (implementation macro contract).
  - `__FP_LOGBNAN_IS_MIN 0`
    - NaN case is **not** treated as that same minimum-exponent return class.
  - Same inclusion enforcement via `_MATH_H` check.

- **Dependencies**
  - Included transitively from `<math.h>`.
  - Consumed by glibc math headers/implementations that map C/POSIX `logb` corner-case behavior to target-specific constants.

- **Integration role**
  - Provides architecture-tuned macro values that keep `logb` macro/inline behavior aligned with m68k floating-point conventions and libc expectations.

- **Risks / caveats**
  - Edge-case assumptions (`logb(0)`, `logb(NaN)`) differ across libcs/architectures; tests written with generic expectations may fail if they hardcode other conventions.
  - Not a standalone API surface; misuse by direct include is blocked.

- **Study notes**
  - Tiny but important compatibility shim: these macros influence standards-conformance details and numerical edge-case observability.
  - When debugging cross-arch math test drift, inspect this class of `bits/*` policy headers early.

