# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/bits/iscanonical.h

Source group: `group-002750-b99fae3413d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/bits/iscanonical.h`

**Purpose**
- Provides the `iscanonical(x)` interface specialization for glibc’s `ldbl-128ibm` long-double ABI.
- Ensures correct behavior for IBM long double, where some bit encodings are non-canonical, while other IEEE interchange binary formats are always canonical.

**Important Symbols / Configuration**
- Include guard enforcement:
  - Requires inclusion through `<math.h>` (`#ifndef _MATH_H` hard error).
- Feature switches:
  - `__NO_LONG_DOUBLE_MATH` or `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI == 1`:
    - `iscanonical(x)` becomes a trivial macro returning `1` after forcing type conversion side effects.
  - Otherwise:
    - Declares `extern int __iscanonicall(long double) __THROW __attribute__((__const__))`.
    - Defines helper macros:
      - `__iscanonicalf(x)` -> always `1` (after conversion)
      - `__iscanonical(x)` -> always `1` (after conversion)
      - optional `__iscanonicalf128(x)` when `__HAVE_DISTINCT_FLOAT128`.
- C vs C++ dispatch:
  - C: `iscanonical(x)` uses `__MATH_TG` type-generic dispatch.
  - C++: overloads `iscanonical` for `float`, `double`, `long double`, and optionally `_Float128`.

**Dependencies**
- Internal glibc math infrastructure/macros:
  - `_MATH_H`, `__MATH_TG`, `__THROW`, `__HAVE_DISTINCT_FLOAT128`.
- External implementation dependency:
  - `__iscanonicall` must be provided elsewhere for IBM long double canonicality checks.

**Integration Role**
- Sits in architecture/ABI-specific `sysdeps` path, plugging into public `<math.h>` behavior.
- Keeps API uniform (`iscanonical`) while delegating ABI-sensitive semantics only for `long double` on IBM format.
- Preserves required conversion semantics (possible FP exceptions on conversion) even when result is known `1`.

**Risks / Edge Cases**
- Incorrect config macro values (`__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI`, `__HAVE_DISTINCT_FLOAT128`) could route to wrong semantics.
- In C++, overload set must remain aligned with supported FP types; mismatch could cause ambiguous or missing overload resolution.
- Behavior difference between IBM long double and IEEE formats is subtle; callers may assume universal canonicality and miss IBM-specific `0` cases.

**Study Notes**
- Key design pattern: “evaluate-and-discard” via `((void)(__typeof(x))(x), 1)` to preserve conversion side effects.
- Only `long double` path has meaningful canonicality logic in this variant; others intentionally constant-true.
- Compare with other `bits/iscanonical.h` implementations (e.g., non-IBM `ldbl-*`) to understand how glibc localizes ABI quirks.

