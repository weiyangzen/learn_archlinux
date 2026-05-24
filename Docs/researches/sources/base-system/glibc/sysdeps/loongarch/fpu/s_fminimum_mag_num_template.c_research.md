# Research: sources/base-system/glibc/sysdeps/loongarch/fpu/s_fminimum_mag_num_template.c

Source group: `group-002763-f25d79e6af65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/e_ilogbf.c`
- **Purpose:** Stub note only; says `ilogbf` implementation is in `w_ilogbf.c`.
- **Important symbols/config:** None in this file.
- **Dependencies/integration:** Acts as documentation/placeholder in LoongArch sysdeps layering.
- **Risks/study notes:** Easy to miss real implementation location during tracing.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/fclrexcpt.c`
- **Purpose:** Implements `feclearexcept` (`__feclearexcept`) by clearing selected FP exception flags.
- **Important symbols/config:** `FE_ALL_EXCEPT`, `_FPU_GETCW`, `_FPU_SETCW`, `libm_hidden_def`, `weak_alias`.
- **Dependencies/integration:** Uses LoongArch `fpu_control.h` control-word access; exports libc/libm-visible symbol aliases.
- **Risks/study notes:** Correctness depends on FE bit layout matching control-word flag bits.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/fedisblxcpt.c`
- **Purpose:** Implements GNU extension `fedisableexcept`.
- **Important symbols/config:** `_FPU_GET_ENABLES`, `_FPU_SET_ENABLES`, `ENABLE_SHIFT`, `FE_ALL_EXCEPT`.
- **Dependencies/integration:** Uses internal shift mapping (`fenv_libc.h`) between FE flags and hardware enable bits.
- **Risks/study notes:** Shift/mask coupling is architecture-specific; verify against FCSR encoding.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/feenablxcpt.c`
- **Purpose:** Implements GNU extension `feenableexcept`.
- **Important symbols/config:** Same mapping logic as disable path; returns previous enable mask.
- **Dependencies/integration:** Works with `fedisableexcept`/`fegetexcept` on shared `ENABLE_SHIFT` contract.
- **Risks/study notes:** Wrong shift constants would silently enable wrong traps.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/fegetenv.c`
- **Purpose:** Implements `fegetenv` (`__fegetenv`) to snapshot full FP environment.
- **Important symbols/config:** `_FPU_GETCW (*envp)`, hidden/weak alias exports.
- **Dependencies/integration:** Used by environment save/restore flows (`feholdexcept`, `feupdateenv`, `fesetenv`).
- **Risks/study notes:** Assumes `fenv_t` binary layout matches control word representation.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/fegetexcept.c`
- **Purpose:** Returns currently enabled FP exceptions (`fegetexcept` extension).
- **Important symbols/config:** `_FPU_GET_ENABLES`, `ENABLE_SHIFT`.
- **Dependencies/integration:** Complements enable/disable APIs and uses `fenv_libc.h` shift constants.
- **Risks/study notes:** Return format is non-standard extension; callers must expect FE-bit-space value.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/fegetmode.c`
- **Purpose:** Implements `fegetmode` to store FP control modes.
- **Important symbols/config:** `_FPU_GETCW (*modep)`.
- **Dependencies/integration:** Pairs with `fesetmode`; mode object is architecture-defined.
- **Risks/study notes:** No filtering; consumers must interpret only mode bits they care about.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/fegetround.c`
- **Purpose:** Implements `fegetround` (`__fegetround`) by reading RM bits.
- **Important symbols/config:** `_FPU_GET_RM`, hidden/weak alias wiring.
- **Dependencies/integration:** Used by math code and wrappers needing runtime rounding mode.
- **Risks/study notes:** Depends on `_FPU_GET_RM` already returning FE_* rounding constant encoding.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/feholdexcpt.c`
- **Purpose:** Implements `feholdexcept`: save env, clear exception flags, mask exception enables.
- **Important symbols/config:** `_FPU_MASK_{V,Z,O,U,I}`, `FE_ALL_EXCEPT`, `envp->__fp_control_register`.
- **Dependencies/integration:** Core for temporary non-trapping regions in libm/libc.
- **Risks/study notes:** Uses explicit struct field (not opaque copy); tightly coupled to LoongArch `fenv_t` layout.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/fenv_libc.h`
- **Purpose:** Internal constants for FE-bit to hardware-bit mapping.
- **Important symbols/config:** `ENABLE_MASK`, `CAUSE_MASK`, `ENABLE_SHIFT=16`, `CAUSE_SHIFT=8`.
- **Dependencies/integration:** Consumed by enable/disable/getexcept style routines.
- **Risks/study notes:** Single source of truth; any mismatch with hardware docs propagates to multiple APIs.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/fesetenv.c`
- **Purpose:** Implements `fesetenv` (`__fesetenv`) environment restore/install.
- **Important symbols/config:** `FE_DFL_ENV`, `FE_NOMASK_ENV`, `_FPU_DEFAULT`, `_FPU_IEEE`.
- **Dependencies/integration:** Reads current CW first (“flush pipeline”), then installs selected env.
- **Risks/study notes:** Special env pointers are magic constants; must remain ABI-compatible.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/fesetexcept.c`
- **Purpose:** Sets selected exception flags directly (`fesetexcept`).
- **Important symbols/config:** `_FPU_GETCW`, `_FPU_SETCW`, `FE_ALL_EXCEPT`.
- **Dependencies/integration:** Works with `fegetexceptflag`/`fetestexcept` for software flag control.
- **Risks/study notes:** Pure bit-set; does not “raise” exceptions via operations/signals.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/fesetmode.c`
- **Purpose:** Installs control modes while preserving selected status bits.
- **Important symbols/config:** `FCSR_STATUS 0x1f1f0000`, `FE_DFL_MODE`, `_FPU_DEFAULT`.
- **Dependencies/integration:** Companion to `fegetmode`; mixes old status with new mode bits.
- **Risks/study notes:** `FCSR_STATUS` literal is critical and opaque; verify bit coverage against LoongArch FCSR spec.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/fesetround.c`
- **Purpose:** Implements `fesetround` (`__fesetround`).
- **Important symbols/config:** Validates with `_FPU_RC_MASK`, writes via `_FPU_SET_RM`.
- **Dependencies/integration:** Standard rounding control entrypoint for libc/libm.
- **Risks/study notes:** Returns `1` on invalid mode (glibc-style), not `-1`; callers should not assume errno behavior.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/feupdateenv.c`
- **Purpose:** Implements `feupdateenv`: restore env then re-raise previously pending flags.
- **Important symbols/config:** Saves `temp &= FE_ALL_EXCEPT`; calls `__fesetenv`, `__feraiseexcept`.
- **Dependencies/integration:** Bridges environment replacement with IEEE exception continuity.
- **Risks/study notes:** Relies on LoongArch `fexcept_t`/FE_* representation compatibility (explicitly documented in comment).

