# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-64-128/s_fpclassifyl.c

Source group: `group-002752-a1ed19e593c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-64-128/Makefile`
- **Purpose:** Adjusts test input file resolution for `stdio-common` when built tests run under the mixed `-mlong-double-128` / `-mlong-double-64` setup.
- **Important symbols/config:** `subdir`, `run-built-tests`, `fmts-xscanf-real`, `vpath`, macro `tst-scanf-format-64-128-vpath`.
- **Dependencies:** Relies on glibc make logic and presence of `../sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-*.input`.
- **Integration role:** Forces binary128 long-double scanf test inputs to be preferred over `ldbl-opt` binary64 inputs to keep test semantics correct in this sysdeps branch.
- **Risks:** Wrong `vpath` ordering silently runs tests against wrong format corpus, giving false confidence.
- **Study notes:** This is a build/test correctness shim, not runtime math logic.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-64-128/s_copysignl.c`
- **Purpose:** Reuses `ldbl-128` `copysignl` implementation while adapting symbol alias behavior for libc shared builds.
- **Important symbols/config:** `IS_IN(libc)`, `SHARED`, `libm_alias_ldouble`, `long_double_symbol(libc, __copysignl, copysignl)`.
- **Dependencies:** `math_ldbl_opt.h`, `libm-alias-ldouble.h`, included implementation `ldbl-128/s_copysignl.c`.
- **Integration role:** Bridges one implementation source to correct exported symbol namespace in dual long-double ABI context.
- **Risks:** Alias suppression/override mistakes can produce duplicate or missing exported symbols.
- **Study notes:** Pattern is “include upstream impl + local symbol plumbing.”

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-64-128/s_finitel.c`
- **Purpose:** Wraps `ldbl-128` `finitel` logic and carefully remaps aliases/hidden symbols for libc/libm placement.
- **Important symbols/config:** macro remap `__finitel(arg)->___finitel(arg)`, `hidden_ver`, `_weak_alias`, `long_double_symbol`.
- **Dependencies:** `math.h`, `math_ldbl_opt.h`, included `ldbl-128/s_finitel.c`.
- **Integration role:** Ensures both internal and public finite-check symbols resolve correctly whether built in `libm` or `libc`.
- **Risks:** Versioned/weak alias mismatch can break ABI compatibility or hidden symbol resolution.
- **Study notes:** Extra indirection (`___`, `____`) is ABI/version choreography, not algorithm complexity.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-64-128/s_fpclassifyl.c`
- **Purpose:** Reuses `ldbl-128` fp classification implementation with local symbol/visibility remapping.
- **Important symbols/config:** `__fpclassifyl -> ___fpclassifyl`, `long_double_symbol(libm, ...)`, `libm_hidden_ver`.
- **Dependencies:** `math.h`, `math_ldbl_opt.h`, included `ldbl-128/s_fpclassifyl.c`.
- **Integration role:** Exposes `__fpclassifyl` in libm with expected hidden/public symbol behavior.
- **Risks:** Hidden-def override errors may leak internal symbol names or break internal callers.
- **Study notes:** Consistent with other wrappers: neutralize default alias macros, then restore controlled export path.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-64-128/s_frexpl.c`
- **Purpose:** Imports `ldbl-128` `frexpl` implementation and adjusts aliasing for shared libc builds.
- **Important symbols/config:** `IS_IN(libc) && SHARED`, `libm_alias_ldouble` redefinition, `long_double_symbol(libc, __frexpl, frexpl)`.
- **Dependencies:** `math_ldbl_opt.h`, `libm-alias-ldouble.h`, included `ldbl-128/s_frexpl.c`.
- **Integration role:** Keeps single implementation while presenting correct libc-facing `frexpl` symbol.
- **Risks:** Shared/non-shared conditional divergence can cause symbol table inconsistencies across build modes.
- **Study notes:** Very similar to `s_copysignl.c`/`s_modfl.c` wrapper template.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-64-128/s_isinfl.c`
- **Purpose:** Reuses `ldbl-128` infinity test while customizing aliasing when not in libm.
- **Important symbols/config:** `!IS_IN(libm)` branch, `__isinfl -> ___isinfl`, `hidden_ver`, `_weak_alias`, `long_double_symbol(libc, ...)`.
- **Dependencies:** `math.h`, `math_ldbl_opt.h`, included `ldbl-128/s_isinfl.c`.
- **Integration role:** Provides libc-exported `isinfl`/`__isinfl` aliases from shared implementation.
- **Risks:** Conditional alias logic differs by library target; mistakes can create inconsistent behavior between libc and libm builds.
- **Study notes:** Wrapper only changes linkage/visibility, not floating-point classification semantics.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-64-128/s_isnanl.c`
- **Purpose:** Same wrapper pattern as `s_isinfl.c` for NaN detection.
- **Important symbols/config:** `__isnanl -> ___isnanl` under `!IS_IN(libm)`, `hidden_ver`, `_weak_alias`, `long_double_symbol`.
- **Dependencies:** `math.h`, `math_ldbl_opt.h`, included `ldbl-128/s_isnanl.c`.
- **Integration role:** Exports libc-side `isnanl`/`__isnanl` consistently while sharing ldbl-128 implementation.
- **Risks:** ABI break risk if alias chain (`___`/`____`) is altered incorrectly.
- **Study notes:** Pair this with `s_isinfl.c` when tracing classification entry points.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-64-128/s_modfl.c`
- **Purpose:** Wraps `ldbl-128` `modfl` and remaps aliases for libc shared library context.
- **Important symbols/config:** `IS_IN(libc) && SHARED`, `libm_alias_ldouble` override, `long_double_symbol(libc, __modfl, modfl)`.
- **Dependencies:** `math_ldbl_opt.h`, `libm-alias-ldouble.h`, included `ldbl-128/s_modfl.c`.
- **Integration role:** Provides correct exported `modfl` symbol under this long-double ABI variant.
- **Risks:** Alias macro suppression must match build expectations to avoid duplicate alias generation.
- **Study notes:** Minimal wrapper, no local numeric logic.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-64-128/s_nextafterl.c`
- **Purpose:** Integrates `ldbl-128` `nextafterl/nexttowardl` logic and sets explicit long-double symbol exports.
- **Important symbols/config:** temporary `weak_alias` disable, `long_double_symbol(libm, __nextafterl, nextafterl)`, `long_double_symbol(libm, __nexttowardl, nexttowardl)`, `libm_alias_ldouble_other(__nextafter, nextafter)`.
- **Dependencies:** `math_ldbl_opt.h`, included `ldbl-128/s_nextafterl.c`.
- **Integration role:** Coordinates both long-double and non-suffixed alias exposure for stepping-to-adjacent-float APIs.
- **Risks:** Multiple related entrypoints increase alias collision/regression risk if macro order changes.
- **Study notes:** Notable for re-enabling `weak_alias` differently after include.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-64-128/s_nexttoward.c`
- **Purpose:** Wraps `ldbl-128` `nexttoward` (double toward long double) with controlled aliasing.
- **Important symbols/config:** `weak_alias` disabled before include, `long_double_symbol(libm, __nexttoward, nexttoward)`.
- **Dependencies:** `math_ldbl_opt.h`, included `ldbl-128/s_nexttoward.c`.
- **Integration role:** Exports correct libm symbol in this ABI variant.
- **Risks:** Small file, but alias-definition order remains critical.
- **Study notes:** Companion to `s_nextafterl.c`/`s_nexttowardf.c`.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-64-128/s_nexttowardf.c`
- **Purpose:** Wraps `ldbl-128` float variant `nexttowardf`.
- **Important symbols/config:** alias suppression via `weak_alias` redefine, `long_double_symbol(libm, __nexttowardf, nexttowardf)`.
- **Dependencies:** `math_ldbl_opt.h`, included `ldbl-128/s_nexttowardf.c`.
- **Integration role:** Ensures libm exports float-to-long-double directed-step function consistently.
- **Risks:** Same macro-order ABI risk pattern as adjacent wrappers.
- **Study notes:** Function family mapping is split across three files (`nextafterl`, `nexttoward`, `nexttowardf`).

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-64-128/s_signbitl.c`
- **Purpose:** Reuses `ldbl-128` signbit implementation and routes symbol target to libm or libc by build context.
- **Important symbols/config:** `__signbitl -> ___signbitl`, `IS_IN(libm)` conditional, `long_double_symbol`.
- **Dependencies:** `math.h`, `math_ldbl_opt.h`, included `ldbl-128/s_signbitl.c`.
- **Integration role:** Maintains correct internal/public symbol mapping for sign-bit predicate.
- **Risks:** Incorrect library target conditional can export in wrong DSOs.
- **Study notes:** Another pure linkage wrapper; computational behavior lives in included source.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-64-128/strtold_l.c`
- **Purpose:** Instantiates locale-aware `strtold_l`/`wcstold_l` by parameterizing shared `strtod_l.c` core for `long double`, plus ABI aliases for float128/float64x compatibility cases.
- **Important symbols/config:** `FLOAT long double`, `FLT LDBL`, `STRTOF`/`__STRTOF`/`____STRTOF_INTERNAL`, `MPN2FLOAT __mpn_construct_long_double`, `FLOAT_HUGE_VAL HUGE_VALL`, `__HAVE_FLOAT128`, `__HAVE_DISTINCT_FLOAT128`, `__HAVE_FLOAT64X_LONG_DOUBLE`, `__LONG_DOUBLE_MATH_OPTIONAL`, `long_double_symbol`, `weak_alias`.
- **Dependencies:** `bits/floatn.h`, `math.h`, `stdlib.h`, `wchar.h`, template include `<strtod_l.c>`, optional `math_ldbl_opt.h`.
- **Integration role:** Central conversion front-end wiring for long-double parsing in narrow/wide char paths, with symbol aliasing to `strtof128_l`/`strtof64x_l` when types are not distinct.
- **Risks:** High ABI sensitivity: wrong compile-time feature macro combinations can misbind exported entrypoints; aliasing between `long double`, `_Float128`, and `_Float64x` can be subtle and target-dependent.
- **Study notes:** This is the only file here with substantive generation logic; most others are thin wrappers. Trace behavior by reading shared `strtod_l.c` with these macro bindings in mind.

