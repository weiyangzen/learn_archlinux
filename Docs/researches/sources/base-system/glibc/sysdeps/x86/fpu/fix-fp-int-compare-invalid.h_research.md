# Research: sources/base-system/glibc/sysdeps/x86/fpu/fix-fp-int-compare-invalid.h

Source group: `group-003221-146cdedcce8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86/fpu/Makefile`
- **Purpose:** x86 FPU-specific build wiring for `math` subdir in glibc/libm.
- **Important symbols/config:** adds `../soft-fp` include path; registers `powl_helper` and `sfp-exceptions` in `libm-support`; enables SSE/x87/fenv/FLT_EVAL tests; per-test CFLAGS force SSE2 vs x87 math modes and `-fexcess-precision=standard`.
- **Dependencies:** glibc test harness, compiler support probes (`have-test-cc-cflags-mfpmath-387`), soft-fp headers.
- **Integration role:** ensures architecture-correct math behavior is compiled and regressions are tested under both SSE and x87 evaluation paths.
- **Risks:** build/test outcomes depend on toolchain flags and CPU model assumptions; mis-set flags can hide precision/exception bugs.
- **Study notes:** this file is the map of “which x86 math edge cases glibc actively guards.”

### `sources/base-system/glibc/sysdeps/x86/fpu/e_sqrtf128.c`
- **Purpose:** `_Float128` sqrt via soft-fp (`__ieee754_sqrtf128`).
- **Important symbols/config:** `FP_DECL_EX`, `FP_UNPACK_Q`, `FP_SQRT_Q`, `FP_PACK_Q`, `FP_HANDLE_EXCEPTIONS`; alias `__sqrtf128`.
- **Dependencies:** `<soft-fp.h>`, `<quad.h>`, x86 `sfp-machine.h` configuration, libm alias macros.
- **Integration role:** provides software implementation where hardware/native path is unsuitable, while preserving IEEE exception behavior.
- **Risks:** correctness depends on soft-fp exception bridging and rounding mode capture.
- **Study notes:** canonical soft-fp call pipeline (init/unpack/op/pack/raise).

### `sources/base-system/glibc/sysdeps/x86/fpu/e_sqrtl.c`
- **Purpose:** x86_64 `long double` sqrt entrypoint.
- **Important symbols/config:** `__ieee754_sqrtl` returns `__builtin_sqrtl(x)`; alias `__sqrtl`.
- **Dependencies:** compiler builtin semantics, libm alias framework.
- **Integration role:** lean architecture override using compiler intrinsic rather than handwritten asm.
- **Risks:** assumes builtin correctly tracks target ABI/rounding/exception semantics.
- **Study notes:** contrast with `_Float128` soft-fp path; this one is intentionally minimal.

