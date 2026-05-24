# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/tst-scanf-format-ldouble-aa.input

Source group: `group-002757-16674e2f8932`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/Makefile`
Purpose/role: build orchestration for long-double compatibility (`-mlong-double-128` default build, plus `-mlong-double-64` compatibility wrappers/tests).  
Key config/symbols: `long-double-fcts`, `libnldbl-calls`, `libnldbl-routines`, per-file `CFLAGS-nldbl-* = -fno-builtin-*`, `routines_no_fortify`, scan/wscanf test generators.  
Dependencies/integration: glibc subdir build system, symbol-version files, `libnldbl_nonshared.a`, test harness.  
Risks/study notes: huge generated wrapper surface; missing CFLAG or symbol entry causes subtle ABI mismatches.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/Versions`
Purpose/role: symbol version map for libc/libm nldbl compatibility ABI.  
Key symbols: `NLDBL_VERSION`, `LONG_DOUBLE_COMPAT_VERSION`, exported `__nldbl_*`, `*_chk`, ISOC99/ISOC23 scanf families, libm `*l` aliases.  
Dependencies/integration: `nldbl-abi.h`, linker version script processing, wrapper objects.  
Risks/study notes: ABI stability-critical; wrong version bucket breaks runtime linking/backward compatibility.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/configure`
Purpose/role: generated Autoconf check enforcing compiler support for `-mlong-double-128`.  
Key symbols/config: cache var `libc_cv_mlong_double_128`, compile-time `__LONG_DOUBLE_128__` probe, hard error on failure.  
Dependencies/integration: top-level configure flow.  
Risks/study notes: prevents unsupported toolchains from building inconsistent ABI.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/configure.ac`
Purpose/role: source Autoconf fragment for the same `-mlong-double-128` capability gate.  
Key symbols: `AC_CACHE_CHECK`, `AC_COMPILE_IFELSE`, `AC_MSG_ERROR`.  
Dependencies/integration: regenerates `configure`.  
Risks/study notes: must stay aligned with generated `configure`; no manual edits to generated file.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/libm-alias-double.h`
Purpose/role: macros to alias double-format libm implementations across equivalent public types (`double`, `_Float64`, `_Float32x`, compat `*l`).  
Key symbols: `libm_alias_double_*`, `LONG_DOUBLE_COMPAT_CHOOSE_*`, `compat_symbol`.  
Dependencies/integration: `bits/floatn.h`, `math_ldbl_opt.h`, `first-versions.h`.  
Risks/study notes: macro misuse can export wrong aliases or version tags.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/libm-alias-ldouble.h`
Purpose/role: analogous alias macros for long-double-format implementations (`long double`, `_Float128`, `_Float64x`).  
Key symbols: `libm_alias_ldouble_*`, `long_double_symbol`, compatibility chooser macros.  
Dependencies/integration: `bits/floatn.h`, `math_ldbl_opt.h`, `ldbl-compat-choose.h`.  
Risks/study notes: platform-dependent float-format macros must match actual ABI.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/math_ldbl_opt.c`
Purpose/role: defines TLS switch controlling temporary “treat long double as double” behavior.  
Key symbol: `__thread int __no_long_double` (hidden).  
Dependencies/integration: consumed by ldbl-opt internals.  
Risks/study notes: thread-local state bugs could affect formatting/math dispatch.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/math_ldbl_opt.h`
Purpose/role: shared macros for long-double compatibility symboling/aliasing in shared vs static builds.  
Key symbols: `LONG_DOUBLE_COMPAT`, `long_double_symbol`, `ldbl_*_alias`, `ldbl_compat_symbol`.  
Dependencies/integration: `nldbl-abi.h`, `shlib-compat.h`; used across wrappers/templates.  
Risks/study notes: central ABI glue; mistakes propagate widely.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/nldbl-compat.h`
Purpose/role: common header for nldbl wrapper compilation with redirected prototypes and `__nldbl_*` declarations.  
Key symbols/config: `NO_MATH_REDIRECT`, `__NO_LONG_DOUBLE_MATH`, `NLDBL_DECL`, explicit fortify/prototype declarations.  
Dependencies/integration: libc headers, math/stdio/scanf/syslog families, wrapper objects.  
Risks/study notes: declaration drift vs real internal symbols is a major maintenance hazard.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/nldbl-compat.c`
Purpose/role: core implementation of `__nldbl_*` runtime functions (printf/scanf/strfmon/syslog/argp/err/error + fortify variants) with `*_LDBL_IS_DBL` mode flags.  
Key symbols: many `__nldbl_*`, `PRINTF_LDBL_IS_DBL`, `SCANF_LDBL_IS_DBL`, `STRFMON_LDBL_IS_DBL`, large `compat_symbol` blocks.  
Dependencies/integration: glibc internal I/O, scanner, locale, syslog, argp/error internals; symbol version script.  
Risks/study notes: highest ABI/behavior risk surface; scanner mode flags (ISOC99/ISOC23) and fortify checks are critical regression points.