### `sources/base-system/glibc/sysdeps/loongarch/fpu/fgetexcptflg.c`
- **Purpose:** Implements `fegetexceptflag`.
- **Important symbols/config:** Stores `temp & excepts & FE_ALL_EXCEPT`.
- **Dependencies/integration:** Used for save/restore of sticky flags (with `fesetexceptflag`).
- **Risks/study notes:** Intentionally excludes CAUSE bits to avoid accidental trap generation on restore.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/fraiseexcpt.c`
- **Purpose:** Implements `feraiseexcept` via real FP instructions that trigger each exception class.
- **Important symbols/config:** Uses `fdiv.s`/`fadd.s` sequences and `FLT_MAX/FLT_MIN`.
- **Dependencies/integration:** Called directly and from `feupdateenv`; ordered raising logic for combined flags.
- **Risks/study notes:** Exception ordering semantics are delicate; architecture/compiler changes around inline asm could alter behavior.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/fsetexcptflg.c`
- **Purpose:** Implements `fesetexceptflag` to restore selected sticky flags from saved object.
- **Important symbols/config:** `excepts &= FE_ALL_EXCEPT`; merge `(temp & ~excepts) | (*flagp & excepts)`.
- **Dependencies/integration:** Pairs with `fegetexceptflag`.
- **Risks/study notes:** Correctly ignores non-flag bits in `*flagp`; avoids contaminating control fields.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/ftestexcept.c`
- **Purpose:** Implements `fetestexcept` (`__fetestexcept`).
- **Important symbols/config:** Returns `cw & excepts & FE_ALL_EXCEPT`.
- **Dependencies/integration:** Basic query primitive for FP status checks.
- **Risks/study notes:** Straight mask; no normalization of input beyond FE mask.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/get-rounding-mode.h`
- **Purpose:** Internal inline helper for libc to read current rounding mode.
- **Important symbols/config:** `get_rounding_mode()`, `_FPU_GET_RM`.
- **Dependencies/integration:** Included by generic math code needing low-overhead runtime RM access.
- **Risks/study notes:** Must return values compatible with higher-level rounding-mode switch logic.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/math-barriers.h`
- **Purpose:** Defines optimizer barriers for FP evaluation timing.
- **Important symbols/config:** `math_opt_barrier(x)`, `math_force_eval(x)` using empty asm with `frm` constraints.
- **Dependencies/integration:** Used by generic libm code to prevent unwanted constant-folding/reordering.
- **Risks/study notes:** Constraint letters and volatility semantics are compiler-target sensitive.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/math-type-macros-double.h`
- **Purpose:** LoongArch override for double-type generic math templates.
- **Important symbols/config:** `#define INSN_FMT "d"` after `#include_next`.
- **Dependencies/integration:** Enables template files to emit `.d` FP opcodes.
- **Risks/study notes:** Small but central to correct opcode suffix generation.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/math-type-macros-float.h`
- **Purpose:** Float counterpart of type macro override.
- **Important symbols/config:** `#define INSN_FMT "s"`.
- **Dependencies/integration:** Drives `.s` opcode expansion in template math files.
- **Risks/study notes:** Same suffix-correctness dependency as double variant.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/math-use-builtins-fma.h`
- **Purpose:** Selects builtin usage policy for FMA family.
- **Important symbols/config:** `USE_FMA_BUILTIN=1`, `USE_FMAF_BUILTIN=1`, long-double/f128 disabled.
- **Dependencies/integration:** Influences generic libm dispatch between builtin and software/asm implementations.
- **Risks/study notes:** Assumes compiler builtins are correct/performance-preferred on this target.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/math-use-builtins-fmax.h`
- **Purpose:** Conditional builtin policy for `fmax`.
- **Important symbols/config:** Requires `__GNUC_PREREQ(13,0)` for float/double; others 0.
- **Dependencies/integration:** Guards use of newer compiler support paths.
- **Risks/study notes:** Toolchain-version dependent behavior can change numeric corner-case handling.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/math-use-builtins-fmin.h`
- **Purpose:** Conditional builtin policy for `fmin`.
- **Important symbols/config:** Same GCC>=13 gating pattern as `fmax`.
- **Dependencies/integration:** Affects codegen and possibly NaN/sign-zero behavior paths in generic code.
- **Risks/study notes:** Keep consistent with `fmax` policy to avoid asymmetric behavior surprises.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/math-use-builtins-llrint.h`
- **Purpose:** Builtin policy for `llrint`/`llrintf`.
- **Important symbols/config:** Requires GCC>=13 and `__loongarch_grlen == 64`.
- **Dependencies/integration:** Tied to 64-bit register width assumptions for conversion correctness.
- **Risks/study notes:** On 32-bit LoongArch paths, fallback implementations are mandatory.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/math-use-builtins-logb.h`
- **Purpose:** Builtin policy for `logb`/`logbf`.
- **Important symbols/config:** GCC>=13 + 64-bit GRLEN required.
- **Dependencies/integration:** Controls whether generic wrappers call compiler intrinsic.
- **Risks/study notes:** Verify builtin edge behavior (NaN/subnormal/signaling) matches libc expectations.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/math-use-builtins-lrint.h`
- **Purpose:** Builtin policy for `lrint`/`lrintf`.
- **Important symbols/config:** Same GCC/version + GRLEN64 gating.
- **Dependencies/integration:** Influences integer conversion path in math functions.
- **Risks/study notes:** ABI-width and overflow behavior should be regression-tested across 32/64-bit builds.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/math-use-builtins-rint.h`
- **Purpose:** Builtin policy for `rint`/`rintf`.
- **Important symbols/config:** GCC>=13 + GRLEN64 enables builtins.
- **Dependencies/integration:** Affects rounding-to-integer semantics implementation path.
- **Risks/study notes:** Check consistency with current rounding mode and exception-flag behavior.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/math-use-builtins-sqrt.h`
- **Purpose:** Builtin policy for `sqrt`/`sqrtf`.
- **Important symbols/config:** Enabled on GRLEN64 regardless of GCC prereq; long/f128 disabled.
- **Dependencies/integration:** Directs generic sqrt to compiler builtin on 64-bit targets.
- **Risks/study notes:** Different gating from other headers suggests confidence in builtin maturity for sqrt specifically.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_finite.c`
- **Purpose:** Implements legacy `finite` for `double`.
- **Important symbols/config:** `fclass.d`, `_FCLASS_INF`, `_FCLASS_NAN`.
- **Dependencies/integration:** Uses `fenv_private.h` class masks and exports hidden/weak aliases.
- **Risks/study notes:** Inline asm operand constraints (`int` output with `=f`) are worth validating against LoongArch asm constraints.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_finitef.c`
- **Purpose:** Float variant `finitef`.
- **Important symbols/config:** `fclass.s` with same class-mask logic.
- **Dependencies/integration:** Parallel to `s_finite.c`.
- **Risks/study notes:** Same asm-constraint validation point as double variant.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_fmaximum_mag_num_template.c`
- **Purpose:** Template specialization for `fmaximum_mag_num`.
- **Important symbols/config:** `INSN_FMT`, `fcmp.cor.*`, `fsel`, `fmaxa.*`, `declare_mgen_alias`.
- **Dependencies/integration:** Included through generic template system; activates only when LoongArch `INSN_FMT` is set.
- **Risks/study notes:** NaN/ordered-selection semantics encoded in instruction sequence are subtle; verify against C23 `*_num` requirements.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_fmaximum_mag_template.c`
- **Purpose:** Template specialization for `fmaximum_mag`.
- **Important symbols/config:** Similar compare/select flow, final `fmaxa.*`.
- **Dependencies/integration:** Same macro-templated integration path as other `fmaximum*` variants.
- **Risks/study notes:** Distinction vs `_num` variant relies on operand routing logic; easy area for semantic regressions.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_fmaximum_num_template.c`
- **Purpose:** Template specialization for `fmaximum_num`.
- **Important symbols/config:** `fmax.*` (not magnitude version), ordered checks with `fcmp.cor`.
- **Dependencies/integration:** Part of C23 max/min family implementation matrix.
- **Risks/study notes:** Must preserve number-preferred behavior when exactly one operand is NaN.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_fmaximum_template.c`
- **Purpose:** Template specialization for `fmaximum`.
- **Important symbols/config:** `fmax.*` plus preselection via compare/select.
- **Dependencies/integration:** Complements `fminimum*` templates for symmetric API coverage.
- **Risks/study notes:** Verify signed-zero and NaN propagation semantics versus standard wording.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_fmaxmag.c`
- **Purpose:** Direct implementation of `fmaxmag` for `double`.
- **Important symbols/config:** Single instruction `fmaxa.d`; `libm_alias_double`.
- **Dependencies/integration:** Fast-path non-template API entry.
- **Risks/study notes:** Relies entirely on hardware instruction semantics for ties/NaNs.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_fmaxmagf.c`
- **Purpose:** Direct implementation of `fmaxmagf` for `float`.
- **Important symbols/config:** `fmaxa.s`; `libm_alias_float` macro invocation.
- **Dependencies/integration:** Float counterpart of `s_fmaxmag.c`.
- **Risks/study notes:** Alias macro uses `__fmaxmag` in snippet, not `__fmaxmagf`; verify symbol alias target is intentional.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_fminimum_mag_num_template.c`
- **Purpose:** Template specialization for `fminimum_mag_num`.
- **Important symbols/config:** `fcmp.cor`, `fsel`, final `fmina.*`.
- **Dependencies/integration:** Magnitude-minimum + number-preferred behavior in template matrix.
- **Risks/study notes:** Same NaN-routing subtlety as max templates.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_fminimum_mag_template.c`
- **Purpose:** Template specialization for `fminimum_mag`.
- **Important symbols/config:** Final op `fmina.*` with preprocessing selects.
- **Dependencies/integration:** Pair of `fmaximum_mag_template`.
- **Risks/study notes:** Check exact semantics on NaN and signed zero with architecture docs/tests.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_fminimum_num_template.c`
- **Purpose:** Template specialization for `fminimum_num`.
- **Important symbols/config:** `fmin.*` with ordered/self-compare + selection.
- **Dependencies/integration:** C23 min-number behavior path.
- **Risks/study notes:** Semantics diverge from plain `fminimum`; requires targeted edge-case tests.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_fminimum_template.c`
- **Purpose:** Template specialization for `fminimum`.
- **Important symbols/config:** `fmin.*` plus operand selection stage.
- **Dependencies/integration:** Symmetric counterpart to `s_fmaximum_template.c`.
- **Risks/study notes:** Ensure behavior matches C23 (especially NaNs, signed zero, total ordering expectations).

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_fminmag.c`
- **Purpose:** Direct implementation of `fminmag` for `double`.
- **Important symbols/config:** `fmina.d`; alias via `libm_alias_double`.
- **Dependencies/integration:** Fast hardware-backed API.
- **Risks/study notes:** Hardware behavior governs corner cases.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_fminmagf.c`
- **Purpose:** Direct implementation of `fminmagf` for `float`.
- **Important symbols/config:** `fmina.s`; alias macro use.
- **Dependencies/integration:** Float twin of `s_fminmag.c`.
- **Risks/study notes:** Alias macro references `__fminmag` in snippet; verify intended symbol (possible typo risk).

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_fpclassify.c`
- **Purpose:** Implements `__fpclassify` for `double`.
- **Important symbols/config:** `fclass.d`, masks `_FCLASS_{NORM,ZERO,SUBNORM,INF}`, returns `FP_*`.
- **Dependencies/integration:** Used under `fpclassify` macro/function mechanics in math headers.
- **Risks/study notes:** Branch order defines classification priority; depends on mutually exclusive class bits.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_fpclassifyf.c`
- **Purpose:** Float variant `__fpclassifyf`.
- **Important symbols/config:** Same logic with `fclass.s`.
- **Dependencies/integration:** Float classification primitive for libc/libm macros.
- **Risks/study notes:** Same asm-constraint and class-bit assumptions as double variant.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_isinf.c`
- **Purpose:** Implements `isinf` for `double`, including sign in return value.
- **Important symbols/config:** `_FCLASS_MINF`, `_FCLASS_PINF`, bitwise combine to return `-1/0/+1`.
- **Dependencies/integration:** Legacy `isinf` ABI behavior support.
- **Risks/study notes:** Non-boolean return is intentional; callers expecting `true/false` should still work but sign can matter.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_isinff.c`
- **Purpose:** Float variant `isinff`.
- **Important symbols/config:** Same sign-aware return logic with `fclass.s`.
- **Dependencies/integration:** Mirrors double path for float ABI.
- **Risks/study notes:** Same operand-constraint verification concern as related fclass users.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_isnan.c`
- **Purpose:** Implements `isnan` for `double`.
- **Important symbols/config:** Tests `_FCLASS_NAN` after `fclass.d`.
- **Dependencies/integration:** Low-level primitive used by math classification checks.
- **Risks/study notes:** Depends on `_FCLASS_NAN` including both qNaN and sNaN classes.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_isnanf.c`
- **Purpose:** Float variant `isnanf`.
- **Important symbols/config:** Same mask test with `fclass.s`.
- **Dependencies/integration:** Float classification primitive.
- **Risks/study notes:** Mirror consistency with double version is important for macro behavior.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_issignaling.c`
- **Purpose:** Implements `issignaling` for `double`.
- **Important symbols/config:** Checks `_FCLASS_SNAN` from `fclass.d`.
- **Dependencies/integration:** Used by libm code paths that distinguish signaling vs quiet NaNs.
- **Risks/study notes:** Requires accurate hardware class-bit exposure for sNaN.

### `sources/base-system/glibc/sysdeps/loongarch/fpu/s_issignalingf.c`
- **Purpose:** Float variant `issignalingf`.
- **Important symbols/config:** `_FCLASS_SNAN` with `fclass.s`.
- **Dependencies/integration:** Completes float/double signaling-NaN detection coverage.
- **Risks/study notes:** Same class-mask correctness dependency as double variant.

