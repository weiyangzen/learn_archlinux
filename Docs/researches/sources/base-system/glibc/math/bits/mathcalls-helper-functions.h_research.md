# Research: sources/base-system/glibc/math/bits/mathcalls-helper-functions.h

Source group: `group-002465-d5aa9c45003e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/math/bits/cmathcalls.h`
- **Purpose:** Prototype matrix for complex-number math APIs used by `<complex.h>`; intentionally multi-include (no include guard).
- **Important symbols/config:** `_COMPLEX_H` inclusion check, `_Mdouble_complex_` default (`_Mdouble_ _Complex`), `__MATHCALL`, `__MATHDECL`, `__USE_GNU` gate for `clog10`.
- **Declared surface:** Complex trig/hyperbolic (`cacos`, `csinh`, etc.), exp/log (`cexp`, `clog`), power/root (`cpow`, `csqrt`), magnitude/phase (`cabs`, `carg`), decomposition (`cimag`, `creal`), transforms (`conj`, `cproj`).
- **Dependencies/integration role:** Relies on macro/type machinery provided by surrounding `<complex.h>` inclusion context to emit per-precision variants (`NAME`, `NAMEf`, etc.).
- **Risks:** Direct inclusion breaks contract; macro mismatches can silently generate wrong prototypes; GNU-only additions can create portability differences.

## `sources/base-system/glibc/math/bits/mathcalls-helper-functions.h`
- **Purpose:** Declares helper functions used behind math classification/testing macros.
- **Important symbols/config:** `__MATHDECL_ALIAS` declarations for `__fpclassify`, `__signbit`, `__isinf`, `__finite`, `__isnan`, `__iseqsig`, `__issignaling`; many marked `__const__`.
- **Dependencies/integration role:** Depends on `_Mdouble_` and declaration macros from the active math precision pass; feeds macro frontends like `fpclassify`, `isfinite`, `isnan`.
- **Risks:** Alias behavior is macro-policy dependent; internal `__*` names are ABI-sensitive and not user API; correctness depends on compiler attributes/macros being consistent.

## `sources/base-system/glibc/math/bits/mathcalls-macros.h`
- **Purpose:** Core macro layer that generates math function declarations (scalar, vector-tagged, alias/redirection forms).
- **Important symbols/config:** `__MATHCALL`, `__MATHDECL`, `__MATHCALL_VEC`, `__MATHDECL_VEC`, `__MATHCALLX`, `__MATHDECL_ALIAS`, `__MATHREDIR`, `__SIMD_DECL`.
- **Key behavior:** Emits both normal and `__name` declarations via `__MATHDECL`; vector forms prepend SIMD declaration hooks; alias macro currently defaults to plain declaration unless redirection logic overrides.
- **Dependencies/integration role:** Requires upstream macros (`__CONCAT`, `__MATH_PRECNAME`, `__THROW`, `__REDIRECT_NTH`, `__DECL_SIMD_*`) and is consumed by `mathcalls*.h` families.
- **Risks:** Heavy token-pasting/macro indirection is fragile; wrong suffix/precision macros cause broad API misdeclarations; redirection semantics are easy to misread.

## `sources/base-system/glibc/math/bits/mathcalls-narrow.h`
- **Purpose:** Declares “narrow result” math-call wrappers (operations returning narrower formats) for `<math.h>`.
- **Important symbols/config:** `_MATH_H` inclusion check; repeated `__MATHCALL_NARROW(__MATHCALL_NAME(...), __MATHCALL_REDIR_NAME/2(...), arity)` for `add`, `div`, `fma`, `mul`, `sqrt`, `sub`.
- **Dependencies/integration role:** Purely declarative shim over externally defined narrow-call macros/naming-redirection macros.
- **Risks:** This file is only a dispatch list; understanding behavior requires upstream macro definitions. Arity and redirect-name mismatches would produce incorrect signatures or bindings.

## `sources/base-system/glibc/math/bits/mathcalls.h`
- **Purpose:** Main prototype catalog for `<math.h>` across standards/features/precisions; intentionally multi-include.
- **Important symbols/config:** Inclusion gate `_MATH_H`; declaration macros `__MATHCALL*`/`__MATHDECL*`; extensive feature gating via `__USE_*`, `__GLIBC_USE(...)`, `__MATH_DECLARING_FLOATN`, C++ compatibility conditions.
- **Declared surface (high-level):** Trig/hyperbolic, exp/log, power/root, rounding/conversion, remainder/scaling, gamma/error functions, Bessel, classification-adjacent aliases, IEC 60559/C23 extensions (`powr`, `nextup/down`, `fmaximum*`, payload/totalorder APIs, etc.), plus GNU/MISC/XOPEN legacy entries.
- **Dependencies/integration role:** Central integration point that, when included under different precision modes, materializes full libc math API variants and optional SIMD declaration hooks.
- **Risks:** Dense feature-condition matrix can produce subtle API visibility differences by standard mode/flags; deliberate compatibility hacks (`isinf`/`isnan` with C++11) are easy regression points; ABI stability depends on macro contract consistency across all precision passes.
- **Study notes:** Read in layers: first `mathcalls-macros.h`, then feature-test macros, then one function family at a time. Treat repeated declarations (`__MATHCALL` + `__MATHCALL_VEC`) as intentional dual annotation patterns, not duplication bugs.