### `sources/base-system/glibc/sysdeps/x86/fpu/fenv_private.h`
- **Purpose:** x86 private floating-point environment helpers for libm (SSE + x87), including context-aware round-mode utilities.
- **Important symbols/config:** large inline API family `libc_fehold*`, `libc_feset*`, `libc_feupdate*`, `libc_fereset*`; compile-time dispatch via `__SSE_MATH__`/`__SSE2_MATH__`; `HAVE_RM_CTX`; `_Float128` special handling on x86_64.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`, `math-inline-asm.h`, default fallback helpers from included next `fenv_private.h`.
- **Integration role:** core glue used by math functions that temporarily alter rounding/exception state safely.
- **Risks:** direct control-word/mxcsr manipulation is subtle; wrong masking/restoration can lose exceptions or mis-set rounding; 32-bit vs 64-bit layout differences are fragile.
- **Study notes:** key file for understanding glibc’s SSE/x87 dual-state model and why context structs track “updated_status.”

### `sources/base-system/glibc/sysdeps/x86/fpu/fix-fp-int-compare-invalid.h`
- **Purpose:** compile-time workaround switch for old GCC ordered/unordered compare bug.
- **Important symbols/config:** `FIX_COMPARE_INVALID` set to `1` if GCC < 8.
- **Dependencies:** `__GNUC_PREREQ`.
- **Integration role:** lets math code conditionally compensate for missing invalid exceptions in FP-int compares.
- **Risks:** version-gated behavior can diverge across toolchains.
- **Study notes:** tiny header, but tied to a real historical compiler bug (GCC PR52451).

### `sources/base-system/glibc/sysdeps/x86/fpu/math-barriers.h`
- **Purpose:** force/limit FP expression evaluation and optimization reordering.
- **Important symbols/config:** `math_opt_barrier(x)` and `math_force_eval(x)` with SSE2 vs non-SSE2 asm constraints; `_Float128` special-cased.
- **Dependencies:** compiler inline asm constraints and type-compat builtins.
- **Integration role:** used to guarantee exceptions are raised and precision/evaluation timing is controlled.
- **Risks:** wrong constraints can break under specific compilers/ABIs; barrier intent is non-obvious to new readers.
- **Study notes:** essential for exception-sensitive code where normal optimization is too aggressive.

### `sources/base-system/glibc/sysdeps/x86/fpu/math-inline-asm.h`
- **Purpose:** compatibility layer for x86 math inline assembly across GCC/Clang and AVX/non-AVX.
- **Important symbols/config:** `VPREFIX`, `VARGPREFIX`, `VROUND_ARG`; helpers `trunc*_inline_asm`, `stmxcsr_inline_asm`, `ldmxcsr_inline_asm`, `divss_inline_asm`, `fmod*`, `remainder*`.
- **Dependencies:** `<sys/cdefs.h>`, compiler-specific asm dialect quirks.
- **Integration role:** shared low-level primitives used by fenv/math implementations.
- **Risks:** cross-compiler asm syntax drift; fallback paths use x87 loops (`fprem/fprem1`) that are tricky.
- **Study notes:** this header centralizes portability hacks to keep call sites cleaner.

### `sources/base-system/glibc/sysdeps/x86/fpu/math_private.h`
- **Purpose:** x86 private inline math augmentations layered atop generic `math_private.h`.
- **Important symbols/config:** inline `__ieee754_atan2l` via `fpatan`; `__trunc`/`__truncf` select builtin vs SSE4.1 asm helper.
- **Dependencies:** `math-inline-asm.h`, generic `math_private.h`, feature macros (`HAVE_X86_INLINE_TRUNC`, `__SSE4_1__`).
- **Integration role:** architecture-tuned hot-path helpers used by libm internals.
- **Risks:** mixed builtin/asm strategy can vary by compiler capability.
- **Study notes:** shows glibc pattern: include generic then override/add x86-specific fast paths.

### `sources/base-system/glibc/sysdeps/x86/fpu/nan-pseudo-number.h`
- **Purpose:** detect x86 pseudo-number forms and signaling status.
- **Important symbols/config:** `is_pseudo_signaling(exi, hxi)` treating x86 pseudo numbers as signaling.
- **Dependencies:** bit layout of x86 extended precision encoding.
- **Integration role:** supports correct NaN/pseudo handling in classification/exception logic.
- **Risks:** tightly tied to bit conventions; misuse outside expected encoding would misclassify.
- **Study notes:** useful companion to `s_fpclassifyl.c` pseudo-normal handling.

### `sources/base-system/glibc/sysdeps/x86/fpu/powl_helper.c`
- **Purpose:** high-precision helper for `powl` on x86 using extra-precision logarithm/exponential decomposition.
- **Important symbols/config:** tables `powl_log_table`, `log2e_hi/lo`; `acc_split`; extensive range reduction/splitting; x87 ops (`fyl2xp1`, `f2xm1`, `fscale`); sign handling for negative bases with integer-exponent checks.
- **Dependencies:** `math_private.h`, long-double word macros, x87 behavior, `math_check_force_underflow`.
- **Integration role:** critical numerical core for `powl` accuracy/exception semantics.
- **Risks:** numerically delicate; many manual split/roundoff compensations; wrong bit-manipulation can silently degrade ulp bounds.
- **Study notes:** one of the densest files; read alongside algorithm comments and test coverage for edge cases (huge exponents, near-1 bases, negative base parity).

### `sources/base-system/glibc/sysdeps/x86/fpu/s_ceill.c`
- **Purpose:** `ceill` implementation via shared x87 nearest-int template.
- **Important symbols/config:** sets `FUNC=__ceill`, `TYPE=long double`, `FE_OPTION=FE_UPWARD`; includes `s_nearestint_387_template.c`.
- **Dependencies:** template and fenv private helpers.
- **Integration role:** one of several mode-specific wrappers generated from the same core rounding template.
- **Risks:** correctness inherits template’s environment save/restore logic.
- **Study notes:** thin specialization file; real behavior is in template.

### `sources/base-system/glibc/sysdeps/x86/fpu/s_ffma.c`
- **Purpose:** implement `ffma`: fused multiply-add in `double` then narrow to `float`.
- **Important symbols/config:** `NARROW_FMA_ROUND_TO_ODD(...)`; macro overrides to force default dual-state fenv helpers when `__FP_FAST_FMA` absent.
- **Dependencies:** `math-narrow.h`, fenv helper macro contracts, compiler fast-FMA configuration.
- **Integration role:** ensures correctly rounded narrowing semantics and exception handling despite varying backend (SSE vs x87).
- **Risks:** tricky cross-state exception behavior; macro indirection makes flow hard to trace.
- **Study notes:** key example of glibc guarding semantics when backend execution unit is not fixed.

### `sources/base-system/glibc/sysdeps/x86/fpu/s_floorl.c`
- **Purpose:** `floorl` via x87 nearest-int template.
- **Important symbols/config:** `FE_OPTION=FE_DOWNWARD`.
- **Dependencies:** shared template.
- **Integration role:** same template pattern as `ceill`/`truncl`.
- **Risks:** template-level risks.
- **Study notes:** wrapper-only file.

### `sources/base-system/glibc/sysdeps/x86/fpu/s_fpclassifyl.c`
- **Purpose:** classify `long double` values for x86 extended format.
- **Important symbols/config:** uses `GET_LDOUBLE_WORDS`; explicitly handles pseudo-normals as `FP_NAN`.
- **Dependencies:** `math_private.h` bit macros, x86 long-double layout.
- **Integration role:** foundational classification used broadly by libm behavior checks.
- **Risks:** format-specific bit assumptions; pseudo categories are architecture quirks.
- **Study notes:** clarifies glibc policy: pseudo-zero/infinity/un-normal are treated like NaNs.

### `sources/base-system/glibc/sysdeps/x86/fpu/s_isnanl.c`
- **Purpose:** branch-light x87 `isnanl` implementation, including pseudo-normal detection.
- **Important symbols/config:** bitwise logic on exponent/significand words; returns true for NaN and pseudo-normal patterns.
- **Dependencies:** `math_private.h` macros, x86 long-double representation.
- **Integration role:** low-level predicate backing public `isnanl`.
- **Risks:** dense bit hacks are maintenance-sensitive; easy to regress with representation changes.
- **Study notes:** legacy Sun/NetBSD-origin style retained for performance and exact bit semantics.

### `sources/base-system/glibc/sysdeps/x86/fpu/s_nearestint_387_template.c`
- **Purpose:** shared x87 rounding-to-integer core parametrized by function/mode macros.
- **Important symbols/config:** `libc_feholdexcept_setround_387`, `frndint`, manual FE_INVALID preservation for sNaN via status merge, `libc_fesetenv_387`.
- **Dependencies:** `fenv_private.h`, macro-provided `FUNC/TYPE/FE_OPTION`.
- **Integration role:** template for `ceill`, `floorl`, `truncl` (and potentially similar).
- **Risks:** direct status-word manipulation; relies on x87 env struct fields and exact exception semantics.
- **Study notes:** central for understanding why wrappers are tiny and still standards-compliant.

### `sources/base-system/glibc/sysdeps/x86/fpu/s_sincosf_data.c`
- **Purpose:** constant tables for `sinf/cosf/sincosf` polynomial approximation and argument reduction.
- **Important symbols/config:** `__sincosf_table[2]` (second entry encodes negated cosine variant), `__inv_pio4[24]` (4/π bits padded for alignment).
- **Dependencies:** `math_config.h`, `s_sincosf.h`, polynomial structure definitions.
- **Integration role:** data backend for scalar/vectorized trig kernels.
- **Risks:** coefficients are accuracy-critical; any change needs exhaustive ulp testing.
- **Study notes:** pure-data file; pair with polynomial evaluator in `sincosf_poly.h`.

### `sources/base-system/glibc/sysdeps/x86/fpu/s_truncl.c`
- **Purpose:** `truncl` via x87 nearest-int template.
- **Important symbols/config:** `FE_OPTION=FE_TOWARDZERO`.
- **Dependencies:** shared template.
- **Integration role:** wrapper specialization.
- **Risks:** template-level.
- **Study notes:** completes the trio of long-double nearest-int operations in this batch.

### `sources/base-system/glibc/sysdeps/x86/fpu/sfp-exceptions.c`
- **Purpose:** x86_64 soft-fp exception materialization for `_Float128` when `HAVE_SFP_HANDLE_EXCEPTIONS` is absent.
- **Important symbols/config:** `__sfp_handle_exceptions(int _fex)`; raises INVALID/DIVZERO/INEXACT via forced divisions; sets DENORM/OVERFLOW/UNDERFLOW by editing x87 env status + `fwait`.
- **Dependencies:** `soft-fp.h` exception bits, `fenv_t` layout, SSE vs x87 asm constraints.
- **Integration role:** bridges soft-fp logical exception flags into architectural FP status/traps.
- **Risks:** fenv layout and x87 env ops are highly ABI-sensitive; split strategy across generated divide vs status-word set is subtle.
- **Study notes:** important counterpart to `FP_HANDLE_EXCEPTIONS` hook in `sfp-machine.h`.

### `sources/base-system/glibc/sysdeps/x86/fpu/sfp-machine.h`
- **Purpose:** x86 soft-fp machine configuration (trimmed/adapted for glibc sqrtf128 path).
- **Important symbols/config:** word types/sizes by ABI, mul/div meat macros, NaN selection policy, exception bit constants, rounding mode extraction, `FP_HANDLE_EXCEPTIONS` hook to `__sfp_handle_exceptions`.
- **Dependencies:** soft-fp framework contracts, `math-inline-asm.h`, GCC modes/types, x87/SSE control semantics.
- **Integration role:** defines architecture semantics used by soft-fp operations in this subtree.
- **Risks:** one of the most correctness-critical config headers; mistakes affect all soft-fp arithmetic/NaN/exception behavior.
- **Study notes:** read with `e_sqrtf128.c` to see declaration macros expand into concrete behavior.

### `sources/base-system/glibc/sysdeps/x86/fpu/sincosf_poly.h`
- **Purpose:** polynomial evaluation helpers and types for sinf/cosf/sincosf.
- **Important symbols/config:** vector typedefs (`v2df_t`, optional `v4sf_t`), `v2df_to_sf`, `sincos_t`, `sincosf_poly`, `sinf_poly`; SSE2-specific conversion intrinsic path.
- **Dependencies:** compiler vector extensions and SSE2 intrinsics/builtins.
- **Integration role:** computational kernel used with coefficient tables from `s_sincosf_data.c`.
- **Risks:** vector/scalar path divergence can produce subtle accuracy differences.
- **Study notes:** good entry point for understanding glibc’s mixed scalar-vector polynomial style.

### `sources/base-system/glibc/sysdeps/x86/fpu/test-fenv-clear-sse.c`
- **Purpose:** regression test for bug 19181: `fesetenv(FE_DFL_ENV/FE_NOMASK_ENV)` should clear exceptions in SSE path.
- **Important symbols/config:** runtime SSE2 capability check via CPUID; `CHECK_CAN_TEST` gate; includes shared `test-fenv-clear-main.c`.
- **Dependencies:** CPUID support, shared test body.
- **Integration role:** architecture-conditional execution of common fenv-clear validation.
- **Risks:** skipped on unsupported CPUs; only validates path exercised by compile flags and runtime hardware.
- **Study notes:** pattern: thin arch wrapper + shared generic test body.

### `sources/base-system/glibc/sysdeps/x86/fpu/test-fenv-sse-2.c`
- **Purpose:** detailed SSE-state fenv regression tests for bug 16068.
- **Important symbols/config:** direct MXCSR bit manipulations/checks for FZ, DAZ, DM, DE across `fegetenv/fesetenv/FE_NOMASK_ENV/FE_DFL_ENV`.
- **Dependencies:** CPU feature framework, `math-inline-asm.h`, test support macros.
- **Integration role:** ensures nonstandard but relevant MXCSR bits are preserved/restored per glibc policy.
- **Risks:** assumes specific expectations for denormal mask/exception behavior beyond standard FE subset.
- **Study notes:** valuable for policy clarity on how glibc treats DAZ/FZ/DM/DE during env operations.

### `sources/base-system/glibc/sysdeps/x86/fpu/test-fenv-sse.c`
- **Purpose:** regression test for bug 16064: floating-point environment operations must include SSE rounding state.
- **Important symbols/config:** checks rounding restoration effects using tiny `FLT_MIN` perturbations after `fesetenv`, `feupdateenv`, `feholdexcept`.
- **Dependencies:** CPUID SSE2 detection, standard fenv API, test skeleton.
- **Integration role:** functional behavior test complementing raw-bit tests.
- **Risks:** sensitivity to compiler optimization and expression evaluation settings.
- **Study notes:** behavior-driven check rather than control-register inspection.

### `sources/base-system/glibc/sysdeps/x86/fpu/test-fenv-x87.c`
- **Purpose:** x87-side counterpart for bug 16068; validates control/status word restoration.
- **Important symbols/config:** helpers to get/set CW/SW; tests precision-control restoration, denormal mask restoration, denormal exception restoration across env APIs.
- **Dependencies:** `<fpu_control.h>`, x87 asm env instructions, standard fenv API.
- **Integration role:** verifies glibc preserves x87-specific state correctly, including nonstandard denormal bits.
- **Risks:** direct env writes are architecture-fragile; behavior assumptions may differ across platforms/toolchains.
- **Study notes:** useful for understanding why glibc keeps x87 and SSE pathways explicit.

### `sources/base-system/glibc/sysdeps/x86/fpu/test-flt-eval-method-387.c`
- **Purpose:** instantiate shared FLT_EVAL_METHOD test under x87 math flags.
- **Important symbols/config:** only `#include <test-flt-eval-method.c>`; behavior comes from build flags in Makefile.
- **Dependencies:** shared test source and compile options (`-mfpmath=387`, excess precision flag).
- **Integration role:** ensures evaluation-method expectations for x87 compilation mode.
- **Risks:** all semantics controlled externally by compiler flags.
- **Study notes:** file exists to create a separate test binary/config, not new logic.

