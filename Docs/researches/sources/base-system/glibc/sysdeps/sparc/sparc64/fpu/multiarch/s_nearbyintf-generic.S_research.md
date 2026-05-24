# Research: sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_nearbyintf-generic.S

Source group: `group-003042-80e398bdb726`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/Makefile`
- Purpose: wires SPARC64 multiarch math objects (generic + VIS3) into glibc/libm builds.
- Important symbols/config: `sysdep_calls`, `sysdep_routines`, `libm-sysdep_routines`; `s_` vs `m_` prefix split for libc vs libm consumers (notably `printf` dependencies).
- Dependencies/integration: selected under `ifeq ($(subdir),math)`; per-file `CFLAGS-*.c += -Wa,-Av9d -mvis3` enables VIS3 codegen for ceil/floor/trunc variants.
- Risks/study notes: manifest completeness matters for ifunc links; mismatched symbol names or missing VIS3 flags can silently fall back to generic paths.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_ceil-generic.c`
- Purpose: builds generic double `ceil` backend as `__ceil_generic`.
- Important symbols/config: macro remap `#define __ceil __ceil_generic`.
- Dependencies/integration: text-includes shared IEEE754 implementation `sysdeps/ieee754/dbl-64/s_ceil.c`.
- Risks/study notes: wrapper relies on included source for behavior/edge cases; symbol remap correctness is critical for ifunc resolver.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_ceil-vis3.c`
- Purpose: VIS3-labeled double `ceil` backend as `__ceil_vis3`.
- Important symbols/config: `#define __ceil __ceil_vis3`; includes `<math.h>`.
- Dependencies/integration: reuses same generic C algorithm file; differentiation is build flags (`-mvis3`) and ifunc selection.
- Risks/study notes: this is not hand-written asm; performance gain depends on compiler using VIS3 instructions from shared implementation.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_ceil.c`
- Purpose: runtime dispatcher + public alias for `ceil`.
- Important symbols/config: `sparc_libm_ifunc(__ceil, hwcap & HWCAP_SPARC_VIS3 ? __ceil_vis3 : __ceil_generic)`; `libm_alias_double`.
- Dependencies/integration: depends on `sparc-ifunc.h`, hidden backend declarations, libm alias machinery.
- Risks/study notes: resolver must match backend symbol ABI exactly; wrong `hwcap` gate affects perf/correctness on mixed CPUs.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_ceilf-generic.c`
- Purpose: generic float `ceilf` backend as `__ceilf_generic`.
- Important symbols/config: `#define __ceilf __ceilf_generic`.
- Dependencies/integration: includes `sysdeps/ieee754/flt-32/s_ceilf.c`.
- Risks/study notes: thin wrapper; all semantics come from shared float IEEE754 file.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_ceilf-vis3.c`
- Purpose: VIS3-labeled float `ceilf` backend (`__ceilf_vis3`).
- Important symbols/config: macro remap plus `<math.h>`.
- Dependencies/integration: includes same shared float implementation; chosen via ifunc in `s_ceilf.c`.
- Risks/study notes: verify generated code actually benefits from VIS3 compile flags.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_ceilf.c`
- Purpose: ifunc resolver/alias front for float `ceilf`.
- Important symbols/config: `sparc_libm_ifunc(__ceilf, ...)`; `libm_alias_float`.
- Dependencies/integration: references `__ceilf_vis3` and `__ceilf_generic`.
- Risks/study notes: alias line is `libm_alias_float (__ceil, ceil)` in this snippet; worth auditing for intended macro behavior vs possible naming defect.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_finite-generic.S`
- Purpose: generic double `finite` backend symbolized as `__finite_generic`.
- Important symbols/config: overrides `hidden_def`/`weak_alias` to no-ops before including base asm.
- Dependencies/integration: pulls `sysdeps/sparc/sparc64/fpu/s_finite.S`.
- Risks/study notes: preprocessor alias suppression avoids duplicate exported aliases; fragile if included file macro contract changes.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_finite-vis3.S`
- Purpose: VIS3 double finite check implementation (`__finite_vis3`).
- Important symbols/config: uses `fabsd`, `movstouw`, compares against exponent mask `0x7ff00000`, returns 0/1 via sign shift.
- Dependencies/integration: standalone asm entry via `<sysdep.h>`, selected by ifunc.
- Risks/study notes: bit-level logic assumes SPARC64 double layout/register conventions.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_finite.c`
- Purpose: ifunc-redirection wrapper for legacy `finite`.
- Important symbols/config: temporary macro redirects (`__finite`/`__finitef`/`__finitel`) around `<math.h>`; `sparc_libm_ifunc_redirected`; hidden def + `weak_alias(finite)`.
- Dependencies/integration: glibc symbol versioning/redirect machinery in `sparc-ifunc.h`.
- Risks/study notes: redirection dance is easy to break; required to avoid header macro collisions.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_finitef-generic.S`
- Purpose: generic float finite backend (`__finitef_generic`) wrapper.
- Important symbols/config: same alias/visibility macro neutralization pattern.
- Dependencies/integration: includes base asm `s_finitef.S`.
- Risks/study notes: behavior inherits from included asm; wrapper correctness mostly symbol hygiene.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_finitef-vis3.S`
- Purpose: VIS3 float finite test (`__finitef_vis3`).
- Important symbols/config: `fabss`, exponent mask `0x7f800000`, returns boolean via shift.
- Dependencies/integration: ifunc-selected fast path for `finitef`.
- Risks/study notes: uses `%f1` input register convention for float argument.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_finitef.c`
- Purpose: resolver/alias layer for `finitef`.
- Important symbols/config: macro redirect of `__finitef`; `sparc_libm_ifunc_redirected`; hidden def + `weak_alias`.
- Dependencies/integration: backends `__finitef_vis3` and `__finitef_generic`.
- Risks/study notes: legacy non-C99 API; interface kept for compatibility.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_floor-generic.c`
- Purpose: generic double `floor` backend (`__floor_generic`).
- Important symbols/config: `#define __floor __floor_generic`.
- Dependencies/integration: includes `sysdeps/ieee754/dbl-64/s_floor.c`.
- Risks/study notes: purely wrapper-based; backend semantics centralized elsewhere.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_floor-vis3.c`
- Purpose: VIS3-labeled double `floor` backend (`__floor_vis3`).
- Important symbols/config: remap macro and include shared source.
- Dependencies/integration: compile-time VIS3 flags + runtime ifunc determine use.
- Risks/study notes: no custom asm here; perf impact depends on compiler output.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_floor.c`
- Purpose: runtime selection and alias for `floor`.
- Important symbols/config: `sparc_libm_ifunc(__floor, hwcap & HWCAP_SPARC_VIS3 ? ... )`; `libm_alias_double`.
- Dependencies/integration: glues generic/VIS3 backends into libm ABI.
- Risks/study notes: same ifunc/linkage sensitivity as other dispatch files.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_floorf-generic.c`
- Purpose: generic float `floorf` backend wrapper.
- Important symbols/config: `#define __floorf __floorf_generic`.
- Dependencies/integration: includes float shared impl `s_floorf.c`.
- Risks/study notes: wrapper-only file.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_floorf-vis3.c`
- Purpose: VIS3-labeled float `floorf` backend.
- Important symbols/config: `#define __floorf __floorf_vis3`.
- Dependencies/integration: includes same IEEE754 float code; chosen by ifunc.
- Risks/study notes: relies on global CFLAGS for VIS3 targeting.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_floorf.c`
- Purpose: ifunc front/alias for `floorf`.
- Important symbols/config: `sparc_libm_ifunc(__floorf, ...)`; `libm_alias_float`.
- Dependencies/integration: references `__floorf_vis3` and generic backend.
- Risks/study notes: snippet shows `libm_alias_float (__floor, floor)`; verify whether macro conventions intentionally omit trailing `f` or this is anomalous.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_fma-generic.c`
- Purpose: generic double fused-multiply-add backend wrapper.
- Important symbols/config: `#define __fma __fma_generic`.
- Dependencies/integration: includes `sysdeps/ieee754/dbl-64/s_fma.c`.
- Risks/study notes: exact IEEE754 semantics handled in shared impl.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_fma-vis3.S`
- Purpose: VIS3/FMA hardware backend for double `fma`.
- Important symbols/config: single instruction body `fmaddd %f0,%f2,%f4,%f0`.
- Dependencies/integration: exposed as `__fma_vis3`, selected by `HWCAP_SPARC_FMAF`.
- Risks/study notes: assumes hardware FMA behavior matches required rounding/exceptions.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_fma.c`
- Purpose: ifunc dispatch + aliases for double `fma`.
- Important symbols/config: `NO_MATH_REDIRECT`; temporary hides `dfmal`/`f32xfmaf64`; `sparc_libm_ifunc(... HWCAP_SPARC_FMAF ...)`; `libm_alias_double` + narrow alias.
- Dependencies/integration: bridges public `fma` and narrow variants to selected backend.
- Risks/study notes: broad aliasing increases integration surface; verify symbol map interactions.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_fmaf-generic.c`
- Purpose: generic float `fmaf` backend wrapper.
- Important symbols/config: `#define __fmaf __fmaf_generic`.
- Dependencies/integration: includes `sysdeps/ieee754/dbl-64/s_fmaf.c` (not flt-32), implying shared double-based algorithm.
- Risks/study notes: include path looks unusual; likely intentional but worth validating precision/perf expectations.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_fmaf-vis3.S`
- Purpose: VIS3/FMA hardware backend for float `fmaf`.
- Important symbols/config: core op `fmadds %f1,%f3,%f5,%f0`.
- Dependencies/integration: selected when `HWCAP_SPARC_FMAF` is present.
- Risks/study notes: register usage follows float calling convention with `%f1` input.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_fmaf.c`
- Purpose: ifunc dispatcher + alias for float FMA entry.
- Important symbols/config: `sparc_libm_ifunc(__fmaf, hwcap & HWCAP_SPARC_FMAF ? ... )`; `libm_alias_float`.
- Dependencies/integration: ties `__fmaf_vis3`/`__fmaf_generic` into libm symbols.
- Risks/study notes: line `libm_alias_float (__fma, fma)` should be audited for intended float alias target.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_isinf-generic.S`
- Purpose: generic double `isinf` backend wrapper.
- Important symbols/config: symbol remap to `__isinf_generic`; disables hidden/weak alias emission.
- Dependencies/integration: includes base asm `s_isinf.S`.
- Risks/study notes: include path has `./sysdeps/...`; likely harmless but style inconsistency.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_isinf-vis3.S`
- Purpose: VIS3 double infinity check returning sign-coded result.
- Important symbols/config: bit-extract exponent/mantissa using shifts/xor; returns `+1/-1/0` style via `movrne`.
- Dependencies/integration: mapped to `__isinf_vis3`.
- Risks/study notes: logic is branch-light but register-heavy; maintainers need bit-level proof for correctness.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_isinf.c`
- Purpose: redirected ifunc resolver for `isinf`.
- Important symbols/config: macro redirection around `<math.h>` for `isinf/isinff/isinfl`; `sparc_libm_ifunc_redirected`; hidden def + weak alias.
- Dependencies/integration: runtime CPU-capability dispatch on `HWCAP_SPARC_VIS3`.
- Risks/study notes: maintaining macro redirect block consistency across related files is important.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_isinff-generic.S`
- Purpose: generic float `isinff` backend wrapper.
- Important symbols/config: remaps symbol + neutralizes alias macros.
- Dependencies/integration: includes `s_isinff.S`.
- Risks/study notes: boilerplate wrapper; low logic risk.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_isinff-vis3.S`
- Purpose: VIS3 float infinity check.
- Important symbols/config: exponent mask `0x7f800000`, sign extraction, xor compare, conditional move.
- Dependencies/integration: backend `__isinff_vis3` for ifunc resolver.
- Risks/study notes: careful with `%f1` float input usage and return sign convention.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_isinff.c`
- Purpose: redirected ifunc resolver for `isinff`.
- Important symbols/config: `__redirect___isinff`; `sparc_libm_ifunc_redirected`; hidden def + weak alias.
- Dependencies/integration: dispatches between VIS3 and generic asm backends.
- Risks/study notes: consistent symbol naming with public `isinff` is crucial for ABI.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_isnan-generic.S`
- Purpose: generic double `isnan` backend wrapper.
- Important symbols/config: remap to `__isnan_generic`; suppresses alias macros.
- Dependencies/integration: includes base `s_isnan.S`.
- Risks/study notes: wrapper inherits correctness from shared asm implementation.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_isnan-vis3.S`
- Purpose: VIS3 double NaN predicate implementation.
- Important symbols/config: mask off sign, compare against exponent-all-ones boundary, return boolean via top-bit shift.
- Dependencies/integration: `__isnan_vis3` backend for ifunc.
- Risks/study notes: NaN detection semantics must include signaling/quiet NaNs consistently with libm expectations.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_isnan.c`
- Purpose: redirected ifunc resolver for `isnan`.
- Important symbols/config: redirect defines for `isnan/isnanf/isnanl`; `sparc_libm_ifunc_redirected`; hidden def + weak alias.
- Dependencies/integration: dispatch by `HWCAP_SPARC_VIS3`.
- Risks/study notes: long double path depends on redirect scaffolding being intact.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_isnanf-generic.S`
- Purpose: generic float `isnanf` backend wrapper.
- Important symbols/config: remap + no-op alias macros.
- Dependencies/integration: includes `s_isnanf.S`.
- Risks/study notes: simple wrapper.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_isnanf-vis3.S`
- Purpose: VIS3 float NaN check backend.
- Important symbols/config: exponent mask `0x7f800000`, sign-stripped compare, boolean shift.
- Dependencies/integration: selected through `s_isnanf.c` ifunc.
- Risks/study notes: register convention `%f1` and integer conversion path should match ABI precisely.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_isnanf.c`
- Purpose: redirected ifunc resolver for `isnanf`.
- Important symbols/config: `__redirect___isnanf`, `sparc_libm_ifunc_redirected`, hidden def/weak alias.
- Dependencies/integration: binds generic/VIS3 float backends.
- Risks/study notes: minor style issue (`sparc_ifunc_redirected_hidden_def (__redirect___isnanf,__isnanf)` spacing only).

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_lrint-generic.S`
- Purpose: generic double `lrint` backend wrapper.
- Important symbols/config: remap to `__lrint_generic`; disables weak/strong alias macros before include.
- Dependencies/integration: includes base `s_lrint.S`.
- Risks/study notes: alias suppression avoids duplicate `llrint` linkage in multiarch build.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_lrint-vis3.S`
- Purpose: VIS3 optimized `lrint` implementation (double -> long int).
- Important symbols/config: rounding trick with `2**52`, sign propagation using `-0.0`, conversion via `fdtox`.
- Dependencies/integration: backend `__lrint_vis3`.
- Risks/study notes: algorithm depends on IEEE754 and current rounding mode; edge behavior near overflow needs upstream tests.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_lrint.c`
- Purpose: resolver + alias glue for `lrint/llrint` (double).
- Important symbols/config: broad redirect macros for both public and internal names; `sparc_libm_ifunc_redirected`; `strong_alias(__lrint,__llrint)`.
- Dependencies/integration: `libm_alias_double` exports both APIs via shared core.
- Risks/study notes: alias coupling means one backend implementation serves two entrypoints; ABI correctness critical.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_lrintf-generic.S`
- Purpose: generic float `lrintf` backend wrapper.
- Important symbols/config: remap and suppress strong/weak alias macros.
- Dependencies/integration: includes `s_lrintf.S`.
- Risks/study notes: wrapper structure mirrors double version.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_lrintf-vis3.S`
- Purpose: VIS3 optimized `lrintf` (float -> long int).
- Important symbols/config: constant `2**23`, sign handling with `-0.0`, integer conversion via `fstox`/`movdtox`.
- Dependencies/integration: chosen by ifunc in `s_lrintf.c`.
- Risks/study notes: exact float register conventions (`%f1`) are architecture-specific and easy to regress.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_lrintf.c`
- Purpose: resolver + aliasing for `lrintf/llrintf`.
- Important symbols/config: redirect macros, `sparc_libm_ifunc_redirected`, `strong_alias(__lrintf,__llrintf)`, `libm_alias_float`.
- Dependencies/integration: float resolver mirrors double path.
- Risks/study notes: snippet aliases via `__lrint`/`llrint` names; verify macro expansion intent to avoid symbol mismatch.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_nearbyint-generic.S`
- Purpose: generic double `nearbyint` backend wrapper.
- Important symbols/config: remap to `__nearbyint_generic`; suppress weak alias.
- Dependencies/integration: includes base `s_nearbyint.S`.
- Risks/study notes: behavior for inexact exception suppression delegated to included asm.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_nearbyint-vis3.S`
- Purpose: VIS3 double `nearbyint` without raising inexact.
- Important symbols/config: saves/restores `%fsr`; masks exception-enable bits (`0xf8003e0`); rounds via `2**52` trick and sign merge.
- Dependencies/integration: standalone asm backend selected by ifunc.
- Risks/study notes: FSR manipulation is delicate; wrong mask could alter FP environment semantics globally.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_nearbyint.c`
- Purpose: ifunc selector and alias for double `nearbyint`.
- Important symbols/config: `sparc_libm_ifunc(__nearbyint, ... HWCAP_SPARC_VIS3 ...)`; `libm_alias_double`.
- Dependencies/integration: links `__nearbyint_vis3` and generic variant.
- Risks/study notes: straightforward dispatcher, but depends on correct backend side effects on FP status.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_nearbyintf-generic.S`
- Purpose: generic float `nearbyintf` backend wrapper.
- Important symbols/config: remap + weak alias suppression.
- Dependencies/integration: includes `s_nearbyintf.S`.
- Risks/study notes: consistent with double generic wrapper pattern.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_nearbyintf-vis3.S`
- Purpose: VIS3 float `nearbyintf` with inexact suppression.
- Important symbols/config: FSR save/mask/restore, `2**23` rounding constant, sign-preserving recomposition.
- Dependencies/integration: `__nearbyintf_vis3` backend for ifunc.
- Risks/study notes: float register use (`%f1`) plus FSR updates must preserve caller FP environment.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_nearbyintf.c`
- Purpose: ifunc resolver and alias for `nearbyintf`.
- Important symbols/config: `sparc_libm_ifunc(__nearbyintf, ...)`; `libm_alias_float`.
- Dependencies/integration: binds float generic/VIS3 variants.
- Risks/study notes: alias line uses `(__nearbyint, nearbyint)` in snippet; confirm intended float naming convention.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_rint-generic.S`
- Purpose: generic double `rint` backend wrapper.
- Important symbols/config: remap to `__rint_generic`; disable weak alias export.
- Dependencies/integration: includes `s_rint.S`.
- Risks/study notes: simple preprocessor wrapper.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_rint-vis3.S`
- Purpose: VIS3 double `rint` implementation (may raise inexact unlike nearbyint).
- Important symbols/config: `2**52` trick + sign propagation; no FSR masking.
- Dependencies/integration: selected by `s_rint.c` ifunc.
- Risks/study notes: rounding-mode sensitivity and exception behavior are core semantics to verify.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_rint.c`
- Purpose: ifunc dispatch + public alias for double `rint`.
- Important symbols/config: `NO_MATH_REDIRECT`; `sparc_libm_ifunc`; `libm_alias_double`.
- Dependencies/integration: integrates generic and VIS3 asm backends into libm.
- Risks/study notes: straightforward, but backend exception semantics must match C standard.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_rintf-generic.S`
- Purpose: generic float `rintf` backend wrapper.
- Important symbols/config: remap to `__rintf_generic`; weak alias no-op.
- Dependencies/integration: includes `s_rintf.S`.
- Risks/study notes: boilerplate wrapper.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_rintf-vis3.S`
- Purpose: VIS3 float `rintf` implementation.
- Important symbols/config: `2**23` rounding constant, sign bit propagation with VIS instructions.
- Dependencies/integration: runtime-selected by `HWCAP_SPARC_VIS3`.
- Risks/study notes: must preserve float ABI and rounding behavior across all modes.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_rintf.c`
- Purpose: resolver + alias front for float `rintf`.
- Important symbols/config: `sparc_libm_ifunc(__rintf, ...)`; `libm_alias_float`.
- Dependencies/integration: generic/VIS3 backend binding.
- Risks/study notes: alias line `libm_alias_float (__rint, rint)` is a review point for naming correctness.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_signbit-generic.S`
- Purpose: generic double `signbit` backend wrapper.
- Important symbols/config: remap `__signbit_generic`; neutralize `strong_alias` and `hidden_def`.
- Dependencies/integration: includes `s_signbit.S`.
- Risks/study notes: alias suppression supports separate multiarch resolver-controlled export.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_signbit-vis3.S`
- Purpose: VIS3 double sign-bit extractor.
- Important symbols/config: `movdtox` then `srlx ... 63` to return 0/1.
- Dependencies/integration: backend `__signbit_vis3` selected by ifunc.
- Risks/study notes: minimal logic, high confidence; tied to SPARC register representation.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_signbit.c`
- Purpose: redirected ifunc resolver for `__signbit`, plus long-double aliasing.
- Important symbols/config: `sparc_libm_ifunc_redirected`; `strong_alias(__signbit,__signbitl)`; hidden def for redirected symbol.
- Dependencies/integration: exploits SPARC64 calling convention where sign-containing word is in `%f0` for double and long double.
- Risks/study notes: comment documents ABI assumption; if long-double ABI changes, this aliasing becomes invalid.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_signbitf-generic.S`
- Purpose: generic float `signbitf` backend wrapper.
- Important symbols/config: remap to `__signbitf_generic`.
- Dependencies/integration: includes `s_signbitf.S`.
- Risks/study notes: unlike many wrappers, no alias macro overrides here; implies included file likely already suitable.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_signbitf-vis3.S`
- Purpose: VIS3 float sign-bit extractor.
- Important symbols/config: `movstouw %f1,%o0` then shift-right 31.
- Dependencies/integration: backend for ifunc `__signbitf`.
- Risks/study notes: relies on float argument living in `%f1` register slot.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_signbitf.c`
- Purpose: ifunc resolver for float signbit backend.
- Important symbols/config: explicit function declarations (`int __signbitf_vis3(float)`), `sparc_libm_ifunc`.
- Dependencies/integration: chooses VIS3 vs generic at runtime; no alias macro call shown here.
- Risks/study notes: check where public alias/export to `signbitf` is completed (possibly elsewhere/macros).

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_trunc-generic.c`
- Purpose: generic double `trunc` backend wrapper.
- Important symbols/config: `#define __trunc __trunc_generic`.
- Dependencies/integration: includes shared `dbl-64/s_trunc.c`.
- Risks/study notes: wrapper-only file.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_trunc-vis3.c`
- Purpose: VIS3-labeled double `trunc` backend.
- Important symbols/config: macro rename to `__trunc_vis3`.
- Dependencies/integration: includes shared C implementation; selected by ifunc.
- Risks/study notes: performance distinction comes from VIS3 compile settings, not specialized asm in file.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_trunc.c`
- Purpose: ifunc resolver + alias for double `trunc`.
- Important symbols/config: `sparc_libm_ifunc(__trunc, hwcap & HWCAP_SPARC_VIS3 ? ... )`; `libm_alias_double`.
- Dependencies/integration: bridges generic/VIS3 backends to libm symbol.
- Risks/study notes: standard multiarch dispatch pattern.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_truncf-generic.c`
- Purpose: generic float `truncf` backend wrapper.
- Important symbols/config: `#define __truncf __truncf_generic`.
- Dependencies/integration: includes `flt-32/s_truncf.c`.
- Risks/study notes: no local logic beyond symbol naming.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_truncf-vis3.c`
- Purpose: VIS3-labeled float `truncf` backend.
- Important symbols/config: `#define __truncf __truncf_vis3`.
- Dependencies/integration: includes shared float impl; chosen by ifunc in `s_truncf.c`.
- Risks/study notes: same “shared C + VIS3 flags” pattern as ceil/floor.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/multiarch/s_truncf.c`
- Purpose: resolver/alias front for float `truncf`.
- Important symbols/config: `sparc_libm_ifunc(__truncf, ...)`; `libm_alias_float`.
- Dependencies/integration: ties float generic and VIS3 backends to exported symbol.
- Risks/study notes: no semicolon after ifunc macro call and alias uses `(__trunc, trunc)` in snippet; verify macro definitions tolerate this and intended symbol is `truncf`.

