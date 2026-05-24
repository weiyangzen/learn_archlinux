# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/bits/long-double.h

Source group: `group-002749-ed8ccca29ffa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/bits/long-double.h`

### Purpose
Defines compile-time policy macros for `long double` math support in the `ldbl-128ibm-compat` variant of glibc. It controls whether `long double` math APIs are available and whether `long double` redirects to the `_Float128` ABI.

### Important symbols / configuration
- `__LONG_DOUBLE_MATH_OPTIONAL`  
  Set to `1` when `__NO_LONG_DOUBLE_MATH` is not already defined, signaling that long-double math support is conditional.
- `__NO_LONG_DOUBLE_MATH`  
  Defined when `__LONG_DOUBLE_128__` is **not** present, disabling long-double math for that build mode.
- `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI`  
  Defined as `(__LDBL_MANT_DIG__ == 113)`. This ties ABI redirection behavior to precision: 113-bit mantissa corresponds to IEEE binary128 precision.

### Dependencies
- Compiler predefined macros:
  - `__LONG_DOUBLE_128__`
  - `__LDBL_MANT_DIG__`
- Include-order / prior config state:
  - Existing definition of `__NO_LONG_DOUBLE_MATH` changes behavior (guarded logic).

### Integration role
This header participates in glibc’s per-target `long double` compatibility layer. It provides ABI-selection and feature-gating macros that downstream math headers/sources use to select symbol variants, redirects, and availability of long-double math entry points.

### Risks
- Build/config mismatch risk if compiler macros do not reflect actual ABI expectations.
- Include-order sensitivity: predefining `__NO_LONG_DOUBLE_MATH` alters emitted configuration.
- Precision-based redirection (`__LDBL_MANT_DIG__ == 113`) may be subtle for maintainers unfamiliar with long-double format variants.

### Study notes
- Key behavior is purely preprocessor-time; no runtime logic.
- The file encodes policy for mixed long-double environments (IBM compatibility + IEEE754 expectations).
- To understand full impact, trace uses of `__NO_LONG_DOUBLE_MATH`, `__LONG_DOUBLE_MATH_OPTIONAL`, and `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI` in nearby `bits/` and math wrapper headers.