### `sources/base-system/glibc/sysdeps/x86/fpu/test-flt-eval-method-sse.c`
- **Purpose:** instantiate shared FLT_EVAL_METHOD test under SSE math flags.
- **Important symbols/config:** include-only wrapper; compiled with SSE options from Makefile.
- **Dependencies:** shared test file and CFLAGS (`-msse2 -mfpmath=sse`).
- **Integration role:** pair with 387 variant to catch mode-dependent evaluation differences.
- **Risks:** same as above; depends on toolchain honoring flags.
- **Study notes:** twin wrapper to separate compilation modes cleanly.

### `sources/base-system/glibc/sysdeps/x86/fpu/test-math-vector-sincos.h`
- **Purpose:** macro wrappers to adapt vector `sincos/sincosf` ABI variants into scalar test-callable forms.
- **Important symbols/config:** `INIT_VEC_PTRS_LOOP`; wrapper macro families `VECTOR_WRAPPER_fFF_2/_3/_4` for different symbol signatures and lane replication patterns.
- **Dependencies:** test harness macros/types (`VEC_TYPE`, `VEC_INT_TYPE`, `INIT_VEC_LOOP`, `TEST_VEC_LOOP`), ABI mangled vector symbols.
- **Integration role:** enables uniform ABI validation across x86_64/x32 vector calling conventions.
- **Risks:** macro-heavy, easy to misuse with wrong `VEC_LEN`/type setup; ABI assumptions are brittle.
- **Study notes:** this is testing infrastructure, not math algorithm code.

