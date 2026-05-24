# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/w_ilogb_template.c

Source group: `group-002950-278c63f33f7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/Implies`
- **Purpose:** Sysdeps resolver hint: this directory inherits/depends on `powerpc/powerpc64/fpu`.
- **Important config:** Single line `powerpc/powerpc64/fpu` controls fallback layering in glibc’s sysdeps selection.
- **Dependencies/Integration:** Ensures `powerpc64le/fpu` reuses shared PowerPC64 FPU implementations unless overridden locally.
- **Risks:** Wrong/removed `Implies` can silently change which low-level math/FPU sources are selected at build time.
- **Study notes:** Read with glibc sysdeps resolution rules; this file is build-graph metadata, not runtime code.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/e_ilogb.c`
- **Purpose:** `__ieee754_ilogb(double)` fast IEEE-754 exponent extraction for `double`.
- **Important symbols/config:** `asuint64`, `SIGN_MASK`, `MANTISSA_WIDTH`, `EXPONENT_MASK`, `FP_ILOGB0`, `FP_ILOGBNAN`, `INT_MAX`, `stdc_leading_zeros`.
- **Dependencies:** `<math.h>`, `<limits.h>`, `<stdbit.h>`, local `math_config.h`.
- **Integration role:** Backend used by wrappers to handle exceptional cases consistently when builtin path is unavailable or bypassed.
- **Risks:** Bit-manipulation correctness is architecture/format sensitive; subnormal path (`-1023 - leading_zeros`) relies on exact shift/layout assumptions.
- **Study notes:** Verify returned values match C/POSIX ilogb semantics for zero, subnormal, inf, NaN.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/e_ilogbf.c`
- **Purpose:** `__ieee754_ilogbf(float)` IEEE-754 exponent extraction for `float`.
- **Important symbols/config:** `asuint`, `SIGN_MASK`, `MANTISSA_WIDTH`, `EXPONENT_WIDTH`, `EXPONENT_MASK`, special constants from `<math.h>`.
- **Dependencies:** `sysdeps/ieee754/flt-32/math_config.h`, `<stdbit.h>`, `<limits.h>`.
- **Integration role:** Float-specific backend for wrapper-level `ilogbf`/`llogbf`.
- **Risks:** Same bit-layout sensitivity as double; comment typo (`sbunormal`) is harmless but signals low editorial polish.
- **Study notes:** Subnormal formula uses `-127 - stdc_leading_zeros(shifted_frac)`; good place to test min/max subnormals.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/e_sqrtf128.c`
- **Purpose:** Implements `__ieee754_sqrtf128(__float128)` with dual path: software fallback vs PWR9 instruction.
- **Important symbols/config:** `__HAVE_FLOAT128_UNLIKE_LDBL`, `_ARCH_PWR9`, `FP_*` soft-fp macros, `xssqrtqp` inline asm, `libm_alias_finite`.
- **Dependencies:** `float128_private.h`, `soft-fp.h`, `quad.h`, `<math.h>`.
- **Integration role:** Core `_Float128` sqrt in libm for powerpc64le, including multiarch behavior.
- **Risks:** Architecture guards must match build variants; inline asm constraint correctness and soft-fp exception/rounding behavior must stay aligned.
- **Study notes:** Compare soft-fp and hardware path exception behavior for NaN/signaling NaN/negative inputs.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/sfp-machine.h`
- **Purpose:** PowerPC64LE soft-fp machine configuration and exception/rounding plumbing.
- **Important symbols/config:** Word-size/type macros (`_FP_W_TYPE_SIZE`, `_FP_W_TYPE`), multiply/divide meat macros, NaN policy macros, endian macros, `FP_EX_*`, `FP_TRAPPING_EXCEPTIONS`, rounding mode macros, `FP_INIT_ROUNDMODE`.
- **Dependencies:** Used by soft-fp framework (`soft-fp.h` family), relies on compiler builtins like `__builtin_mffs`.
- **Integration role:** Defines platform-specific arithmetic kernels and FP status/exception integration for software-emulated operations (notably float128 fallback paths).
- **Risks:** “Someone please check this” near `_FP_CHOOSENAN` indicates potential NaN-selection ambiguity; exception handling only under `__FLOAT128__` can create behavior differences across builds.
- **Study notes:** High-value file for auditing soft-fp correctness and trap behavior on pre-ISA 3.0 systems.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/w_ilogb.c`
- **Purpose:** Instantiates `ilogb` wrapper for `double` via template inclusion.
- **Important symbols/config:** `math-type-macros-double.h`, `w_ilogb_template.c`.
- **Dependencies:** Macro-driven code generation pattern used across libm wrappers.
- **Integration role:** Produces public/ABI-visible double wrapper from shared logic.
- **Risks:** Template/macro mismatch can cause subtle type/signature issues.
- **Study notes:** Read together with template, not standalone.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/w_ilogb_template.c`
- **Purpose:** Shared wrapper logic for `ilogb` family with optional builtin fast-path.
- **Important symbols/config:** `_GL_HAS_BUILTIN_ILOGB`, `M_DECL_FUNC`, `M_SUF(__builtin_test_dc_ilogb)`, `M_SUF(__builtin_ilogb)`, fallback `__ieee754_ilogb`, `__set_errno(EDOM)`, `__feraiseexcept(FE_INVALID)`.
- **Dependencies:** `<math_private.h>`, `<fenv.h>`, `<errno.h>`, macro type headers from includers.
- **Integration role:** Bridges raw ieee754 result and C library error/exception semantics; defines alias to public `ilogb`.
- **Risks:** Correctness depends on builtin test predicate coverage for exceptional inputs; wrong classification could skip fallback.
- **Study notes:** Key distinction: normal path may use CPU/compiler builtin, exceptional path is forced to software helper.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/w_ilogbf.c`
- **Purpose:** Instantiates `ilogbf` wrapper for `float`.
- **Important symbols/config:** `math-type-macros-float.h` + shared `w_ilogb_template.c`.
- **Dependencies/Integration:** Same template mechanism as `w_ilogb.c`, specialized for float ABI.
- **Risks:** Template specialization errors propagate to float public interface.
- **Study notes:** Behavior inherited from template and `__ieee754_ilogbf`.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/w_ilogbl.c`
- **Purpose:** Long-double `ilogbl` wrapper, explicitly skipping local builtin optimization path.
- **Important symbols/config:** Includes `math-type-macros-ldouble.h` then generic `math/w_ilogb_template.c`.
- **Dependencies/Integration:** Uses global generic template because ibm128 long double lacks optimized builtin here.
- **Risks:** Long-double behavior may diverge in performance/features from float/double on this target.
- **Study notes:** Comment documents design choice; check long double format (ibm128 vs ieee128) when analyzing behavior.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/w_llogb.c`
- **Purpose:** Instantiates `llogb` wrapper for `double`.
- **Important symbols/config:** `math-type-macros-double.h`, `w_llogb_template.c`.
- **Dependencies/Integration:** Template-generated long-int return variant of ilogb semantics.
- **Risks:** Same macro/template coupling risks as other wrappers.
- **Study notes:** Pair with `w_llogb_template.c` for actual logic.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/w_llogb_template.c`
- **Purpose:** Shared `llogb` wrapper logic returning `long int`, with exception/error handling.
- **Important symbols/config:** `_GL_HAS_BUILTIN_ILOGB`, builtin test/use + fallback, conversion `int -> long`, `FP_LLOGB0`, `FP_LLOGBNAN`, `LONG_MAX` remapping when `LONG_MAX != INT_MAX`.
- **Dependencies:** `<limits.h>`, `<fenv.h>`, `<math_private.h>`, includer type macros.
- **Integration role:** Ensures standards-compliant long-return behavior across ILP32/LP64 differences.
- **Risks:** Boundary/special-value remapping is ABI-width sensitive; wrong compile-time constants could misreport exceptional values.
- **Study notes:** Critical detail is conditional remap block for platforms where `long` is wider than `int`.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/w_llogbf.c`
- **Purpose:** Instantiates `llogbf` wrapper for `float`.
- **Important symbols/config:** `math-type-macros-float.h` with `w_llogb_template.c`.
- **Dependencies/Integration:** Float specialization of shared `llogb` wrapper logic.
- **Risks:** Inherits template classification/errno/exception behavior exactly.
- **Study notes:** Validate against `ilogbf` for consistent exceptional handling except return type mapping.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/w_llogbl.c`
- **Purpose:** Long-double `llogbl` wrapper using generic template; local optimization skipped.
- **Important symbols/config:** `math-type-macros-ldouble.h` + `math/w_llogb_template.c`.
- **Dependencies/Integration:** Mirrors `w_ilogbl.c` strategy for ibm128 long double.
- **Risks:** Potential perf gap vs float/double optimized paths; behavior tied to generic long-double support.
- **Study notes:** Another explicit indicator that long-double on this target is treated specially in wrapper optimization.