### Wrapper family notes (`nldbl-*.c`)
All single-function wrapper files below follow the same integration pattern unless noted: expose hidden `*l`/stdio symbols for `-mlong-double-64`, call corresponding double/`__nldbl_*` implementation, rely on `nldbl-compat.h`, and depend on Makefile `-fno-builtin-*` guards to avoid compiler folding. Main risk is symbol/alias/version mismatch.

### `nldbl-acos.c` to `nldbl-atanpi.c`
Purpose: math wrappers `acosl/acoshl/acospil/asinl/asinhl/asinpil/atanl/atan2l/atan2pil/atanhl/atanpil` -> double math funcs.  
Key symbols: matching `*l` entry points.  
Risk note: pure forwarding; ABI naming must match `Versions`.

### `nldbl-cabs.c` to `nldbl-ctanh.c`
Purpose: complex wrappers (`cabsl`, `cacosl`, …, `ctanhl`) forwarding to double-complex functions.  
Dependencies: `<complex.h>` + libm complex routines.  
Risk note: complex ABI/signature consistency.

### `nldbl-canonicalize.c`
Purpose: `canonicalizel(double*,double*)` compatibility forwarding.  
Key symbol: `canonicalizel`.  
Risk: pointer-based API; type mismatch would be severe.

### `nldbl-cbrt.c`, `nldbl-ceil.c`, `nldbl-exp*.c`, `nldbl-fabs.c`, `nldbl-fdim.c`, `nldbl-floor.c`, `nldbl-fma.c`, `nldbl-fmax.c`, `nldbl-fmin.c`, `nldbl-fmod.c`, `nldbl-frexp.c`, `nldbl-hypot.c`, `nldbl-ilogb.c`, `nldbl-j0.c`, `nldbl-j1.c`, `nldbl-jn.c`, `nldbl-ldexp.c`, `nldbl-lgamma.c`, `nldbl-lgamma_r.c`, `nldbl-llrint.c`, `nldbl-llround.c`, `nldbl-log*.c`, `nldbl-lrint.c`, `nldbl-lround.c`, `nldbl-modf.c`, `nldbl-nan.c`, `nldbl-nearbyint.c`, `nldbl-nextafter.c`, `nldbl-pow.c`, `nldbl-pown.c`, `nldbl-powr.c`, `nldbl-remquo.c`, `nldbl-rint.c`, `nldbl-rootn.c`, `nldbl-round.c`, `nldbl-rsqrt.c`, `nldbl-scalb.c`, `nldbl-scalbln.c`, `nldbl-scalbn.c`, `nldbl-significand.c`, `nldbl-sin.c`, `nldbl-sincos.c`, `nldbl-sinh.c`, `nldbl-sinpi.c`, `nldbl-sqrt.c`, `nldbl-tan.c`, `nldbl-tanh.c`, `nldbl-tanpi.c`, `nldbl-tgamma.c`, `nldbl-trunc.c`, `nldbl-y0.c`, `nldbl-y1.c`, `nldbl-yn.c`
Purpose: direct scalar forwarding wrappers from long-double names to double implementations.  
Integration: provides compatibility symbol bodies for libnldbl static/nonshared pieces.  
Risk: low per-file, high aggregate ABI surface.

