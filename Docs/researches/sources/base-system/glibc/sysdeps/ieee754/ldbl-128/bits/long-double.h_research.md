# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128/bits/long-double.h

Source group: `group-002743-48d025574f21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/bits/floatn.h`

**Purpose**
Defines TS 18661-3 floating-type feature macros for `ldbl-128` targets (where `long double` is IEEE binary128), including compatibility behavior for older GCC/C++ compilers.

**Important symbols / configuration**
- `__HAVE_FLOAT128`:
  - `1` unless `__NO_LONG_DOUBLE_MATH` is set.
  - `0` when glibc is built in a mode where long double math is disabled/remapped (comment notes binary64 long-double build case).
- `__HAVE_DISTINCT_FLOAT128 0`:
  - On this variant, `_Float128` is not ABI-distinct from existing default FP types (notably `long double` here).
- `__HAVE_FLOAT64X __HAVE_FLOAT128`
- `__HAVE_FLOAT64X_LONG_DOUBLE __HAVE_FLOAT128`
  - Indicates `_Float64x` follows long-double format here.
- Literal/type helpers when not assembling:
  - `__f128(x)` uses `x##f128` for newer compilers, fallback `x##l` for older GCC / older C++ support.
  - `__CFLOAT128` maps to `_Complex _Float128` (new) or `_Complex long double` (fallback).
- Backward-compat shims:
  - `typedef long double _Float128;` for pre-GCC 7 or older C++ mode.
  - Maps missing `__builtin_*f128` builtins to `long double` builtins on old GCC.

**Dependencies**
- Includes:
  - `<features.h>` for `__GNUC_PREREQ` and feature plumbing.
  - `<bits/long-double.h>` for long-double ABI properties.
  - `<bits/floatn-common.h>` for shared floatN definitions.
- Relies heavily on GCC version and C++ mode checks.

**Integration role**
Architecture/sysdeps override used by glibc headers to present consistent `_Float128`/`_Float64x` API and ABI expectations on `ldbl-128` platforms, while preserving source compatibility with older toolchains.

**Risks**
- Toolchain/version-sensitive behavior can change literal/type expansion, especially in C++ before GCC 13.
- Misinterpreting `__HAVE_DISTINCT_FLOAT128` could lead to wrong ABI assumptions in mixed objects/libraries.
- `__NO_LONG_DOUBLE_MATH` configurations can disable expected `_Float128` interfaces.

**Study notes**
- Key idea: on `ldbl-128`, `_Float128`, `_Float64x`, and `long double` are tightly coupled in format/ABI handling.
- Read alongside `bits/floatn-common.h` to see what is architecture-specific vs shared baseline.

---

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/bits/long-double.h`

**Purpose**
Declares the long-double ABI property for `ldbl-128` flavor.

**Important symbols / configuration**
- `#define __LDOUBLE_REDIRECTS_TO_FLOAT128_ABI 0`
  - Explicitly says long-double interfaces are **not** redirected to a separate float128 ABI aliasing scheme.

**Dependencies**
- No includes; standalone macro definition consumed by other glibc headers (such as floatN headers).

**Integration role**
Provides a single architecture policy switch used during header generation/selection for ABI decisions around `long double` vs `_Float128`.

**Risks**
- If consumers assume redirect behavior (`1`) instead of this file’s `0`, symbol/ABI expectations can break.
- Small file, but high ABI significance: wrong value would affect broad header behavior.

**Study notes**
- This file intentionally stays minimal because `ldbl-128` already has distinct `long double` semantics; most logic lives in related floatN headers.

