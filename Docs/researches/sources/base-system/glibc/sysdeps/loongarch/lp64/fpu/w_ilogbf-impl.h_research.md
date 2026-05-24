# Research: sources/base-system/glibc/sysdeps/loongarch/lp64/fpu/w_ilogbf-impl.h

Source group: `group-002766-4aef68daada8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/loongarch/lp64/fpu/Implies`
- **Purpose**: Declares that this sysdeps directory implies/extends `loongarch/lp64/fpu`, so glibc’s sysdeps resolver pulls in the LoongArch LP64 FPU layer.
- **Important symbols/config**: Single line path token `loongarch/lp64/fpu`; no code symbols.
- **Dependencies**: Depends on glibc sysdeps selection mechanics (build-time directory precedence).
- **Integration role**: Wiring file that ensures architecture-specific math/FPU implementations in this subtree are selected.
- **Risks**: Mis-ordered or incorrect implies chain can silently select wrong fallback implementations.
- **Study notes**: Check parent/peer `Implies` files to confirm precedence and whether soft-float variants diverge.

## FILE: `sources/base-system/glibc/sysdeps/loongarch/lp64/fpu/e_scalb.c`
- **Purpose**: LoongArch `double` implementation of IEEE `scalb(x, fn)` using FPU instructions.
- **Important symbols/config**: `__ieee754_scalb`, `libm_alias_finite(__ieee754_scalb, __scalb)`, `NO_MATH_REDIRECT`, `_FCLASS_*`, `DBL_MAX`, branch hints `__glibc_unlikely/__glibc_likely`.
- **Dependencies**: `<math.h>`, `<libm-alias-finite.h>`, `<fpu_control.h>`, `<float.h>`; LoongArch asm ops: `fclass.d`, `frint.d`, `ftintrz.l.d`, `fscaleb.d`.
- **Integration role**: Arch-optimized libm backend for `scalb` finite alias path, replacing generic code with direct ISA operations.
- **Risks**: Inline asm constraints (`"=f"` to `int`) are architecture/compiler-sensitive; NaN generation via `(x-x)/(x-x)` intentionally raises invalid but may be non-obvious.
- **Study notes**: Behavior for NaN/Inf and non-integer `fn` is explicitly handled before `fscaleb`; compare with generic `e_scalb.c` for exception/errno parity.

## FILE: `sources/base-system/glibc/sysdeps/loongarch/lp64/fpu/e_scalbf.c`
- **Purpose**: LoongArch `float` implementation of IEEE `scalbf(x, fn)`.
- **Important symbols/config**: `__ieee754_scalbf`, `libm_alias_finite(__ieee754_scalbf, __scalbf)`, `_FCLASS_*`, `FLT_MAX`.
- **Dependencies**: Same headers pattern as double version; asm ops: `fclass.s`, `frint.s`, `ftintrz.w.s`, `fscaleb.s`.
- **Integration role**: Single-precision counterpart of `e_scalb.c` for libm finite symbol mapping.
- **Risks**: Same asm typing/constraint sensitivity; float rounding edge cases depend on `frint.s` semantics and current FP environment.
- **Study notes**: Nearly a type-width mirror of `e_scalb.c`; useful to review side-by-side for consistency and potential copy/paste drift.

## FILE: `sources/base-system/glibc/sysdeps/loongarch/lp64/fpu/s_scalbn.c`
- **Purpose**: LoongArch `double` implementation of `scalbn(x, int fn)` via hardware scale-by-exponent.
- **Important symbols/config**: `__scalbn`; asm `movgr2fr.d` then `fscaleb.d`; `NO_MATH_REDIRECT`.
- **Dependencies**: `<math.h>` and LoongArch FPU/GPR transfer and scale instructions.
- **Integration role**: Fast path for integer-exponent scaling, likely used by libm wrappers/symbol aliases elsewhere.
- **Risks**: Reliance on ISA-defined conversion from integer register payload to FP operand format for `fscaleb`.
- **Study notes**: Minimal implementation with no explicit special-case logic; IEEE corner behavior is delegated to hardware instruction semantics.

## FILE: `sources/base-system/glibc/sysdeps/loongarch/lp64/fpu/s_scalbnf.c`
- **Purpose**: LoongArch `float` implementation of `scalbnf(x, int fn)`.
- **Important symbols/config**: `__scalbnf`; asm `movgr2fr.w` + `fscaleb.s`.
- **Dependencies**: `<math.h>` and LoongArch single-precision FPU instructions.
- **Integration role**: Single-precision analog of `s_scalbn.c`.
- **Risks**: Same as double version regarding integer-to-FP register transfer interpretation and hardware-defined edge behavior.
- **Study notes**: Straight mirror of double path; check ABI/register-width assumptions for LP64 toolchains.

## FILE: `sources/base-system/glibc/sysdeps/loongarch/lp64/fpu/w_ilogb-impl.h`
- **Purpose**: Inline implementation template for `ilogb`-family wrappers on `double`.
- **Important symbols/config**: Macro-driven `RET_TYPE`, `IMPL_NAME`, `RET_INVALID`, `RET_LOGB0`, `RET_LOGBNAN`; `_FCLASS_ZERO/_NAN/_INF`.
- **Dependencies**: `<fpu_control.h>` plus including wrapper that defines the macros; asm `fclass.d`, `fabs.d`, `flogb.d`.
- **Integration role**: Shared core logic used by wrapper instantiations to return integer exponent with proper invalid handling policy.
- **Risks**: Correctness depends on wrapper-provided macros and return-conversion rules; unusual asm output constraint to `int` for classification flag.
- **Study notes**: Template style avoids duplicated wrapper logic; zero and NaN/Inf are intercepted before `flogb`.

## FILE: `sources/base-system/glibc/sysdeps/loongarch/lp64/fpu/w_ilogbf-impl.h`
- **Purpose**: Inline implementation template for `ilogbf`-family wrappers on `float`.
- **Important symbols/config**: Same macro contract as double header; uses `fclass.s`, `fabs.s`, `flogb.s`.
- **Dependencies**: `<fpu_control.h>` and external macro definitions from including wrapper.
- **Integration role**: Float variant of ilogb template, ensuring consistent exception-domain handling across precision variants.
- **Risks**: Macro contract mismatch or wrapper misuse can break ABI/return semantics; FP classification bits must align with `_FCLASS_*` constants.
- **Study notes**: Structurally identical to double template, which simplifies auditing for behavior parity.