### `nldbl-asprintf.c`, `nldbl-asprintf_chk.c`, `nldbl-dprintf.c`, `nldbl-dprintf_chk.c`, `nldbl-fprintf.c`, `nldbl-fprintf_chk.c`, `nldbl-fwprintf.c`, `nldbl-fwprintf_chk.c`, `nldbl-obstack_printf*.c`, `nldbl-printf*.c`, `nldbl-snprintf*.c`, `nldbl-sprintf*.c`, `nldbl-swprintf*.c`, `nldbl-syslog*.c`, `nldbl-vasprintf*.c`, `nldbl-vdprintf*.c`, `nldbl-vfprintf*.c`, `nldbl-vfwprintf*.c`, `nldbl-vprintf*.c`, `nldbl-vsnprintf*.c`, `nldbl-vsprintf*.c`, `nldbl-vswprintf*.c`, `nldbl-vsyslog*.c`, `nldbl-vwprintf*.c`, `nldbl-wprintf*.c`
Purpose: varargs/fortify wrappers routing standard and `_chk` APIs to `__nldbl_*` implementations that enforce `PRINTF_LDBL_IS_DBL`.  
Key symbols: public stdio/syslog names plus `_IO_*` aliases where present.  
Risks/study notes: varargs forwarding and fortify parameter checks are correctness-sensitive.

### `nldbl-fscanf.c`, `nldbl-scanf.c`, `nldbl-sscanf.c`, `nldbl-fwscanf.c`, `nldbl-swscanf.c`, `nldbl-wscanf.c`, `nldbl-vfscanf.c`, `nldbl-vscanf.c`, `nldbl-vsscanf.c`, `nldbl-vfwscanf.c`, `nldbl-vswscanf.c`, `nldbl-vwscanf.c`, `nldbl-iovfscanf.c`
Purpose: deprecated scanf-family wrappers, explicitly enabling deprecated variants and forwarding to `__nldbl_*` scan paths.  
Key config: `__GLIBC_USE_DEPRECATED_SCANF 1`.  
Risk: legacy behavior preservation across standards modes.

### `nldbl-isoc99_*.c` and `nldbl-isoc23_*.c` (all fscanf/scanf/sscanf/v* and wide variants)
Purpose: standard-specific scanning entry wrappers forwarding to `__nldbl___isoc99_*` / `__nldbl___isoc23_*`.  
Integration: keeps symbol/API split for language standards while using long-double-as-double scanning mode.  
Risk: wrong target function would break `%a/%b` parsing semantics and conformance.

### `nldbl-clog10.c`
Purpose: wrapper for `clog10l`; additionally exports `__clog10l` weak alias.  
Risk: dual-symbol consistency with template-based `s_clog10*` files.

### `nldbl-compoundn.c`
Purpose: forwards `compoundnl(double,long long)` to `compoundn`.  
Risk: newer TS-style API; depends on toolchain/header support.

### `nldbl-copysign.c`
Purpose: `copysignl` -> `copysign`.  
Risk: none beyond symbol versioning.

### `nldbl-dadd.c`, `nldbl-ddiv.c`, `nldbl-dmul.c`, `nldbl-dsub.c`
Purpose: TS 18661-style rounding helpers using internal `__nldbl_d*` symbols.  
Key detail: temporary macro hide of own function name before include.  
Risk: relies on internal symbol availability/version (`GLIBC_2.28` mapping in `Versions`).

### `nldbl-dfma.c`, `nldbl-dsqrt.c`
Purpose: compatibility implementations via `fma`/`sqrt` for `dfmal`/`dsqrtl`.  
Risk: rounding-behavior expectations should match TS semantics.

### `nldbl-fadd.c`, `nldbl-fdiv.c`, `nldbl-ffma.c`, `nldbl-fmul.c`, `nldbl-fsqrt.c`, `nldbl-fsub.c`
Purpose: wrappers returning `float` (`f*` narrow-result APIs) while taking double arguments.  
Risk: explicit narrowing; test coverage is important.

### `nldbl-finite.c`, `nldbl-isinf.c`, `nldbl-isnan.c`, `nldbl-signbit.c`
Purpose: classification wrappers with internal/public alias pairs (`__finitel`/`finitel`, etc.).  
Risk: alias naming/visibility errors can break headers expecting legacy names.

