# Research: sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_dsqrtl.c

Source group: `group-002760-0cc0441fe33b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/Makefile`
- **Purpose:** Adds soft-fp include path when building glibc `math` subdir.
- **Important symbols/configuration:** `ifeq ($(subdir),math)`, `CPPFLAGS += -I../soft-fp`.
- **Dependencies:** Relies on glibc make variable `subdir` and local soft-fp headers.
- **Integration role:** Ensures `#include <soft-fp.h>` and related headers resolve for math objects in this sysdeps tree.
- **Risks:** Relative include path is layout-sensitive; tree moves/refactors can silently break soft-fp builds.
- **Study notes:** This is the build hook that enables all subsequent C files in this group.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_daddl.c`
- **Purpose:** Implements `_Float128 + _Float128 -> double` narrowing add (`__daddl`).
- **Important symbols/configuration:** `FP_UNPACK_SEMIRAW_Q`, `FP_ADD_Q`, `FP_TRUNC`, `FP_PACK_SEMIRAW_D`, `CHECK_NARROW_ADD`, `libm_alias_double_ldouble(add)`.
- **Dependencies:** `math-narrow.h`, `soft-fp.h`, `double.h`, `quad.h`; pre-include name-hiding macros around `<math.h>`.
- **Integration role:** Provides libm narrow variant for `add` from long-double domain to double result.
- **Risks:** Semiraw path and explicit truncation branch (`_FP_W_TYPE_SIZE < 64`) are precision/exception sensitive.
- **Study notes:** Compare with `s_dsubl.c`; both use semiraw unpack/pack unlike many cooked div/mul/fma paths.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_ddivl.c`
- **Purpose:** Implements `_Float128 / _Float128 -> double` narrowing divide (`__ddivl`).
- **Important symbols/configuration:** `FP_UNPACK_Q`, `FP_DIV_Q`, `FP_TRUNC_COOKED`, `FP_PACK_D`, `CHECK_NARROW_DIV`; GCC warning suppression via `DIAG_*`.
- **Dependencies:** `math-narrow.h`, `libc-diag.h`, `soft-fp.h`, `double.h`, `quad.h`.
- **Integration role:** Narrowing division backend for libm long-double inputs with double output.
- **Risks:** `-Wmaybe-uninitialized` suppression may hide genuine regressions if macro internals change.
- **Study notes:** Uses cooked truncation/pack instead of semiraw due divide normalization/exception flow.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_dfmal.c`
- **Purpose:** Implements fused multiply-add `_Float128 * _Float128 + _Float128 -> double` (`__dfmal`).
- **Important symbols/configuration:** `FP_FMA_Q`, `FP_TRUNC_COOKED`, `CHECK_NARROW_FMA`, `libm_alias_double_ldouble(fma)`, `DIAG_IGNORE... (4.9, -Wmaybe-uninitialized)`.
- **Dependencies:** `math-narrow.h`, `libc-diag.h`, `soft-fp.h`, `double.h`, `quad.h`.
- **Integration role:** Single-rounding FMA narrowing path from quad precision to double.
- **Risks:** FMA corner cases (NaN signaling, infinities, signed zero) rely entirely on soft-fp macro correctness.
- **Study notes:** Same structural template as `s_ffmal.c`, with destination type changed.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_dmull.c`
- **Purpose:** Implements `_Float128 * _Float128 -> double` narrowing multiply (`__dmull`).
- **Important symbols/configuration:** `FP_MUL_Q`, `FP_TRUNC_COOKED`, `FP_PACK_D`, `CHECK_NARROW_MUL`.
- **Dependencies:** `math-narrow.h`, `soft-fp.h`, `double.h`, `quad.h`.
- **Integration role:** Narrow multiply operation for libm APIs that return double from long-double inputs.
- **Risks:** Architecture-dependent truncation branch (`_FP_W_TYPE_SIZE`) must match target word model.
- **Study notes:** No diagnostic suppression needed here, unlike div/sqrt/fma families.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_dsqrtl.c`
- **Purpose:** Implements `sqrt(_Float128) -> double` narrowing (`__dsqrtl`).
- **Important symbols/configuration:** `FP_SQRT_Q`, `FP_TRUNC_COOKED`, `CHECK_NARROW_SQRT`, `DIAG_IGNORE... (7, -Wmaybe-uninitialized)`.
- **Dependencies:** `math-narrow.h`, `libc-diag.h`, `soft-fp.h`, `double.h`, `quad.h`.
- **Integration role:** Soft-fp square-root fallback/narrowing path for long-double input.
- **Risks:** Warning suppression indicates compiler analysis blind spots in macro-generated result fields.
- **Study notes:** Similar to `s_fsqrtl.c` but double destination.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_dsubl.c`
- **Purpose:** Implements `_Float128 - _Float128 -> double` narrowing subtract (`__dsubl`).
- **Important symbols/configuration:** `FP_UNPACK_SEMIRAW_Q`, `FP_SUB_Q`, `FP_TRUNC`, `FP_PACK_SEMIRAW_D`, `CHECK_NARROW_SUB`.
- **Dependencies:** `math-narrow.h`, `soft-fp.h`, `double.h`, `quad.h`.
- **Integration role:** Narrow subtract twin of `s_daddl.c`.
- **Risks:** Semiraw handling must preserve exception semantics through subtraction edge cases.
- **Study notes:** Add/sub use semiraw pipelines; mul/div/fma/sqrt mostly use cooked pipelines.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_fadd.c`
- **Purpose:** Implements `double + double -> float` narrowing add (`__fadd`).
- **Important symbols/configuration:** `FP_ADD_D`, `FP_TRUNC` with `_FP_FRACBITS_D` condition, `FP_PACK_SEMIRAW_S`, `CHECK_NARROW_ADD`, `libm_alias_float_double(add)`.
- **Dependencies:** `math-narrow.h`, `soft-fp.h`, `single.h`, `double.h`.
- **Integration role:** Narrow add from double domain to float result.
- **Risks:** Branch on `_FP_W_TYPE_SIZE < _FP_FRACBITS_D` affects truncation limb counts; misconfiguration is correctness-critical.
- **Study notes:** Mirrors `s_fsub.c` pattern except operation opcode.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_faddl.c`
- **Purpose:** Implements `_Float128 + _Float128 -> float` narrowing add (`__faddl`).
- **Important symbols/configuration:** `FP_ADD_Q`, `FP_TRUNC (S,Q,...)`, `FP_PACK_SEMIRAW_S`, `CHECK_NARROW_ADD`, `libm_alias_float_ldouble(add)`.
- **Dependencies:** `math-narrow.h`, `soft-fp.h`, `single.h`, `quad.h`.
- **Integration role:** Long-double input variant of float-narrowing add.
- **Risks:** 64-bit vs sub-64-bit limb branch changes truncation arguments substantially (`...4` vs `...2`).
- **Study notes:** Name-hiding before `<math.h>` avoids collisions with `f32addf*` declarations.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_fdiv.c`
- **Purpose:** Implements `double / double -> float` narrowing divide (`__fdiv`).
- **Important symbols/configuration:** `FP_DIV_D`, `FP_TRUNC_COOKED`, `FP_PACK_S`, `CHECK_NARROW_DIV`, GCC diag push/ignore/pop for `-Wmaybe-uninitialized`.
- **Dependencies:** `math-narrow.h`, `libc-diag.h`, `soft-fp.h`, `single.h`, `double.h`.
- **Integration role:** Float result division path for double inputs in soft-fp builds.
- **Risks:** Suppressed compiler warning area is broad macro code; maintainers must regression-test thoroughly.
- **Study notes:** Uses cooked unpack/pack unlike add/sub semiraw path.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_fdivl.c`
- **Purpose:** Implements `_Float128 / _Float128 -> float` narrowing divide (`__fdivl`).
- **Important symbols/configuration:** `FP_DIV_Q`, `FP_TRUNC_COOKED`, `FP_PACK_S`, `CHECK_NARROW_DIV`, `libm_alias_float_ldouble(div)`.
- **Dependencies:** `math-narrow.h`, `libc-diag.h`, `soft-fp.h`, `single.h`, `quad.h`.
- **Integration role:** Long-double source variant of float-narrow division.
- **Risks:** File shows `DIAG_IGNORE...` and `DIAG_POP...` without visible `DIAG_PUSH...` in snippet; worth verifying macro nesting consistency.
- **Study notes:** Otherwise structurally parallel to `s_fdiv.c`.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_ffma.c`
- **Purpose:** Implements `fma(double,double,double) -> float` narrowing (`__ffma`).
- **Important symbols/configuration:** `FP_FMA_D`, `FP_TRUNC_COOKED`, `FP_PACK_S`, `CHECK_NARROW_FMA`, diagnostic suppression for GCC 4.9+ warning.
- **Dependencies:** `math-narrow.h`, `libc-diag.h`, `soft-fp.h`, `single.h`, `double.h`.
- **Integration role:** Single-rounding FMA path when returning float from double inputs.
- **Risks:** FMA correctness is sensitive to hidden extra precision/rounding; macro behavior must stay IEEE-consistent.
- **Study notes:** Good companion read with `s_fma.c` (non-narrow double-return fma).

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_ffmal.c`
- **Purpose:** Implements `fma(_Float128,_Float128,_Float128) -> float` narrowing (`__ffmal`).
- **Important symbols/configuration:** `FP_FMA_Q`, `FP_TRUNC_COOKED`, `FP_PACK_S`, `CHECK_NARROW_FMA`, `libm_alias_float_ldouble(fma)`.
- **Dependencies:** `math-narrow.h`, `libc-diag.h`, `soft-fp.h`, `single.h`, `quad.h`.
- **Integration role:** Long-double-input narrowing FMA endpoint for libm.
- **Risks:** Same warning suppression caveat; quad->float contraction exercises extreme-range overflow/underflow paths heavily.
- **Study notes:** Operation family alignment with `s_dfmal.c`.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_fma.c`
- **Purpose:** Core soft-fp implementation of `double fma(double,double,double)` (`__fma`) without narrowing.
- **Important symbols/configuration:** `NO_MATH_REDIRECT`, name hiding for `dfmal`/`f32xfmaf64`, `FP_FMA_D`, `FP_PACK_D`; aliases via `libm_alias_double` and `libm_alias_double_narrow`.
- **Dependencies:** `math.h`, `libc-diag.h`, `libm-alias-double.h`, `math-narrow-alias.h`, local `"soft-fp.h"`, `"double.h"`.
- **Integration role:** Canonical double-precision soft-fp FMA backend and symbol-export point.
- **Risks:** Alias macro interplay (`narrow` aliasing) is easy to break if symbol names or guards change.
- **Study notes:** Different from narrow wrappers: no `CHECK_NARROW_*`, no type contraction step.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_fmaf.c`
- **Purpose:** Core soft-fp implementation of `float fmaf(float,float,float)` (`__fmaf`).
- **Important symbols/configuration:** `NO_MATH_REDIRECT`, `FP_FMA_S`, `FP_PACK_S`, diag suppression block, `libm_alias_float`.
- **Dependencies:** `math.h`, `libc-diag.h`, `libm-alias-float.h`, local `"soft-fp.h"`, `"single.h"`.
- **Integration role:** Float-precision non-narrow FMA backend.
- **Risks:** Bottom alias line in snippet uses `libm_alias_float (__fma, fma)` while function defined is `__fmaf`; this inconsistency should be verified against surrounding headers/macros.
- **Study notes:** Structurally same as `s_fma.c` with single-precision types.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_fmal.c`
- **Purpose:** Core soft-fp implementation of `long double fmal(long double,long double,long double)` (`__fmal`).
- **Important symbols/configuration:** `NO_MATH_REDIRECT`, hide `f64xfmaf128`, `FP_FMA_Q`, `FP_PACK_Q`, alias macros `libm_alias_ldouble` and `_narrow`.
- **Dependencies:** `math.h`, `libc-diag.h`, `libm-alias-ldouble.h`, `math-narrow-alias.h`, local `"soft-fp.h"`, `"quad.h"`.
- **Integration role:** Long-double non-narrow FMA backend and export/alias wiring.
- **Risks:** Snippet shows alias target `__fma` though function is `__fmal`; verify whether macro indirection intentionally remaps or this is a mismatch.
- **Study notes:** Completes the non-narrow fma trio (`s_fma.c`, `s_fmaf.c`, `s_fmal.c`).

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_fmul.c`
- **Purpose:** Implements `double * double -> float` narrowing multiply (`__fmul`).
- **Important symbols/configuration:** `FP_MUL_D`, `FP_TRUNC_COOKED`, `FP_PACK_S`, `CHECK_NARROW_MUL`, `libm_alias_float_double(mul)`.
- **Dependencies:** `math-narrow.h`, `soft-fp.h`, `single.h`, `double.h`.
- **Integration role:** Narrowing multiply endpoint for float-return libm APIs.
- **Risks:** Correct limb-count parameters in truncation macros are architecture-dependent.
- **Study notes:** Companion to `s_fmull.c` (quad-input variant).

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_fmull.c`
- **Purpose:** Implements `_Float128 * _Float128 -> float` narrowing multiply (`__fmull`).
- **Important symbols/configuration:** `FP_MUL_Q`, `FP_TRUNC_COOKED (S,Q,...)`, `FP_PACK_S`, `CHECK_NARROW_MUL`.
- **Dependencies:** `math-narrow.h`, `soft-fp.h`, `single.h`, `quad.h`.
- **Integration role:** Long-double input path for float-narrow multiply.
- **Risks:** Large precision drop (quad->float) stresses rounding/overflow behavior; tests should include boundary exponents.
- **Study notes:** Similar control flow to `s_dmull.c` but narrower destination.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_fsqrt.c`
- **Purpose:** Implements `sqrt(double) -> float` narrowing (`__fsqrt`).
- **Important symbols/configuration:** `FP_SQRT_D`, `FP_TRUNC_COOKED`, `FP_PACK_S`, `CHECK_NARROW_SQRT`, diag suppression for GCC 8 warning pattern.
- **Dependencies:** `math-narrow.h`, `libc-diag.h`, `soft-fp.h`, `single.h`, `double.h`.
- **Integration role:** Soft-fp sqrt narrowing bridge from double to float.
- **Risks:** Suppressed uninitialized warnings track macro-generated packed fields; changes in macro internals can re-open latent bugs.
- **Study notes:** Division and sqrt narrowers share similar warning-suppression rationale.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_fsqrtl.c`
- **Purpose:** Implements `sqrt(_Float128) -> float` narrowing (`__fsqrtl`).
- **Important symbols/configuration:** `FP_SQRT_Q`, `FP_TRUNC_COOKED`, `FP_PACK_S`, `CHECK_NARROW_SQRT`, `libm_alias_float_ldouble(sqrt)`.
- **Dependencies:** `math-narrow.h`, `soft-fp.h`, `single.h`, `quad.h`.
- **Integration role:** Long-double source variant of narrowing sqrt.
- **Risks:** No local diagnostic suppression block unlike some peers; compiler-version behavior may differ from `s_dsqrtl.c`/`s_fsqrt.c`.
- **Study notes:** Uses full unpack/pack (not semiraw), matching sqrt/div/mul/fma pattern.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_fsub.c`
- **Purpose:** Implements `double - double -> float` narrowing subtract (`__fsub`).
- **Important symbols/configuration:** `FP_UNPACK_SEMIRAW_D`, `FP_SUB_D`, `FP_TRUNC`, `FP_PACK_SEMIRAW_S`, `CHECK_NARROW_SUB`.
- **Dependencies:** `math-narrow.h`, `soft-fp.h`, `single.h`, `double.h`.
- **Integration role:** Narrow subtraction backend for float-return aliases from double inputs.
- **Risks:** Semiraw path correctness for exceptional operands (NaNs, infinities, signed zeros) is subtle.
- **Study notes:** Matches `s_fadd.c` structure with subtract opcode and corresponding check macro.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/soft-fp/s_fsubl.c`
- **Purpose:** Implements `_Float128 - _Float128 -> float` narrowing subtract (`__fsubl`).
- **Important symbols/configuration:** `FP_UNPACK_SEMIRAW_Q`, `FP_SUB_Q`, `FP_TRUNC`, `FP_PACK_SEMIRAW_S`, `CHECK_NARROW_SUB`, `libm_alias_float_ldouble(sub)`.
- **Dependencies:** `math-narrow.h`, `soft-fp.h`, `single.h`, `quad.h`.
- **Integration role:** Long-double-input member of narrowing subtract family.
- **Risks:** Quad-to-float semiraw truncation is highly lossy; edge-case conformance depends on soft-fp macro semantics.
- **Study notes:** Completes add/sub symmetry with `s_faddl.c`; both choose semiraw packing flow.

