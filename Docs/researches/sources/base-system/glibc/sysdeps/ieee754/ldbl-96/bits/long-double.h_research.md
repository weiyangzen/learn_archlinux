# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-96/bits/long-double.h

Source group: `group-002755-6d01126a148b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/bits/iscanonical.h`

**Purpose**  
Defines `iscanonical` behavior for the `ldbl-96` ABI variant (80-bit extended precision in 96-bit storage), including C and C++ dispatch paths.

**Important symbols / configuration**  
- `__iscanonicall(long double)`: external implementation for `long double`, where non-canonical encodings can exist.  
- `__iscanonicalf(x)`, `__iscanonical(x)`, `__iscanonicalf128(x)`: macro forms that evaluate conversion side effects and then return `1` for IEEE interchange types.  
- `iscanonical(x)` (C): uses `__MATH_TG` type-generic dispatch.  
- `iscanonical(...)` overloads (C++): per-type inline overloads replacing `__MATH_TG`.  
- `__HAVE_DISTINCT_FLOAT128`: gates `_Float128` support path.  
- Include guard policy: hard error unless included via `<math.h>` (`_MATH_H` required).

**Dependencies**  
- Relies on `<math.h>` infrastructure (`__MATH_TG`, `_MATH_H`, throwing/const attrs).  
- Depends on target ABI semantics for extended precision canonical encodings.  
- C++ path depends on overload resolution instead of C builtins.

**Integration role**  
- Provides libc public-facing `iscanonical` API wiring for this specific floating-point ABI.  
- Ensures conversions are still performed (possible FP exceptions) even when result is always canonical for non-extended formats.  
- Bridges C and C++ compatibility with consistent semantic intent.

**Risks / edge cases**  
- Behavior differs by type: `long double` can return `0`, others are effectively always `1` after conversion.  
- Silent assumptions about canonicality for interchange formats may surprise users expecting bit-pattern validation.  
- Misuse outside `<math.h>` intentionally fails compilation.

**Study notes**  
- Key design point: canonicality check here is semantic, not raw-bit validation for standard IEEE binary interchange types.  
- `ldbl-96` special handling exists because extended encodings can be non-unique or not consistently interpreted.

---

## `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/bits/long-double.h`

**Purpose**  
Declares ABI property for `long double` in `ldbl-96`: it is distinct from `double` and not redirected to float128 ABI.

**Important symbols / configuration**  
- `#define __LDOUBLE_REDIRECTS_TO_FLOAT128_ABI 0`: explicit configuration flag.

**Dependencies**  
- Consumed by glibc math/type-redirect machinery that chooses symbol redirection and ABI mapping paths.

**Integration role**  
- Acts as a compact ABI switch used by headers/build logic to avoid float128 redirection for `long double` on this target.

**Risks / edge cases**  
- Incorrect value would cause ABI/API mismatches (wrong symbol selection or calling convention assumptions).  
- Porting to other `long double` models requires checking this flag against actual target ABI.

**Study notes**  
- This file is intentionally minimal: for `ldbl-96`, “distinct from double” is the decisive fact, so only the redirect flag is needed.