### `nldbl-fmaximum*.c`, `nldbl-fminimum*.c`, `nldbl-fmaxmag.c`, `nldbl-fminmag.c`, `nldbl-nextdown.c`, `nldbl-nextup.c`, `nldbl-roundeven.c`, `nldbl-totalorder.c`, `nldbl-totalordermag.c`, `nldbl-fromfp*.c`, `nldbl-getpayload.c`, `nldbl-setpayload*.c`, `nldbl-ufromfp*.c`, `nldbl-llogb.c`
Purpose: C2x/TS 18661 and payload/ordering helpers mapped to double implementations.  
Risk: standards-evolution area; names and signatures can drift with compiler/libc updates.

### `nldbl-nexttoward.c`
Purpose: defines `nexttoward` and `nexttowardl` compat behavior via `nextafter` when long double == double.  
Key symbols: strong alias `nexttoward -> nexttowardl`.  
Risk: subtle NaN/signaling behavior differences if not exactly aligned.

### `nldbl-nexttowardf.c`
Purpose: wrapper to internal `__nldbl_nexttowardf(float,double)` implementation.  
Integration: paired with `s_nexttowardfd.c`.  
Risk: requires matching symbol export/version.

### `nldbl-qecvt.c`, `nldbl-qecvt_r.c`, `nldbl-qfcvt.c`, `nldbl-qfcvt_r.c`, `nldbl-qgcvt.c`
Purpose: legacy q* conversion wrappers mapped to `ecvt/fcvt/gcvt` families.  
Risk: obsolescent APIs; still ABI-sensitive.

### `nldbl-remainder.c`
Purpose: `remainderl` forwarding plus weak alias `dreml`.  
Risk: maintains legacy alternate symbol.

### `nldbl-strfmon.c`, `nldbl-strfmon_l.c`
Purpose: varargs wrappers to `__nldbl___vstrfmon*`, with `strfmon_l` weak alias chain.  
Risk: locale + varargs formatting path correctness.

### `nldbl-strfroml.c`
Purpose: maps `strfroml` to `strfromd` under compatibility mode.  
Risk: precision expectations depend on long-double-as-double contract.

