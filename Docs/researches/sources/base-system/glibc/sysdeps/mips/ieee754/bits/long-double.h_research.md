# Research: sources/base-system/glibc/sysdeps/mips/ieee754/bits/long-double.h

Source group: `group-002823-26639b87532c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/mips/ieee754/bits/floatn.h`

**Purpose**
- MIPS-specific glibc feature-control header for TS 18661-3 floating types, mainly `_Float128` and `_Float64x`.
- Adapts type/literal/builtin availability based on ABI mode and compiler version (especially older GCC and C++ frontends).

**Important symbols / configuration**
- `__HAVE_FLOAT128`: `1` unless `__NO_LONG_DOUBLE_MATH` is set; otherwise `0`.
- `__HAVE_DISTINCT_FLOAT128`: fixed `0` here (on this target, float128 is not ABI-distinct from existing types in this configuration model).
- `__HAVE_FLOAT64X` and `__HAVE_FLOAT64X_LONG_DOUBLE`: both track `__HAVE_FLOAT128`.
- `__f128(x)`: literal suffix macro; uses `x##f128` on newer GCC/C++, falls back to `x##l` on older toolchains.
- `__CFLOAT128`: complex float128 alias; falls back to `_Complex long double` on older toolchains.
- Compatibility shims for old GCC:
  - `typedef long double _Float128;` when compiler lacks native `_Float128`.
  - Builtin remaps like `__builtin_huge_valf128` -> `__builtin_huge_vall`.

**Dependencies**
- `<features.h>` for `__GNUC_PREREQ` and feature plumbing.
- `<bits/long-double.h>` for `__NO_LONG_DOUBLE_MATH` policy.
- `<bits/floatn-common.h>` for shared floatn definitions across architectures.

**Integration role**
- Sits between architecture policy (`long-double.h`) and generic floatn machinery (`floatn-common.h`).
- Ensures libc headers/APIs expose consistent `_Float128`/`_Float64x` interfaces across compiler generations without breaking ABI expectations.

**Risks / edge cases**
- Toolchain-version-sensitive behavior can cause subtle mismatches if compiler claims support inconsistently.
- C++ gating (`!__GNUC_PREREQ(13,0)`) means C and C++ builds may see different `_Float128` surface behavior.
- `__HAVE_DISTINCT_FLOAT128 0` requires callers to avoid assuming ABI/type distinctness.

**Study notes**
- Key decision pivot is `__NO_LONG_DOUBLE_MATH`; trace where it is set for MIPS ABI modes.
- Compare with other arch `bits/floatn.h` variants to understand why MIPS keeps float128 non-distinct here.
- Check how downstream math declarations in glibc use these macros for symbol exposure/redirects.

---

## `sources/base-system/glibc/sysdeps/mips/ieee754/bits/long-double.h`

**Purpose**
- Declares MIPS-specific long double policy knobs used by other headers to decide math/type exposure.

**Important symbols / configuration**
- Includes `<sgidefs.h>` for `_MIPS_SIM` and ABI constants.
- If `_MIPS_SIM == _ABIO32` and `__NO_LONG_DOUBLE_MATH` not already set, defines `__NO_LONG_DOUBLE_MATH 1`.
- Sets `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI 0`.

**Dependencies**
- Direct dependency on MIPS ABI definitions from `sgidefs.h`.
- Consumed by `bits/floatn.h` and likely long-double/math declaration logic elsewhere in glibc.

**Integration role**
- Acts as the architecture policy source that disables long-double math in O32 mode, driving `__HAVE_FLOAT128` decisions upstream.
- Explicitly states no redirect-to-float128 ABI behavior for long double on this target (`0`).

**Risks / edge cases**
- ABI-conditional macro policy means behavior differs across MIPS ABI variants; misdetected `_MIPS_SIM` would alter exported interfaces.
- Any external override of `__NO_LONG_DOUBLE_MATH` changes downstream floatn/type exposure.

**Study notes**
- This file is minimal but critical: it is the control point for O32 long-double math disablement.
- To fully map impact, follow references to `__NO_LONG_DOUBLE_MATH` and `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI` across MIPS math headers and symbol redirects.

