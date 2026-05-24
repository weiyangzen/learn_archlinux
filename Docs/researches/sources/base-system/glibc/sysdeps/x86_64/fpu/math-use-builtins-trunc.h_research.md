# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/math-use-builtins-trunc.h

Source group: `group-003233-7044aebf57b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/Implies`
P: Declares that this sysdeps layer implies `x86/fpu`. K: single token `x86/fpu`. D: glibc sysdeps resolver. I: pulls generic x86 FPU baseline into x86_64 overrides. R/S: low risk; verify implied tree when resolving symbol origin.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/Makeconfig`
P: Generates `libmvec.mk` for ABI tests/bench CFLAGS wiring. K: `libmvec-funcs`, `libmvec-bench-funcs`, AVX/AVX2/AVX512 test target synthesis. D: `config.make`, make variables (`subdir`, `build-mathvec`, arch cflags). I: central test/bench autogen for vector math permutations. R/S: drift risk between function lists and `Versions`; study generated `libmvec.mk` when tests missing.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/Makefile`
P: Builds x86_64 libmvec support objects/tests/bench generators. K: ISA cflags (`-mavx/-mavx2/-mavx512f`), `libmvec-support`, clang gating, bench codegen rules. D: `bench_libmvec.py`, build vars (`multi-arch`, `build-mathvec`, `STATIC-BENCHTESTS`). I: orchestrates vector symbol coverage and runtime bench artifacts. R/S: config-conditional behavior can silently skip tests; confirm `multi-arch` and clang path.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/Versions`
P: Version script exporting libmvec vector ABI symbols. K: `_ZGV*` symbols split across `GLIBC_2.22` and `GLIBC_2.35`. D: linker versioning, wrapper symbol names. I: ABI contract for consumers/autovectorized calls. R/S: high ABI break risk if symbols renamed/removed; cross-check with wrapper files and tests.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/bench-libmvec-arch.h`
P: Runtime CPU feature gate for libmvec bench binaries. K: `INIT_ARCH`, `supported()`, `REQUIRE_AVX*` macros, return `77` skip. D: `CPU_FEATURE_ACTIVE` from `sys/platform/x86.h`. I: prevents illegal-instruction bench runs on unsupported hosts. R/S: only checks one feature macro path at compile time; verify bench compile defines.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/e_acosl.c`
P: x86_64 reuses i386 long-double `acosl` impl. K: single include redirect. D: `sysdeps/i386/fpu/e_acosl.c`. I: avoids duplicate algorithm maintenance. R/S: behavior tied to i386 source; inspect there for numeric edge cases.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/e_atan2l.c`
P: Reuse i386 `atan2l` implementation. K: include redirect. D: i386 FPU source. I: shared long-double path. R/S: inherited x87 semantics; review i386 file for corner-case handling.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/e_exp10l.S`
P: Builds `exp10l` by instantiating common `e_expl.S`. K: `USE_AS_EXP10L`. D: `e_expl.S` macro-specialized body. I: shares core exponential path with expl/expm1l variants. R/S: macro-mode-specific constants must match decimal exponent semantics.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/e_exp2l.S`
P: x87 assembly for `__ieee754_exp2l`. K: `fxam` NaN/Inf path, small-exponent fast return to 1, `f2xm1/fscale`, finite alias. D: x87 instructions, `x86_64-math-asm.h`, alias macros. I: long-double exp2 backend. R/S: delicate FP-status branching and underflow forcing; test rounding-mode/exception behavior.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/e_expl.S`
P: Core x87 implementation template for `expl`, `exp10l`, `expm1l`. K: mode macros (`USE_AS_*`), constants `c0/c1/csat`, range handling, temporary round-to-nearest. D: alias headers, x87 control-word ops. I: foundational long-double exponential family path. R/S: complex stack/control-flow; sensitive to NaN/Inf/subnormal and exception semantics.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/e_fmodl.S`
P: x87 `fmodl` via iterative `fprem`. K: loop on status C2 bit, finite alias. D: x87 status word usage. I: long-double remainder backend. R/S: correctness depends on `fprem` loop termination; verify with extreme exponent gaps.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/e_ilogbl.S`
P: x87 `ilogbl` with explicit Inf/zero handling. K: `fxam` classification, returns `INT_MAX` for inf and `FP_ILOGB0` for zero. D: x87 `fxtract/fistpl`. I: C99-conforming long-double ilogb core. R/S: magic-bit classification logic fragile; regression-test special values.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/e_log10l.S`
P: x87 `log10l` using `fyl2x`/`fyl2xp1` switch for near-1 inputs. K: constants `one`, `limit=0.29`, finite variant entry. D: x87 classification/status checks. I: long-double base-10 log backend. R/S: branch threshold impacts accuracy/perf; verify denorm/NaN/sign-zero rules.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/e_log2l.S`
P: x87 `log2l` analog of log10l strategy. K: `one`, `limit`, `fyl2x` vs `fyl2xp1`, finite entry. D: x87 stack/status control. I: long-double base-2 log backend. R/S: same sensitivity as log10l around `x≈1`.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/e_logl.S`
P: x87 natural `logl` with near-1 optimization and negative-large guard. K: `fldln2`, `limit`, overflow-avoid path for `x<=-2`. D: x87 ops and finite aliasing. I: primary long-double log backend. R/S: sign/NaN/Inf branches are tricky; validate IEEE exception signaling.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/e_powl.S`
P: Full x87 `powl` with extensive special-case matrix. K: constants (`p63/p64/p78/pm79`), integer-exponent fast path, odd-integer sign logic, helper call `__powl_helper`. D: x87 control/status behavior and helper routine. I: critical long-double pow implementation. R/S: very high complexity; prioritize tests for ±0, ±∞, NaN, huge |y|, odd/even integer detection.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/e_remainderl.S`
P: x87 `remainderl` via `fprem1` loop. K: status test bit `0x400`, finite alias. D: x87 status semantics. I: IEEE remainder long-double backend. R/S: loop correctness and exception behavior should be stress-tested.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/e_scalbl.S`
P: x87 `scalbl` with explicit -inf exponent and NaN handling. K: `zero_nan` table, integer-exponent check (`frndint/fcomip`), invalid-path `0/0`. D: x87 status bits, PIC address tables. I: legacy scale-by-floating-exponent backend. R/S: nontrivial classification; verify FE_INVALID and signed-zero outcomes.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/fclrexcpt.c`
P: Implements `feclearexcept` for x87+SSE. K: masks by `FE_ALL_EXCEPT`, edits `fenv_t.__status_word` and MXCSR. D: `fnstenv/fldenv`, `stmxcsr/ldmxcsr`. I: fenv flag management API. R/S: must keep x87 and SSE in sync; race/thread assumptions rely on per-thread FP state.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/fedisblxcpt.c`
P: `fedisableexcept` masks traps on x87 and SSE. K: invert logic on x87 control word, MXCSR mask shift by 7, returns old enabled set. D: fenv constants + inline asm helpers. I: GNU extension trap control. R/S: bit-shift mapping errors would desync units; check FE_DENORM expectations.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/feenablxcpt.c`
P: `feenableexcept` un-masks requested traps on x87/SSE. K: `new_exc &= ~excepts`, `mxcsr &= ~(excepts<<7)`. D: same as disable path. I: enables synchronous FP exceptions. R/S: enabling traps can break callers unexpectedly; ABI contract is GNU-specific.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/fegetenv.c`
P: Save current floating environment into `fenv_t`. K: `fnstenv` then immediate `fldenv` restore side effect, captures MXCSR separately. D: x87 env instructions + inline asm helpers. I: backend for `fegetenv`. R/S: relies on exact struct layout and fnstenv side-effect knowledge.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/fegetexcept.c`
P: Returns currently enabled trap mask. K: reads x87 control word and inverts with `FE_ALL_EXCEPT`. D: `fstcw`. I: lightweight query API. R/S: ignores possible SSE divergence by design.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/fegetmode.c`
P: Gets control modes (`femode_t`) from x87 and MXCSR. K: `_FPU_GETCW`, `stmxcsr`. D: `fpu_control.h`, inline asm helpers. I: mode-only snapshot API. R/S: preserves mode, not flags/exceptions.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/fegetround.c`
P: Returns rounding mode from x87 control word. K: mask `0xc00`; notes SSE should match. D: `fnstcw`. I: standard `fegetround`. R/S: if x87/SSE disagree, API cannot report mismatch.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/feholdexcpt.c`
P: `feholdexcept`: save env, clear flags, mask traps. K: `fnstenv`, `fnclex`, MXCSR transform `(old|0x1f80)&~0x3f`. D: x87 + SSE control semantics. I: temporary non-stop FP region setup. R/S: MXCSR constant assumptions should be reviewed against ISA docs.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/fesetenv.c`
P: Installs full environment, with special handling for `FE_DFL_ENV`/`FE_NOMASK_ENV`. K: `FE_ALL_EXCEPT_X86`, control-word/mxcsr recomposition, clears EIP/selector/opcode fields. D: fenv struct internals, `_FPU_EXTENDED`. I: core environment restore path. R/S: high-risk compatibility logic; strict dependence on x86 fenv layout and denorm-mask policy.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/fesetexcept.c`
P: Sets exception flags in MXCSR. K: ORs `excepts & FE_ALL_EXCEPT`. D: SSE MXCSR helpers only. I: direct flag-raise helper (non-trapping). R/S: x87 flags not updated here; behavior relies on combined test logic elsewhere.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/fesetmode.c`
P: Installs control modes (not flags), preserving SSE exception flags. K: `FE_DFL_MODE` handling, `_FPU_SETCW`, MXCSR merge with preserved low bits. D: `femode_t`, fpu_control. I: mode restore API. R/S: subtle mask math; verify FE_DENORM and rounding propagation.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/fesetround.c`
P: Sets rounding mode on x87 and SSE. K: validate `round` bits, x87 `fldcw`, MXCSR `round<<3`. D: inline asm helpers. I: standard `fesetround`. R/S: wrong constant mapping causes divergence; tests should include all four modes.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/feupdateenv.c`
P: Restores env then re-raises saved exceptions. K: merges x87 status + MXCSR flags, calls `__fesetenv` then `__feraiseexcept`, versioned symbols compatibility. D: shlib compat macros, internal aliases. I: canonical update-and-raise API with ABI version glue. R/S: ordering is critical for standards compliance.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/fgetexcptflg.c`
P: Saves selected exception flags into `fexcept_t`. K: OR x87 status and MXCSR, mask by `excepts & FE_ALL_EXCEPT`. D: x87 + SSE read helpers. I: flag snapshot primitive. R/S: merged-source design means callers cannot know which unit set flag.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/fraiseexcpt.c`
P: Raises requested exceptions in controlled order. K: scalar invalid/divzero via `divss`, overflow/underflow/inexact by editing x87 status and `fwait`. D: fenv internals, inline asm. I: internal/external `feraiseexcept` backend. R/S: TODO comments note SSE-only raising gaps; potential unit divergence.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/fsetexcptflg.c`
P: Restores selected exception flags from saved value. K: clear in x87 when needed, set/clear in MXCSR via xor-mask trick. D: `fnstenv/fldenv`, MXCSR helpers. I: complements `fegetexceptflag`. R/S: intentional asymmetric set behavior (prefer SSE for set) is subtle; document for maintainers.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/ftestexcept.c`
P: Tests raised exceptions. K: OR x87 status and MXCSR, mask by request and FE_ALL_EXCEPT. D: status/MXCSR readers. I: standard `fetestexcept`. R/S: merged view may hide source-unit mismatch.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/math-tests-arch.h`
P: Arch-gates math tests for AVX/AVX2/AVX512F. K: `CHECK_ARCH_EXT` macros and fallback include to generic header. D: CPU feature macros. I: avoids false failures on unsupported hardware. R/S: compile-time `REQUIRE_*` must align with test build variants.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/math-tests-snan.h`
P: Declares sNaN test capability per type. K: enables float/double/ldouble; float128 gated by GCC >=7. D: compiler feature macro `__GNUC_PREREQ`. I: test expectation configuration. R/S: compiler-version sensitivity for float128.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/math-use-builtins-sqrt.h`
P: Selects compiler builtins usage for sqrt family. K: builtin on float/double only; disabled for long double/float128. D: compile-time config include chain. I: influences generic math implementation selection. R/S: performance/precision tradeoffs across types.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/math-use-builtins-trunc.h`
P: Controls trunc builtin usage, SSE4.1-dependent for float/double. K: `__SSE4_1__` gate; ldouble/float128 disabled. D: compiler predefined macros. I: dispatch hint for generic trunc code. R/S: build flags change code paths significantly.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/math_ldbl.h`
P: Bit-manipulation helpers for x87 80-bit `long double`. K: `ieee_long_double_shape_type`, GET/SET macros, inline `__issignalingl`. D: struct layout assumptions, integer ops. I: shared low-level utilities for long-double math/classification. R/S: endian/layout coupling; fragile if ABI changes.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/printf_fphex.c`
P: x86 80-bit specific `%a/%A` formatting hooks for `printf`. K: `PRINT_FPHEX_LONG_DOUBLE`, explicit leading bit handling, denorm bias logic. D: `union ieee854_long_double`, generic `stdio-common/printf_fphex.c`. I: architecture override for hex float formatting correctness. R/S: formatting edge cases for denormals and exponent sign; ensure consistency with C99.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_atanl.c`
P: Reuses i386 `atanl`. K: include redirect. D: i386 source. I: shared long-double atan path. R/S: inspect origin for numeric guarantees.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_expm1l.S`
P: Instantiates `expm1l` from `e_expl.S`. K: `USE_AS_EXPM1L`. D: shared exponential assembly template. I: avoids duplicate long-double expm1 logic. R/S: relies on expm1-specific branches in template.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_finitel.S`
P: Implements finite check for long double via exponent bits. K: mask/add/shift integer trick in `%eax`, aliases `finitel`. D: ABI stack layout of `long double`. I: classification helper. R/S: bit-hack readability low; verify against NaN/Inf encodings.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_isinfl.c`
P: Reuses i386 `isinfl`. K: include redirect. D: i386 FPU source. I: shared long-double infinity test. R/S: inherited behavior.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_llrint.S`
P: fast `llrint` (and `lrint` on LP64) using SSE2 conversion. K: `cvtsd2si`, aliases for double variants. D: SysV x86_64 ABI in XMM0. I: scalar rounding primitive. R/S: overflow/invalid exceptions delegated to hardware semantics.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_llrintf.S`
P: fast `llrintf`/`lrintf` using SSE conversion. K: `cvtss2si`; alias macros (note file appears to alias via `__llrint` name macro pattern). D: ABI + alias headers. I: float rounding primitive. R/S: verify alias macro expansion carefully.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_llrintl.S`
P: `llrintl` via x87 `fistpll`. K: loads long double from stack, stores to local, alias to `lrintl`. D: x87 conversion and waiting. I: long-double rounding primitive. R/S: x87 exception behavior/range handling should be validated.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_log1pl.S`
P: x87 `log1pl` using `fyl2xp1` near zero and fallback `fyl2x`. K: `limit` constant, special-case NaN/Inf path. D: x87 status checks and constants. I: long-double log1p backend. R/S: threshold and sign/Inf branching critical for precision.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_logbl.c`
P: Reuses i386 `logbl`. K: include redirect. D: i386 source. I: shared long-double exponent extraction path. R/S: inherited implementation constraints.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_lrint.S`
P: placeholder noting implementation provided by `s_llrint.S`. K: no code. D: build aliasing arrangement. I: avoids duplicate assembly. R/S: ensure symbol coverage via strong aliases in llrint file.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_lrintf.S`
P: placeholder; see `s_llrintf.S`. K: no code. D: alias setup. I: delegation only. R/S: same as above.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_lrintl.S`
P: placeholder; see `s_llrintl.S`. K: no code. D: alias setup. I: delegation only. R/S: same as above.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_nearbyintl.S`
P: Implements `nearbyintl` while suppressing inexact trap side-effects. K: save env with `fnstenv`, `frndint`, edits saved status low bit then restores env. D: x87 environment layout. I: long-double nearbyint API backend. R/S: manual env bit twiddling is subtle; verify against all rounding modes.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_nextafterl.c`
P: Reuses i386 `nextafterl`. K: include redirect. D: i386 source. I: shared adjacent-representable logic. R/S: inherited denorm and exception behavior.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_nexttoward.c`
P: Reuses i386 `nexttoward`. K: include redirect. D: i386 source. I: shared nexttoward double backend. R/S: inherited edge-case logic.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_nexttowardf.c`
P: Reuses i386 `nexttowardf`. K: include redirect. D: i386 source. I: shared float backend. R/S: inherited edge-case logic.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_rintl.c`
P: Reuses i386 `rintl`. K: include redirect. D: i386 source. I: shared long-double round-to-integral implementation. R/S: inherited behavior.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_scalbnl.S`
P: `scalbnl` via x87 `fscale` after loading integer exponent. K: `fildl` from `%edi`, `fscale`, pop scale factor. D: x87 instruction semantics. I: simple long-double exponent scaling primitive. R/S: relies on x87 rounding/overflow semantics.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_signbit.S`
P: signbit for double using SSE register mask extraction. K: `pmovmskb` and `0x80` mask. D: x86_64 ABI (arg in `%xmm0`). I: fast classification helper. R/S: assumes canonical arg placement; no NaN special handling needed.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_signbitf.S`
P: signbit for float using SSE mask extraction. K: `pmovmskb` + `0x8`. D: x86_64 ABI. I: float classification helper. R/S: same as double variant.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/s_significandl.c`
P: Reuses i386 `significandl`. K: include redirect. D: i386 source. I: shared legacy significand API backend. R/S: inherited behavior.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_acos2_core.S`
P: Defines `_ZGVbN2v_acos` vector wrapper (SSE2 width-2 doubles). K: `WRAPPER_IMPL_SSE2 acos`, optional hidden def. D: `svml_d_wrapper_impl.h`. I: libmvec exported ABI entry. R/S: wrapper correctness depends on macro implementation and scalar fallback.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_acos4_core.S`
P: AVX2 wrapper `_ZGVdN4v_acos` calling narrower implementation. K: `WRAPPER_IMPL_AVX _ZGVbN2v_acos`. D: wrapper macro header. I: width-4 ABI symbol. R/S: section placement `.text.avx2` must match dispatch/link rules.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_acos4_core_avx.S`
P: AVX ABI wrapper `_ZGVcN4v_acos`. K: `WRAPPER_IMPL_AVX` to `_ZGVbN2v_acos`. D: wrapper macros. I: AVX calling-form symbol variant. R/S: symbol set must stay aligned with `Versions`.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_acos8_core.S`
P: AVX-512 wrapper `_ZGVeN8v_acos`. K: `WRAPPER_IMPL_AVX512 _ZGVdN4v_acos`. D: wrapper macros, evex section. I: width-8 symbol for highest ISA tier. R/S: requires proper runtime dispatch and feature gating.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_acosh2_core.S`
P: SSE2 vector wrapper for `acosh`. K: `_ZGVbN2v_acosh`, `WRAPPER_IMPL_SSE2 acosh`. D: wrapper macros. I: base libmvec acosh entry. R/S: same wrapper-delegation caveats.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_acosh4_core.S`
P: AVX2 wrapper for `acosh`. K: `_ZGVdN4v_acosh` -> `_ZGVbN2v_acosh`. D: wrapper macros. I: AVX2-width symbol. R/S: symbol/version alignment required.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_acosh4_core_avx.S`
P: AVX ABI wrapper variant for `acosh`. K: `_ZGVcN4v_acosh`. D: wrapper macros. I: alternate ABI symbol family. R/S: maintain consistency across b/c/d/e tiers.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_acosh8_core.S`
P: AVX512 wrapper for `acosh`. K: `_ZGVeN8v_acosh` -> `_ZGVdN4v_acosh`. D: wrapper macros. I: top-tier vector ABI entry. R/S: CPU-feature misuse leads to SIGILL without dispatch.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_asin2_core.S`
P: SSE2 wrapper for `asin`. K: `_ZGVbN2v_asin`. D: wrapper macros. I: base vector asin symbol. R/S: standard wrapper risks.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_asin4_core.S`
P: AVX2 wrapper for `asin`. K: `_ZGVdN4v_asin` delegates to bN2 symbol. D: wrapper macros. I: width-4 symbol. R/S: ensure dispatch path exists.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_asin4_core_avx.S`
P: AVX ABI wrapper for `asin`. K: `_ZGVcN4v_asin`. D: wrapper macros. I: ABI completeness. R/S: avoid symbol drift.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_asin8_core.S`
P: AVX512 wrapper for `asin`. K: `_ZGVeN8v_asin` -> `_ZGVdN4v_asin`. D: wrapper macros. I: highest-width asin entry. R/S: same as other AVX512 wrappers.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_asinh2_core.S`
P: SSE2 wrapper for `asinh`. K: `_ZGVbN2v_asinh`. D: wrapper macros. I: base vector asinh symbol. R/S: wrapper-only file; algorithm elsewhere.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_asinh4_core.S`
P: AVX2 wrapper for `asinh`. K: `_ZGVdN4v_asinh` delegates to bN2. D: wrapper macros. I: width-4 symbol. R/S: maintain hidden defs when non-multiarch.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_asinh4_core_avx.S`
P: AVX ABI wrapper for `asinh`. K: `_ZGVcN4v_asinh`. D: wrapper macros. I: intermediate ABI symbol. R/S: same consistency concerns.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_asinh8_core.S`
P: AVX512 wrapper for `asinh`. K: `_ZGVeN8v_asinh` -> `_ZGVdN4v_asinh`. D: wrapper macros. I: top-tier vector entry. R/S: feature gating required.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_atan22_core.S`
P: SSE2 wrapper for binary `atan2` vector call. K: `_ZGVbN2vv_atan2`, `WRAPPER_IMPL_SSE2_ff`. D: wrapper macros supporting two-input signatures. I: base atan2 vector ABI symbol. R/S: argument-lane ordering must match macro contract.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_atan24_core.S`
P: AVX2 wrapper for vector `atan2`. K: `_ZGVdN4vv_atan2` -> `_ZGVbN2vv_atan2`, `_ff` macro. D: wrapper macros. I: width-4 binary-op symbol. R/S: ensure ff variant used (not unary macro).

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_atan24_core_avx.S`
P: AVX ABI wrapper for `atan2`. K: `_ZGVcN4vv_atan2`. D: wrapper macros. I: ABI variant completeness. R/S: naming must match version script exactly.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_atan28_core.S`
P: AVX512 wrapper for `atan2`. K: `_ZGVeN8vv_atan2` -> `_ZGVdN4vv_atan2`. D: wrapper macros. I: highest-width binary-op symbol. R/S: dispatch safety.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_atan2_core.S`
P: SSE2 wrapper for unary `atan`. K: `_ZGVbN2v_atan`. D: wrapper macros. I: base unary atan vector symbol. R/S: straightforward wrapper.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_atan4_core.S`
P: AVX2 wrapper for `atan`. K: `_ZGVdN4v_atan`. D: wrapper macros. I: width-4 symbol. R/S: same wrapper consistency concerns.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_atan4_core_avx.S`
P: AVX ABI wrapper for `atan`. K: `_ZGVcN4v_atan`. D: wrapper macros. I: alternate ABI entry. R/S: symbol/version coupling.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_atan8_core.S`
P: AVX512 wrapper for `atan`. K: `_ZGVeN8v_atan`. D: wrapper macros. I: top width symbol. R/S: runtime ISA checks required.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_atanh2_core.S`
P: SSE2 wrapper for `atanh`. K: `_ZGVbN2v_atanh`. D: wrapper macros. I: base vector symbol. R/S: wrapper-only.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_atanh4_core.S`
P: AVX2 wrapper for `atanh`. K: `_ZGVdN4v_atanh`. D: wrapper macros. I: width-4 symbol. R/S: consistency with `Versions`.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_atanh4_core_avx.S`
P: AVX ABI wrapper for `atanh`. K: `_ZGVcN4v_atanh`. D: wrapper macros. I: ABI variant. R/S: symbol drift risk.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_atanh8_core.S`
P: AVX512 wrapper for `atanh`. K: `_ZGVeN8v_atanh`. D: wrapper macros. I: top-tier entry. R/S: feature-gated execution.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_cbrt2_core.S`
P: SSE2 wrapper for `cbrt`. K: `_ZGVbN2v_cbrt`. D: wrapper macros. I: vector cbrt base symbol. R/S: wrapper contract.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_cbrt4_core.S`
P: AVX2 wrapper for `cbrt`. K: `_ZGVdN4v_cbrt`. D: wrapper macros. I: width-4 symbol. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_cbrt4_core_avx.S`
P: AVX ABI wrapper for `cbrt`. K: `_ZGVcN4v_cbrt`. D: wrapper macros. I: ABI variant symbol. R/S: version-script lockstep.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_cbrt8_core.S`
P: AVX512 wrapper for `cbrt`. K: `_ZGVeN8v_cbrt`. D: wrapper macros. I: width-8 symbol. R/S: dispatch safety.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_cos2_core.S`
P: SSE2 wrapper for `cos`. K: `_ZGVbN2v_cos`. D: wrapper macros. I: long-lived base libmvec symbol (GLIBC_2.22). R/S: ABI stability critical.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_cos4_core.S`
P: AVX2 wrapper for `cos`. K: `_ZGVdN4v_cos`. D: wrapper macros. I: width-4 symbol. R/S: consistency with export set.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_cos4_core_avx.S`
P: AVX ABI wrapper for `cos`. K: `_ZGVcN4v_cos`. D: wrapper macros. I: ABI variant. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_cos8_core.S`
P: AVX512 wrapper for `cos`. K: `_ZGVeN8v_cos`. D: wrapper macros. I: width-8 symbol. R/S: feature checks needed.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_cosh2_core.S`
P: SSE2 wrapper for `cosh`. K: `_ZGVbN2v_cosh`. D: wrapper macros. I: base symbol. R/S: wrapper-only dependency.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_cosh4_core.S`
P: AVX2 wrapper for `cosh`. K: `_ZGVdN4v_cosh`. D: wrapper macros. I: width-4 symbol. R/S: as above.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_cosh4_core_avx.S`
P: AVX ABI wrapper for `cosh`. K: `_ZGVcN4v_cosh`. D: wrapper macros. I: ABI variant. R/S: naming/version consistency.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_cosh8_core.S`
P: AVX512 wrapper for `cosh`. K: `_ZGVeN8v_cosh`. D: wrapper macros. I: top-tier symbol. R/S: SIGILL risk without dispatch.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_erf2_core.S`
P: SSE2 wrapper for `erf`. K: `_ZGVbN2v_erf`. D: wrapper macros. I: vector special-function symbol. R/S: wrapper only.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_erf4_core.S`
P: AVX2 wrapper for `erf`. K: `_ZGVdN4v_erf`. D: wrapper macros. I: width-4 symbol. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_erf4_core_avx.S`
P: AVX ABI wrapper for `erf`. K: `_ZGVcN4v_erf`. D: wrapper macros. I: ABI variant. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_erf8_core.S`
P: AVX512 wrapper for `erf`. K: `_ZGVeN8v_erf`. D: wrapper macros. I: width-8 symbol. R/S: dispatch safety.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_erfc2_core.S`
P: SSE2 wrapper for `erfc`. K: `_ZGVbN2v_erfc`. D: wrapper macros. I: base symbol. R/S: wrapper contract only.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_erfc4_core.S`
P: AVX2 wrapper for `erfc`. K: `_ZGVdN4v_erfc`. D: wrapper macros. I: width-4 symbol. R/S: consistency with tests.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_erfc4_core_avx.S`
P: AVX ABI wrapper for `erfc`. K: `_ZGVcN4v_erfc`. D: wrapper macros. I: ABI variant. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_erfc8_core.S`
P: AVX512 wrapper for `erfc`. K: `_ZGVeN8v_erfc`. D: wrapper macros. I: top-tier symbol. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_exp102_core.S`
P: SSE2 wrapper for `exp10`. K: `_ZGVbN2v_exp10`. D: wrapper macros. I: base exp10 vector symbol. R/S: must match GLIBC_2.35 exports.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_exp104_core.S`
P: AVX2 wrapper for `exp10`. K: `_ZGVdN4v_exp10`. D: wrapper macros. I: width-4 symbol. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_exp104_core_avx.S`
P: AVX ABI wrapper for `exp10`. K: `_ZGVcN4v_exp10`. D: wrapper macros. I: ABI variant. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_exp108_core.S`
P: AVX512 wrapper for `exp10`. K: `_ZGVeN8v_exp10`. D: wrapper macros. I: top-tier symbol. R/S: dispatch gating.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_exp22_core.S`
P: SSE2 wrapper for `exp2`. K: `_ZGVbN2v_exp2`. D: wrapper macros. I: base exp2 vector symbol. R/S: wrapper-only risk.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_exp24_core.S`
P: AVX2 wrapper for `exp2`. K: `_ZGVdN4v_exp2`. D: wrapper macros. I: width-4 symbol. R/S: symbol alignment.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_exp24_core_avx.S`
P: AVX ABI wrapper for `exp2`. K: `_ZGVcN4v_exp2`. D: wrapper macros. I: ABI variant. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_exp28_core.S`
P: AVX512 wrapper for `exp2`. K: `_ZGVeN8v_exp2`. D: wrapper macros. I: width-8 symbol. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_exp2_core.S`
P: SSE2 wrapper for `exp`. K: `_ZGVbN2v_exp`. D: wrapper macros. I: core libmvec exp symbol. R/S: high ABI visibility.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_exp4_core.S`
P: AVX2 wrapper for `exp`. K: `_ZGVdN4v_exp`. D: wrapper macros. I: width-4 exp entry. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_exp4_core_avx.S`
P: AVX ABI wrapper for `exp`. K: `_ZGVcN4v_exp`. D: wrapper macros. I: ABI variant. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_exp8_core.S`
P: AVX512 wrapper for `exp`. K: `_ZGVeN8v_exp`. D: wrapper macros. I: top-tier exp symbol. R/S: runtime dispatch quality matters.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_exp_data.S`
P: Large constant table for vector `exp` approximation/reduction. K: `__svml_dexp_data`, lookup table of `2^(j/2^K)`, range/poly constants, masks. D: `svml_d_exp_data.h` offsets/macros. I: data backbone consumed by real exp kernels/wrappers. R/S: offset mismatches are catastrophic; any edit must preserve exact layout.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_exp_data.h`
P: Defines offsets/macros ensuring `svml_d_exp_data.S` layout integrity. K: `__db*` offsets, `double_vector`/`float_vector` macros with `.err` guards. D: assembler preprocessing. I: compile-time structural verification for exp tables. R/S: changing one offset requires full-table recomputation.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_expm12_core.S`
P: SSE2 wrapper for `expm1`. K: `_ZGVbN2v_expm1`. D: wrapper macros. I: base vector expm1 symbol. R/S: wrapper-only.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_expm14_core.S`
P: AVX2 wrapper for `expm1`. K: `_ZGVdN4v_expm1`. D: wrapper macros. I: width-4 symbol. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_expm14_core_avx.S`
P: AVX ABI wrapper for `expm1`. K: `_ZGVcN4v_expm1`. D: wrapper macros. I: ABI variant. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_expm18_core.S`
P: AVX512 wrapper for `expm1`. K: `_ZGVeN8v_expm1`. D: wrapper macros. I: top-tier symbol. R/S: dispatch gating.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_hypot2_core.S`
P: SSE2 wrapper for binary `hypot`. K: `_ZGVbN2vv_hypot`, `_ff` macro. D: wrapper macros. I: base vector hypot symbol. R/S: two-arg lane semantics must stay correct.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_hypot4_core.S`
P: AVX2 wrapper for `hypot`. K: `_ZGVdN4vv_hypot`. D: wrapper macros. I: width-4 symbol. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_hypot4_core_avx.S`
P: AVX ABI wrapper for `hypot`. K: `_ZGVcN4vv_hypot`. D: wrapper macros. I: ABI variant. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_hypot8_core.S`
P: AVX512 wrapper for `hypot`. K: `_ZGVeN8vv_hypot`. D: wrapper macros. I: top-tier symbol. R/S: feature-gate required.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log102_core.S`
P: SSE2 wrapper for `log10`. K: `_ZGVbN2v_log10`. D: wrapper macros. I: vector log10 base entry. R/S: wrapper-only.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log104_core.S`
P: AVX2 wrapper for `log10`. K: `_ZGVdN4v_log10`. D: wrapper macros. I: width-4 symbol. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log104_core_avx.S`
P: AVX ABI wrapper for `log10`. K: `_ZGVcN4v_log10`. D: wrapper macros. I: ABI variant. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log108_core.S`
P: AVX512 wrapper for `log10`. K: `_ZGVeN8v_log10`. D: wrapper macros. I: top-tier symbol. R/S: dispatch safety.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log1p2_core.S`
P: SSE2 wrapper for `log1p`. K: `_ZGVbN2v_log1p`. D: wrapper macros. I: vector log1p base entry. R/S: wrapper-only.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log1p4_core.S`
P: AVX2 wrapper for `log1p`. K: `_ZGVdN4v_log1p`. D: wrapper macros. I: width-4 symbol. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log1p4_core_avx.S`
P: AVX ABI wrapper for `log1p`. K: `_ZGVcN4v_log1p`. D: wrapper macros. I: ABI variant. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log1p8_core.S`
P: AVX512 wrapper for `log1p`. K: `_ZGVeN8v_log1p`. D: wrapper macros. I: top-tier symbol. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log22_core.S`
P: SSE2 wrapper for `log2`. K: `_ZGVbN2v_log2`. D: wrapper macros. I: base log2 vector entry. R/S: wrapper-only.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log24_core.S`
P: AVX2 wrapper for `log2`. K: `_ZGVdN4v_log2`. D: wrapper macros. I: width-4 symbol. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log24_core_avx.S`
P: AVX ABI wrapper for `log2`. K: `_ZGVcN4v_log2`. D: wrapper macros. I: ABI variant. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log28_core.S`
P: AVX512 wrapper for `log2`. K: `_ZGVeN8v_log2`. D: wrapper macros. I: top-tier symbol. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log2_core.S`
P: SSE2 wrapper for natural `log`. K: `_ZGVbN2v_log`. D: wrapper macros. I: base vector log symbol. R/S: central ABI exposure.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log4_core.S`
P: AVX2 wrapper for `log`. K: `_ZGVdN4v_log`. D: wrapper macros. I: width-4 symbol. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log4_core_avx.S`
P: AVX ABI wrapper for `log`. K: `_ZGVcN4v_log`. D: wrapper macros. I: ABI variant. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log8_core.S`
P: AVX512 wrapper for `log`. K: `_ZGVeN8v_log`. D: wrapper macros. I: top-tier symbol. R/S: dispatch required.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log_data.S`
P: Large lookup/polynomial/constants table for vector `log` kernels. K: `__svml_dlog_data`, HA/LA tables, polynomial coeffs, masks, infinities/ones/zeros. D: `svml_d_log_data.h` offset guards/macros. I: numerical core data for vector log approximations. R/S: high fragility to alignment/offset edits; treat as generated/validated artifact.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_log_data.h`
P: Offset map and assembler helper macro for `svml_dlog_data`. K: `_Log_*` offsets, `double_vector` with `.err` checks. D: assembler preprocessing. I: enforces binary layout ABI between code and tables. R/S: any table size tweak must update offsets globally.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_pow2_core.S`
P: SSE2 wrapper for binary `pow`. K: `_ZGVbN2vv_pow`, `_ff` macro. D: wrapper macros. I: base vector pow symbol (GLIBC_2.22). R/S: binary-arg wrapper correctness is critical.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_pow4_core.S`
P: AVX2 wrapper for vector `pow`. K: `_ZGVdN4vv_pow` delegates to bN2. D: wrapper macros. I: width-4 symbol. R/S: symbol/version consistency and dispatch.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_pow4_core_avx.S`
P: AVX ABI wrapper for vector `pow`. K: `_ZGVcN4vv_pow`. D: wrapper macros. I: ABI variant symbol. R/S: same.

## `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_pow8_core.S`
P: AVX512 wrapper for vector `pow`. K: `_ZGVeN8vv_pow` -> `_ZGVdN4vv_pow`. D: wrapper macros. I: highest-width pow entry in libmvec. R/S: ISA gating and ABI naming are primary maintenance risks.