### `nldbl-strtold.c`, `nldbl-strtold_l.c`, `nldbl-strtoldint.c`, `nldbl-wcstold.c`, `nldbl-wcstold_l.c`, `nldbl-wcstoldint.c`
Purpose: parse long-double text APIs through double parsers (`strtod`, `wcstod`, internal variants).  
Key details: macro name hiding avoids recursive self-binding.  
Risk: locale/grouping/internal-symbol coupling.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/s_clog10.c`
Purpose/role: template instantiation for `__clog10` with compat export of `__clog10l` for ldbl-opt.  
Dependencies: `s_clog10_template.c`, `first-versions.h`.  
Risk: compat symbol gating must match historical versions.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/s_clog10l.c`
Purpose/role: long-double template instantiation and alias overrides for formerly non-unique long double platforms.  
Key symbols: `__clog10l_internal`, `__clog10_internal_l`, `long_double_symbol`, `libm_alias_ldouble_other`.  
Risk: alias web is complex; easy to mis-export.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/s_copysign.c`
Purpose/role: reuse dbl-64 `copysign` implementation and export `copysignl` compat symbol in libc.  
Risk: cross-library symbol target (`libc` vs `libm`) must remain correct.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/s_finite.c`
Purpose/role: reuse dbl-64 finite check; export `finitel`/`__finitel` compat symbols with IS_IN guards.  
Risk: conditional branches for libc/libm builds are error-prone.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/s_frexp.c`
Purpose/role: reuse dbl-64 `frexp`; export `frexpl` compat symbol.  
Risk: low; version tag correctness.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/s_isinf.c`
Purpose/role: reuse dbl-64 `isinf`; export `isinfl`/`__isinfl` in non-libm context.  
Risk: build-context guard sensitivity.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/s_isnan.c`
Purpose/role: reuse dbl-64 `isnan`; export `isnanl`/`__isnanl` in non-libm context.  
Risk: same as above.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/s_ldexp.c`
Purpose/role: template-based double `ldexp`; exports `ldexpl` and `scalbnl` compat symbols for libc.  
Risk: compat of paired symbols (`ldexp`/`scalbn`) must stay synchronized.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/s_ldexpl.c`
Purpose/role: long-double template build and symbol exports in shared libc build.  
Key symbols: `long_double_symbol(..., ldexpl/scalbnl)`.  
Risk: shared-only alias behavior can differ from static expectations.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/s_modf.c`
Purpose/role: reuse dbl-64 `modf` and export `modfl` compat symbol.  
Risk: minimal.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/s_nextafter.c`
Purpose/role: provides compat `nexttoward`/`nexttowardl` aliases to `__nextafter` for old versions.  
Risk: floating-edge-case behavior depends on exact aliasing.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/s_nexttowardfd.c`
Purpose/role: concrete implementation of `__nldbl_nexttowardf(float,double)` with IEEE bit-level stepping, under/overflow flag/errno behavior.  
Key symbols: `GET_FLOAT_WORD`, `EXTRACT_WORDS`, `math_force_eval`, `compat_symbol(..., nexttowardf, GLIBC_2_1)`.  
Dependencies: `math_private.h`, `math-barriers.h`.  
Risks/study notes: numerics-edge logic is subtle; this file is one of few nontrivial algorithmic pieces in ldbl-opt wrappers.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/test-narrow-macros-ldbl-64.c`
Purpose/role: includes shared narrow-macro test under ldbl-64 compile mode.  
Integration: validates preprocessor/math macro behavior when long double is narrowed.  
Risk: catches header redirection regressions.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/test-nldbl-redirect.c`
Purpose/role: regression test (bug 23735) ensuring wrapper calls resolve to visible/public symbols.  
Key details: deliberately avoids `<math.h>`, checks several `*l` calls.  
Risk/study note: protects against internal-name binding mistakes in static/nonshared wrappers.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/test-redirection-ldbl-64.c`
Purpose/role: compile-time test ensuring `__LDBL_COMPAT` redirection doesn’t incorrectly affect non-long-double type families.  
Key symbols: `MATH_REDIR*`, `_FloatN` coverage macros.  
Risk/study note: validates redirection hygiene across type variants.

### `tst-nldbl-scanf-binary-c11.c`, `tst-nldbl-scanf-binary-c23.c`, `tst-nldbl-scanf-binary-gnu11.c`, `tst-nldbl-scanf-binary-gnu89.c`
Purpose/role: reuse scanf-binary conformance tests with `STDX "nldbl-"` namespace for ldbl-64 path.  
Integration: cross-standard behavior checks for `%b`/binary constants.  
Risk: compiler-std flag support differences handled in Makefile.

### `tst-nldbl-wscanf-binary-c11.c`, `tst-nldbl-wscanf-binary-c23.c`, `tst-nldbl-wscanf-binary-gnu11.c`, `tst-nldbl-wscanf-binary-gnu89.c`
Purpose/role: wide-character counterparts of the above scanf-binary compatibility tests.  
Risk: locale/wchar scanner path parity.

### `tst-scanf-format-ldouble-a.input`
Purpose/role: golden input/output table for `%a` long-double scanf format under ldbl-opt.  
Key structure: `format:input:assignments:chars:expected`; includes width/sign/NaN/Inf/subnormal and whitespace variants.  
Risk/study note: very broad edge-case matrix; primary oracle for hex-float parsing compatibility.

### `tst-scanf-format-ldouble-aa.input`
Purpose/role: uppercase `%A` counterpart of the `%a` dataset.  
Integration: verifies case-insensitive parsing and canonical output normalization.  
Risk: ensures exponent/sign/NaN token handling with uppercase syntax.

### `tst-scanf-format-ldouble-e.input`
Purpose/role: `%e` decimal scientific-format scanf compatibility matrix for ldbl-64.  
Key coverage: width truncation, sign, Inf/NaN, subnormal boundaries, whitespace-prefixed cases.  
Risk/study note: critical for decimal-to-binary rounding consistency when long double aliases double.

### `tst-scanf-format-ldouble-ee.input`
Purpose/role: uppercase `%E` version of the `%e` matrix.  
Integration: complements `%e` coverage for case-dependent lexer paths.  
Risk: catches parser branches that differ only by format-character case.

If you want, I can do a follow-up pass that expands this into strictly one section per individual `nldbl-*.c` file (no grouped wrapper sections), but this pass kept concise while preserving all major semantics and risk points.

