# Research: sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_nearbyintf-generic.S

Source group: `group-003036-dc535839a88a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/Makefile`
- **Purpose:** Declares SPARC32/sparcv9 multiarch math objects to build for `libm`, and a subset (`copysign*`) also for `libc` (needed by `printf` path).
- **Key config/symbols:** `sysdep_calls`, `sysdep_routines`, `libm-sysdep_routines`; `$(sysdep_calls:s_%=m_%)` duplicates internal `s_` implementations as `m_` variants.
- **Dependencies/integration:** Build logic is gated by `ifeq ($(subdir),math)` and depends on glibc math multiarch naming conventions.
- **Risks/study notes:** VIS3 objects require explicit assembler/ISA flags (`-Wa,-Av9d -mvis3`) for `s_fdim*-vis3.c`; missing or mismatched flags would silently break optimized path availability.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_copysign-generic.c`
- **Purpose:** Produces generic double `copysign` backend as `__copysign_generic`.
- **Key symbols/config:** Macro remap `#define __copysign __copysign_generic`; alias macro disabled locally.
- **Dependencies/integration:** Reuses shared IEEE754 core via `sysdeps/ieee754/dbl-64/s_copysign.c`.
- **Risks/study notes:** Include-time macro rewriting is fragile if alias macros/header order changes.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_copysign-vis3.S`
- **Purpose:** VIS3-optimized double `copysign`.
- **Key symbols/config:** `ENTRY(__copysign_vis3)`; sign mask `0x80000000`; bit ops `and/andn/or`; result moved into `%f0/%f1`.
- **Dependencies/integration:** SPARC ABI register conventions and `sysdep.h` entry/exit macros.
- **Risks/study notes:** Correctness depends on precise high/low word handling of double on sparc32 calling convention.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_copysign.c`
- **Purpose:** IFUNC resolver for double `copysign`.
- **Key symbols/config:** `sparc_libm_ifunc_redirected(... hwcap & HWCAP_SPARC_VIS3 ? __copysign_vis3 : __copysign_generic)`.
- **Dependencies/integration:** Uses `sparc-ifunc.h`, `libm-alias-double.h`, `math_ldbl_opt.h`; exports `copysign`; provides `copysignl` compat symbol for `GLIBC_2_0`.
- **Risks/study notes:** Runtime dispatch correctness depends on `hwcap`; compat symbol handling is ABI-sensitive.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_copysignf-generic.c`
- **Purpose:** Produces generic float `copysignf` backend (`__copysignf_generic`).
- **Key symbols/config:** Macro remap and local suppression of auto-alias emission.
- **Dependencies/integration:** Includes shared `sysdeps/ieee754/flt-32/s_copysignf.c`.
- **Risks/study notes:** Same macro/include-order fragility as double generic wrappers.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_copysignf-vis3.S`
- **Purpose:** VIS3 float `copysignf`.
- **Key symbols/config:** `ENTRY(__copysignf_vis3)`; sign transfer by mask `0x80000000`; returns in `%f0`.
- **Dependencies/integration:** SPARC integer-to-float move instruction `movwtos`.
- **Risks/study notes:** Bit-level sign handling must preserve NaN payload/sign semantics expected by libm tests.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_copysignf.c`
- **Purpose:** IFUNC resolver for float `copysignf`.
- **Key symbols/config:** `sparc_libm_ifunc(__copysignf, hwcap & HWCAP_SPARC_VIS3 ? ... )`.
- **Dependencies/integration:** `math.h`, `sparc-ifunc.h`, `libm-alias-float.h`.
- **Risks/study notes:** Alias macros are non-obvious (`libm_alias_float(__copysign, copysign)` style); verify macro expansion when auditing symbol tables.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fabs-generic.c`
- **Purpose:** Generic double `fabs` backend as `__fabs_generic`.
- **Key symbols/config:** `#define __fabs __fabs_generic`; alias macro temporarily no-op.
- **Dependencies/integration:** Pulls common body from `sysdeps/ieee754/dbl-64/s_fabs.c`.
- **Risks/study notes:** Wrapper pattern centralizes logic but hides symbol generation behind preprocessor indirection.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fabs-vis3.S`
- **Purpose:** VIS3 double absolute value implementation.
- **Key symbols/config:** Loads `%o0/%o1` into `%f0/%f1`, executes `fabsd`.
- **Dependencies/integration:** SPARC FPU instruction set + `sysdep.h` ABI wrappers.
- **Risks/study notes:** Assumes ABI split-word argument passing for double.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fabs.c`
- **Purpose:** IFUNC resolver for double `fabs`.
- **Key symbols/config:** Redirected form `sparc_libm_ifunc_redirected(__redirect_fabs, __fabs, ...)`; exports alias `fabs`.
- **Dependencies/integration:** `sparc-ifunc.h`, `libm-alias-double.h`.
- **Risks/study notes:** Redirect macros reduce namespace clashes with compiler builtins; easy to break if refactored casually.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fabsf-generic.c`
- **Purpose:** Generic float `fabsf` backend.
- **Key symbols/config:** `__fabsf -> __fabsf_generic`, alias emission suppressed.
- **Dependencies/integration:** Includes `sysdeps/ieee754/flt-32/s_fabsf.c`.
- **Risks/study notes:** Same generated-wrapper maintenance pattern as other generic variants.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fabsf-vis3.S`
- **Purpose:** VIS3 float absolute value.
- **Key symbols/config:** `movwtos` then `fabss`.
- **Dependencies/integration:** SPARC FPU single-precision instructions.
- **Risks/study notes:** Minimal implementation; correctness mostly instruction semantics/ABI return.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fabsf.c`
- **Purpose:** IFUNC resolver for float `fabsf`.
- **Key symbols/config:** `sparc_libm_ifunc(__fabsf, hwcap & HWCAP_SPARC_VIS3 ? ... )`.
- **Dependencies/integration:** `math.h`, `sparc-ifunc.h`, float alias macros.
- **Risks/study notes:** Float alias macro naming is subtle; verify exported symbol names during ABI review.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fdim-generic.c`
- **Purpose:** Generic double `fdim` backend.
- **Key symbols/config:** `#define __fdim __fdim_generic`; disables `declare_mgen_alias`.
- **Dependencies/integration:** Reuses `math/s_fdim.c`.
- **Risks/study notes:** Behavior (NaN/signaling/errno) comes from shared `math/s_fdim.c`, not visible here.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fdim-vis3.c`
- **Purpose:** VIS3-targeted double `fdim` object (C implementation, ISA-tuned by compile flags).
- **Key symbols/config:** Defines symbol as `__fdim_vis3`; includes same generic core.
- **Dependencies/integration:** Compiled with VIS3 flags from Makefile, not from source-level intrinsics.
- **Risks/study notes:** “VIS3” here is build-configuration specialization; not separate asm algorithm.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fdim.c`
- **Purpose:** IFUNC resolver for double `fdim`.
- **Key symbols/config:** Dispatch on `HWCAP_SPARC_VIS3`; exports `fdim`.
- **Dependencies/integration:** `sparc-ifunc.h`, `math_ldbl_opt.h`, `first-versions.h`, alias headers.
- **Risks/study notes:** Version/long-double headers imply ABI/versioned symbol coupling beyond plain dispatch.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fdimf-generic.c`
- **Purpose:** Generic float `fdimf` backend.
- **Key symbols/config:** `__fdimf -> __fdimf_generic`; no mgen alias.
- **Dependencies/integration:** Includes `math/s_fdimf.c`.
- **Risks/study notes:** Same wrapper fragility around macro naming.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fdimf-vis3.c`
- **Purpose:** VIS3-targeted float `fdimf` object via shared C core.
- **Key symbols/config:** Symbol renamed to `__fdimf_vis3`.
- **Dependencies/integration:** Depends on Makefile VIS3 compile flags.
- **Risks/study notes:** Performance differences may depend mostly on compiler codegen for VIS3-enabled target.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fdimf.c`
- **Purpose:** IFUNC resolver for float `fdimf`.
- **Key symbols/config:** `sparc_libm_ifunc(__fdimf, hwcap & HWCAP_SPARC_VIS3 ? ... )`.
- **Dependencies/integration:** float alias macros export public symbol.
- **Risks/study notes:** Ensure dispatch target prototypes match exactly (`float,float -> float`).

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fma-generic.c`
- **Purpose:** Generic double `fma` backend.
- **Key symbols/config:** `__fma -> __fma_generic`.
- **Dependencies/integration:** Includes shared IEEE754 implementation `sysdeps/ieee754/dbl-64/s_fma.c`.
- **Risks/study notes:** Correct rounding guarantees depend entirely on shared core.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fma-vis3.S`
- **Purpose:** Hardware-assisted double FMA path.
- **Key symbols/config:** Loads 3 double args into FP registers and uses `fmaddd`.
- **Dependencies/integration:** Requires SPARC feature bit corresponding to FMAF dispatch condition.
- **Risks/study notes:** If hwcap detection is wrong, illegal instruction risk on older CPUs.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fma.c`
- **Purpose:** IFUNC resolver for double `fma`.
- **Key symbols/config:** Dispatch uses `HWCAP_SPARC_FMAF` (not VIS3); exports normal and narrow aliases.
- **Dependencies/integration:** `math-narrow-alias.h`, `math_ldbl_opt.h`, `libm-alias-double.h`.
- **Risks/study notes:** Multiple alias families increase ABI surface; dispatch bit differs from many other files.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fmaf-generic.c`
- **Purpose:** Generic float `fmaf` backend.
- **Key symbols/config:** `__fmaf -> __fmaf_generic`.
- **Dependencies/integration:** Includes `sysdeps/ieee754/dbl-64/s_fmaf.c` (shared implementation path despite float API).
- **Risks/study notes:** Worth studying why float variant includes dbl-64 file (likely shared algorithm/template pattern).

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fmaf-vis3.S`
- **Purpose:** Hardware-assisted float FMA.
- **Key symbols/config:** Uses `fmadds` on `%f1,%f3,%f5` -> `%f0`.
- **Dependencies/integration:** SPARC VIS3/FMA instruction support.
- **Risks/study notes:** Register assignment/order errors would corrupt arithmetic; assembly is compact but strict.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_fmaf.c`
- **Purpose:** IFUNC resolver for float `fmaf`.
- **Key symbols/config:** Dispatch by `HWCAP_SPARC_FMAF`; exports via float alias macro.
- **Dependencies/integration:** `sparc-ifunc.h`, `math.h`, `libm-alias-float.h`.
- **Risks/study notes:** Same hwcap-risk pattern as double `fma`.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_llrint-generic.S`
- **Purpose:** Generic double `llrint` backend wrapper.
- **Key symbols/config:** Renames implementation symbol to `__llrint_generic`; disables alias emission.
- **Dependencies/integration:** Includes base SPARC assembly `.../fpu/s_llrint.S`.
- **Risks/study notes:** Include-based assembly reuse means source-of-truth is elsewhere; this file controls symbol plumbing only.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_llrint-vis3.S`
- **Purpose:** VIS3-optimized double `llrint`.
- **Key symbols/config:** Uses magic constant `2**52`, sign propagation via `fand/for`, conversion via `fdtox`, returns 64-bit integer in `%o0/%o1`.
- **Dependencies/integration:** SPARC VIS/FPU instructions and rounding behavior.
- **Risks/study notes:** Numerically delicate “add/sub large constant” rounding trick; edge cases near range limits and NaNs are critical.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_llrint.c`
- **Purpose:** IFUNC resolver for double `llrint`.
- **Key symbols/config:** Redirected resolver selects VIS3 vs generic.
- **Dependencies/integration:** `math.h`, `sparc-ifunc.h`, `libm-alias-double.h`.
- **Risks/study notes:** Must preserve expected exception behavior and exact ABI for long long return.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_llrintf-generic.S`
- **Purpose:** Generic float `llrintf` wrapper.
- **Key symbols/config:** `__llrintf -> __llrintf_generic`; suppresses alias creation.
- **Dependencies/integration:** Includes shared SPARC float assembly backend.
- **Risks/study notes:** Wrapper itself is simple; behavior inherited from included file.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_llrintf-vis3.S`
- **Purpose:** VIS3-optimized float `llrintf`.
- **Key symbols/config:** Uses `2**23` constant; sign/rounding path mirrors double variant; conversion via `fstox`.
- **Dependencies/integration:** VIS instructions + SPARC float register conventions.
- **Risks/study notes:** Same sensitivity to corner cases and FP exception semantics as double variant.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_llrintf.c`
- **Purpose:** IFUNC resolver for float `llrintf`.
- **Key symbols/config:** `sparc_libm_ifunc(__llrintf, hwcap & HWCAP_SPARC_VIS3 ? ... )`.
- **Dependencies/integration:** `math.h`, `sparc-ifunc.h`, float alias macros.
- **Risks/study notes:** Ensure resolver and alias macros export expected `llrintf` symbol set.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_nearbyint-generic.S`
- **Purpose:** Generic double `nearbyint` backend wrapper.
- **Key symbols/config:** Symbol remap to `__nearbyint_generic`; alias emission disabled.
- **Dependencies/integration:** Includes base `s_nearbyint.S`.
- **Risks/study notes:** Real logic lives in included assembly; this file is symbol-plumbing.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_nearbyint-vis3.S`
- **Purpose:** VIS3 double `nearbyint` without raising inexact.
- **Key symbols/config:** Saves/restores `%fsr`; masks exception bits (`0xf8003e0`) to suppress inexact; uses rounding trick with `2**52`; checks sNaN.
- **Dependencies/integration:** `sysdep.h`, `math_ldbl_opt.h`, FSR stack spill slots.
- **Risks/study notes:** FSR manipulation is high-risk for subtle exception/rounding-mode regressions; stack offsets are ABI-coupled.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_nearbyint.c`
- **Purpose:** IFUNC resolver for double `nearbyint`.
- **Key symbols/config:** Redirected resolver, VIS3 vs generic.
- **Dependencies/integration:** `sparc-ifunc.h`, `libm-alias-double.h`.
- **Risks/study notes:** Must pair correctly with no-inexact semantics of both implementations.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_nearbyintf-generic.S`
- **Purpose:** Generic float `nearbyintf` wrapper.
- **Key symbols/config:** Remaps to `__nearbyintf_generic`; alias macro disabled.
- **Dependencies/integration:** Includes SPARC float base assembly.
- **Risks/study notes:** Behavior sourced from included file; this layer impacts naming only.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_nearbyintf-vis3.S`
- **Purpose:** VIS3 float `nearbyintf` implementation with suppressed inexact.
- **Key symbols/config:** FSR save/mask/restore; constant `2**23`; sNaN check; sign propagation with VIS ops.
- **Dependencies/integration:** SPARC FPU control register semantics.
- **Risks/study notes:** Same FSR handling risks as double path; especially sensitive to mask constant correctness.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_nearbyintf.c`
- **Purpose:** IFUNC resolver for float `nearbyintf`.
- **Key symbols/config:** `sparc_libm_ifunc(__nearbyintf, hwcap & HWCAP_SPARC_VIS3 ? ... )`.
- **Dependencies/integration:** `math.h`, `sparc-ifunc.h`, float alias macros.
- **Risks/study notes:** Resolver must preserve behavior parity with double family around exception suppression.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_rint-generic.S`
- **Purpose:** Generic double `rint` wrapper.
- **Key symbols/config:** `__rint -> __rint_generic`; local alias suppression.
- **Dependencies/integration:** Includes base SPARC `s_rint.S`.
- **Risks/study notes:** As with other wrappers, tiny file but critical for symbol naming.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_rint-vis3.S`
- **Purpose:** VIS3 double `rint` implementation (round to integral FP value).
- **Key symbols/config:** Uses `2**52` add/sub method and sign merge; unlike `nearbyint`, does not FSR-mask inexact.
- **Dependencies/integration:** SPARC VIS/FPU instruction semantics.
- **Risks/study notes:** Distinction from `nearbyint` (exception behavior) is subtle and easy to regress.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_rint.c`
- **Purpose:** IFUNC resolver for double `rint`.
- **Key symbols/config:** Redirected dispatch on `HWCAP_SPARC_VIS3`; aliases to public `rint`.
- **Dependencies/integration:** `NO_MATH_REDIRECT`, `sparc-ifunc.h`, `libm-alias-double.h`.
- **Risks/study notes:** Redirection macro use avoids header-level redirection pitfalls; keep include order intact.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_rintf-generic.S`
- **Purpose:** Generic float `rintf` wrapper.
- **Key symbols/config:** Remaps to `__rintf_generic`; disables auto alias.
- **Dependencies/integration:** Includes base `s_rintf.S`.
- **Risks/study notes:** Maintains multiarch naming only; core logic external.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_rintf-vis3.S`
- **Purpose:** VIS3 float `rintf` implementation.
- **Key symbols/config:** `2**23` rounding trick, sign propagation via VIS `fands/fors`.
- **Dependencies/integration:** SPARC float FPU instruction path.
- **Risks/study notes:** Must preserve `rintf` exception behavior (may raise inexact) unlike `nearbyintf`.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/sparcv9/fpu/multiarch/s_rintf.c`
- **Purpose:** IFUNC resolver for float `rintf`.
- **Key symbols/config:** Runtime selection by `HWCAP_SPARC_VIS3`.
- **Dependencies/integration:** `math.h`, `sparc-ifunc.h`, `libm-alias-float.h`.
- **Risks/study notes:** Consistency across float/double resolver families is key for maintainability and ABI predictability.



