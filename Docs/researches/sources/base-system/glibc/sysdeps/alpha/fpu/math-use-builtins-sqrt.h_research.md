# Research: sources/base-system/glibc/sysdeps/alpha/fpu/math-use-builtins-sqrt.h

Source group: `group-002641-5eb46e0ca494`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/alpha/fpu/Versions`
- **Purpose:** Symbol version map for Alpha FPU-related exports in `libc` and `libm`.
- **Important symbols/config:** `__ieee_get_fp_control`/`__ieee_set_fp_control` at `GLIBC_2.0`; complex-float ABI symbols (`__c1_*` old ABI and public `*f` new ABI) at `GLIBC_2.3.4`.
- **Dependencies/integration:** Works with per-file `compat_symbol`/`versioned_symbol` glue in implementation files.
- **Risks/study notes:** ABI stability is the core constraint; adding/removing names here can break runtime linking for old binaries.

### `sources/base-system/glibc/sysdeps/alpha/fpu/cabsf.c`
- **Purpose:** Alpha dual-ABI wrapper for complex absolute value (`cabsf`).
- **Important symbols/config:** `__c1_cabsf`, `__c2_cabsf`, `cfloat_versions(cabs)`; computes via `__hypotf(real, imag)`.
- **Dependencies/integration:** Uses `cfloat-compat.h` ABI adapters and libm symbol-version macros.
- **Risks/study notes:** Correctness relies on old/new ABI marshaling macros, not the math body.

### `sources/base-system/glibc/sysdeps/alpha/fpu/cargf.c`
- **Purpose:** Dual-ABI wrapper for complex argument (`cargf`).
- **Important symbols/config:** `__c1_cargf`, `__c2_cargf`; uses `__atan2f(imag, real)`.
- **Dependencies/integration:** `cfloat-compat.h` + `cfloat_versions(carg)`.
- **Risks/study notes:** Quadrant/sign behavior delegated to `atan2f`; ABI bridge is the Alpha-specific value-add.

### `sources/base-system/glibc/sysdeps/alpha/fpu/cfloat-compat.h`
- **Purpose:** Core compatibility layer for GCC 3.3 (“c1”) vs 3.4+ (“c2”) complex-float ABI on Alpha.
- **Important symbols/config:** `c1_cfloat_*` and `c2_cfloat_*` macros; `cfloat_versions(func)` macro for compat+versioned symbol emission.
- **Dependencies/integration:** Includes `shlib-compat.h`, `libm-alias-float.h`; consumed by all Alpha complex-float wrappers.
- **Risks/study notes:** Most critical header in this directory; macro mistakes propagate to many exported functions.

### `sources/base-system/glibc/sysdeps/alpha/fpu/cimagf.c`
- **Purpose:** Dual-ABI wrapper for imaginary-part extraction.
- **Important symbols/config:** `__c1_cimagf`, `__c2_cimagf`, `cfloat_versions(cimag)`.
- **Dependencies/integration:** `cfloat-compat.h` field access macros.
- **Risks/study notes:** Simple logic; ABI conversion is the only tricky part.

### `sources/base-system/glibc/sysdeps/alpha/fpu/conjf.c`
- **Purpose:** Dual-ABI wrapper for complex conjugate.
- **Important symbols/config:** `__c1_conjf`, `__c2_conjf`; uses `_Complex` conjugation operator `~`.
- **Dependencies/integration:** `c1_cfloat_return`/`c2_cfloat_return` for return ABI shaping.
- **Risks/study notes:** Old ABI returns packed in `double`; return-macro correctness is essential.

### `sources/base-system/glibc/sysdeps/alpha/fpu/crealf.c`
- **Purpose:** Dual-ABI wrapper for real-part extraction.
- **Important symbols/config:** `__c1_crealf`, `__c2_crealf`, `cfloat_versions(creal)`.
- **Dependencies/integration:** `cfloat-compat.h`.
- **Risks/study notes:** Low algorithmic risk; ABI-symbol plumbing dominates.

### `sources/base-system/glibc/sysdeps/alpha/fpu/e_sqrt.c`
- **Purpose:** Alpha libm sqrt entrypoint reuse plus compatibility aliasing.
- **Important symbols/config:** Includes generic `dbl-64/e_sqrt.c`; `__sqrt_finite_2_18` compat alias to `__sqrt_finite`.
- **Dependencies/integration:** `shlib-compat.h`, symbol version gates `GLIBC_2_18..2_31`.
- **Risks/study notes:** Legacy finite-symbol ABI continuity, not math implementation, is key.

### `sources/base-system/glibc/sysdeps/alpha/fpu/e_sqrtf.c`
- **Purpose:** Float variant of above (`sqrtf` finite-symbol compatibility).
- **Important symbols/config:** Includes `flt-32/e_sqrtf.c`; alias `__sqrtf_finite_2_18`.
- **Dependencies/integration:** `shlib-compat.h`.
- **Risks/study notes:** Same ABI-retention concern as double version.

### `sources/base-system/glibc/sysdeps/alpha/fpu/fclrexcpt.c`
- **Purpose:** Implements `feclearexcept` by editing software FP control register.
- **Important symbols/config:** `__feclearexcept`; masks with `SWCR_STATUS_MASK`; versioned from `GLIBC_2_2` with compat for `2.1`.
- **Dependencies/integration:** `fenv_libc.h`, `__ieee_get_fp_control`/`__ieee_set_fp_control`.
- **Risks/study notes:** Uses software control word only; correctness depends on SWCR bit mapping.

### `sources/base-system/glibc/sysdeps/alpha/fpu/fedisblxcpt.c`
- **Purpose:** GNU extension `fedisableexcept`.
- **Important symbols/config:** Returns previous enabled-mask; shifts via `SWCR_ENABLE_SHIFT/MASK`.
- **Dependencies/integration:** `fenv_libc.h`, software FP control APIs.
- **Risks/study notes:** Bit-shift conventions are easy to misread; caller-visible return semantics matter.

### `sources/base-system/glibc/sysdeps/alpha/fpu/feenablxcpt.c`
- **Purpose:** GNU extension `feenableexcept`.
- **Important symbols/config:** Enables requested exception bits, returns old enabled mask.
- **Dependencies/integration:** Same SWCR macros and IEEE control helpers.
- **Risks/study notes:** Must mirror disable/get semantics exactly for user-space tooling expectations.

### `sources/base-system/glibc/sysdeps/alpha/fpu/fegetenv.c`
- **Purpose:** Save full floating-point environment.
- **Important symbols/config:** Combines hardware `FPCR_ROUND_MASK` (`mf_fpcr`) with software SWCR bits; versioned `fegetenv`.
- **Dependencies/integration:** Inline Alpha asm + fenv SWCR helpers.
- **Risks/study notes:** Split state model (hardware round mode + software exception state) is central Alpha quirk.

### `sources/base-system/glibc/sysdeps/alpha/fpu/fegetexcept.c`
- **Purpose:** Return currently enabled FP exceptions.
- **Important symbols/config:** `fegetexcept` returns `(swcr & SWCR_ENABLE_MASK) << SWCR_ENABLE_SHIFT`.
- **Dependencies/integration:** `fenv_libc.h`, software control accessor.
- **Risks/study notes:** Pure bit extraction; relies on consistent FE_* encoding in arch headers.

### `sources/base-system/glibc/sysdeps/alpha/fpu/fegetmode.c`
- **Purpose:** Save control *modes* (`femode_t`) without exception flags semantics.
- **Important symbols/config:** Same merge logic as `fegetenv`.
- **Dependencies/integration:** `fenv_libc.h`; Alpha asm.
- **Risks/study notes:** Newer API (2016); alignment with `fesetmode` is the key review pair.

### `sources/base-system/glibc/sysdeps/alpha/fpu/fegetround.c`
- **Purpose:** Get current rounding mode.
- **Important symbols/config:** Reads FPCR with `excb; mf_fpcr`, extracts 2 bits.
- **Dependencies/integration:** `fenv_libc.h`; weak alias to public `fegetround`.
- **Risks/study notes:** Barrier usage (`excb`) is intentional for ordering/trap safety.

### `sources/base-system/glibc/sysdeps/alpha/fpu/feholdexcpt.c`
- **Purpose:** `feholdexcept`: save env, clear flags, disable traps.
- **Important symbols/config:** Calls `__fegetenv`; writes `*envp & SWCR_MAP_MASK` to SWCR.
- **Dependencies/integration:** `fenv_libc.h`, `__ieee_set_fp_control`.
- **Risks/study notes:** Alpha-specific interpretation of “hold except” via SWCR map bits.

### `sources/base-system/glibc/sysdeps/alpha/fpu/fenv_libc.h`
- **Purpose:** Internal constants/prototypes for Alpha fenv implementation.
- **Important symbols/config:** `FPCR_ROUND_MASK`, `SWCR_*` masks/shifts; hidden prototypes for IEEE fp control helpers.
- **Dependencies/integration:** Included by nearly all fenv source files here.
- **Risks/study notes:** Single-source truth for bit layouts; any mismatch with `<bits/fenv.h>` is catastrophic.

### `sources/base-system/glibc/sysdeps/alpha/fpu/fesetenv.c`
- **Purpose:** Install full floating-point environment.
- **Important symbols/config:** Special pointer encoding for predefined env constants; sets FPCR round bits and SWCR exception/mask bits.
- **Dependencies/integration:** Alpha asm (`mf_fpcr`/`mt_fpcr`), IEEE control helper; versioned symbol with compat aliasing.
- **Risks/study notes:** Magic “negative pointer means encoded constant” behavior is subtle and ABI-critical.

### `sources/base-system/glibc/sysdeps/alpha/fpu/fesetexcept.c`
- **Purpose:** Set exception status flags (`fesetexcept`).
- **Important symbols/config:** ORs `excepts & SWCR_STATUS_MASK` into SWCR.
- **Dependencies/integration:** `fenv_libc.h`.
- **Risks/study notes:** Does not touch enable bits or rounding; narrow side-effect is intentional.

### `sources/base-system/glibc/sysdeps/alpha/fpu/fesetmode.c`
- **Purpose:** Install mode-only state (`femode_t`) while preserving current status flags.
- **Important symbols/config:** Writes FPCR rounding; writes SWCR all-but-status, preserves `SWCR_STATUS_MASK`.
- **Dependencies/integration:** Pairs with `fegetmode`.
- **Risks/study notes:** Explicit status preservation is the key semantic difference from `fesetenv`.

### `sources/base-system/glibc/sysdeps/alpha/fpu/fesetround.c`
- **Purpose:** Set rounding mode.
- **Important symbols/config:** Validates `round` in 2 bits; updates FPCR rounding field with asm barriers.
- **Dependencies/integration:** weak alias to `fesetround`.
- **Risks/study notes:** Returns `1` for invalid mode (not errno style); callers may assume C99 behavior.

### `sources/base-system/glibc/sysdeps/alpha/fpu/feupdateenv.c`
- **Purpose:** Install env then re-raise previously pending exceptions.
- **Important symbols/config:** Save old SWCR status, `__fesetenv(envp)`, then `__feraiseexcept(saved_status)`.
- **Dependencies/integration:** depends on `fesetenv` and `feraiseexcept` internals; versioned compat.
- **Risks/study notes:** Ordering matters for standards compliance.

### `sources/base-system/glibc/sysdeps/alpha/fpu/fgetexcptflg.c`
- **Purpose:** Save exception flags subset.
- **Important symbols/config:** `*flagp = swcr & excepts & SWCR_STATUS_MASK`.
- **Dependencies/integration:** versioned symbol for `fegetexceptflag`.
- **Risks/study notes:** `fexcept_t` representation assumed bit-compatible with FE_* (explicitly relied on elsewhere too).

### `sources/base-system/glibc/sysdeps/alpha/fpu/fpu_control.h`
- **Purpose:** Legacy `fpu_control` interface emulating x87-like control word on Alpha.
- **Important symbols/config:** `_FPU_MASK_*`, `_FPU_RC_*`, `_FPU_DEFAULT/_FPU_IEEE=0x137f`, `fpu_control_t`.
- **Dependencies/integration:** User-visible header behavior compatibility; maps to Alpha semantics only partially.
- **Risks/study notes:** Precision-control bits documented as no-op on Alpha; legacy code may assume x87 behavior.

### `sources/base-system/glibc/sysdeps/alpha/fpu/fsetexcptflg.c`
- **Purpose:** Restore selected exception flags (`fesetexceptflag`).
- **Important symbols/config:** Bit-select assignment idiom: `tmp ^= (tmp ^ *flagp) & excepts & SWCR_STATUS_MASK`.
- **Dependencies/integration:** versioned/compat symbol glue.
- **Risks/study notes:** Compact bit trick is correct but non-obvious; good target for careful review when modifying.

### `sources/base-system/glibc/sysdeps/alpha/fpu/ftestexcept.c`
- **Purpose:** Test currently raised exceptions.
- **Important symbols/config:** Returns `swcr & excepts & SWCR_STATUS_MASK`.
- **Dependencies/integration:** hidden + weak aliases for internal/public entrypoints.
- **Risks/study notes:** Straightforward; alias visibility macros should remain synchronized.

### `sources/base-system/glibc/sysdeps/alpha/fpu/get-rounding-mode.h`
- **Purpose:** Internal inline helper to fetch rounding mode in libc math code.
- **Important symbols/config:** `get_rounding_mode()` uses `excb; mf_fpcr`, applies `FPCR_ROUND_SHIFT`.
- **Dependencies/integration:** Shared by generic math internals requiring current mode.
- **Risks/study notes:** Must stay consistent with `fegetround` implementation.

### `sources/base-system/glibc/sysdeps/alpha/fpu/math-barriers.h`
- **Purpose:** Alpha overrides for math evaluation barriers.
- **Important symbols/config:** `math_opt_barrier` and `math_force_eval` via empty asm constraints (`frm`), avoiding forced memory spills.
- **Dependencies/integration:** Included by generic math code paths for exception/ordering control.
- **Risks/study notes:** Performance/semantics balance is architecture-specific; asm constraints are delicate.

### `sources/base-system/glibc/sysdeps/alpha/fpu/math-use-builtins-sqrt.h`
- **Purpose:** Architecture-tuned choice to use compiler sqrt builtins.
- **Important symbols/config:** Enable `USE_SQRT_BUILTIN` and `USE_SQRTF_BUILTIN` only on `__alpha_ev6__`; others off.
- **Dependencies/integration:** Consumed by generic sqrt machinery.
- **Risks/study notes:** CPU-feature gate impacts both performance and potential codegen behavior.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_cacosf.c`
- **Purpose:** Complex `acosf` dual-ABI wrapper around shared template math core.
- **Important symbols/config:** `internal_cacosf` via `math/s_cacos_template.c`; wrappers `__c1_*/__c2_*`; `cfloat_versions(cacos)`.
- **Dependencies/integration:** `math-type-macros-float.h`, template file, `cfloat-compat.h`.
- **Risks/study notes:** Pattern repeats across many complex functions; alias suppression (`declare_mgen_alias`) avoids incorrect default symbol emission.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_cacoshf.c`
- **Purpose:** Dual-ABI `cacoshf` template wrapper.
- **Important symbols/config:** `internal_cacoshf`, `cfloat_versions(cacosh)`.
- **Dependencies/integration:** Shared template + ABI bridge macros.
- **Risks/study notes:** Same templated-wrapper pattern; ABI glue is Alpha-specific layer.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_casinf.c`
- **Purpose:** Dual-ABI `casinf` wrapper over template.
- **Important symbols/config:** `internal_casinf`, `cfloat_versions(casin)`.
- **Dependencies/integration:** Template include + `cfloat-compat.h`.
- **Risks/study notes:** Ensure function stem (`casin`) in version macro matches symbol naming convention.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_casinhf.c`
- **Purpose:** Dual-ABI `casinhf` wrapper.
- **Important symbols/config:** `internal_casinhf`, `cfloat_versions(casinh)`.
- **Dependencies/integration:** Same templated complex-math infrastructure.
- **Risks/study notes:** Mostly integration code; numerical algorithm resides in shared template.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_catanf.c`
- **Purpose:** Dual-ABI `catanf` wrapper.
- **Important symbols/config:** `internal_catanf`, `cfloat_versions(catan)`.
- **Dependencies/integration:** Template + compatibility header.
- **Risks/study notes:** Minimal local logic; symbol versioning correctness is main concern.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_catanhf.c`
- **Purpose:** Dual-ABI `catanhf` wrapper.
- **Important symbols/config:** `internal_catanhf`, `cfloat_versions(catanh)`.
- **Dependencies/integration:** Template/math macros + ABI bridge.
- **Risks/study notes:** Same repeated wrapper pattern.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_ccosf.c`
- **Purpose:** Dual-ABI `ccosf` wrapper.
- **Important symbols/config:** `internal_ccosf`, `cfloat_versions(ccos)`.
- **Dependencies/integration:** Template core with Alpha ABI adapters.
- **Risks/study notes:** Little local risk beyond symbol plumbing.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_ccoshf.c`
- **Purpose:** Dual-ABI `ccoshf` wrapper.
- **Important symbols/config:** `internal_ccoshf`, `cfloat_versions(ccosh)`.
- **Dependencies/integration:** Same templated architecture.
- **Risks/study notes:** Consistency across wrapper family is important for maintainability.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_cexpf.c`
- **Purpose:** Dual-ABI `cexpf` wrapper.
- **Important symbols/config:** `internal_cexpf`, `cfloat_versions(cexp)`.
- **Dependencies/integration:** Shared template math code.
- **Risks/study notes:** Overflow/underflow behavior inherited from template, not from this wrapper.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_clog10f.c`
- **Purpose:** Dual-ABI `clog10f` wrapper with special historical symbol handling.
- **Important symbols/config:** Compat for both `clog10f` and legacy exported `__clog10f` at `GLIBC_2.1`; new version from `GLIBC_2.3.4`.
- **Dependencies/integration:** `shlib-compat.h`, `libm-alias-float.h`, template core.
- **Risks/study notes:** This is a documented exception case; high ABI regression risk if refactored casually.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_clogf.c`
- **Purpose:** Dual-ABI `clogf` wrapper.
- **Important symbols/config:** `internal_clogf`, `cfloat_versions(clog)`.
- **Dependencies/integration:** Template + compatibility macros.
- **Risks/study notes:** Standard wrapper pattern; no extra symbol oddities like `clog10f`.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_cpowf.c`
- **Purpose:** Dual-ABI `cpowf` wrapper with two complex args.
- **Important symbols/config:** `internal_cpowf(x,c)`, wrappers for c1/c2 input marshalling.
- **Dependencies/integration:** Template core + `cfloat-compat.h`.
- **Risks/study notes:** Multi-argument ABI conversion increases chance of calling-convention mistakes.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_cprojf.c`
- **Purpose:** Dual-ABI `cprojf` wrapper.
- **Important symbols/config:** `internal_cprojf`, `cfloat_versions(cproj)`.
- **Dependencies/integration:** Shared template machinery.
- **Risks/study notes:** Riemann-sphere edge behavior is in template; wrapper mostly transport code.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_csinf.c`
- **Purpose:** Dual-ABI `csinf` wrapper.
- **Important symbols/config:** `internal_csinf`, `cfloat_versions(csin)`.
- **Dependencies/integration:** Template + ABI bridge.
- **Risks/study notes:** Same repeated adaptation pattern.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_csinhf.c`
- **Purpose:** Dual-ABI `csinhf` wrapper.
- **Important symbols/config:** `internal_csinhf`, `cfloat_versions(csinh)`.
- **Dependencies/integration:** Template-based implementation.
- **Risks/study notes:** No unique local complexity.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_csqrtf.c`
- **Purpose:** Dual-ABI `csqrtf` wrapper.
- **Important symbols/config:** `internal_csqrtf`, `cfloat_versions(csqrt)`.
- **Dependencies/integration:** Template + compatibility header.
- **Risks/study notes:** Top macro line defines `__csqrtf` as `__csinhf_not_defined` (likely copy/paste typo); likely harmless guard hack but worth audit.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_ctanf.c`
- **Purpose:** Dual-ABI `ctanf` wrapper.
- **Important symbols/config:** `internal_ctanf`, `cfloat_versions(ctan)`.
- **Dependencies/integration:** Shared template and cfloat compatibility macros.
- **Risks/study notes:** Standard wrapper.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_ctanhf.c`
- **Purpose:** Dual-ABI `ctanhf` wrapper.
- **Important symbols/config:** `internal_ctanhf`, `cfloat_versions(ctanh)`.
- **Dependencies/integration:** Template + ABI bridge.
- **Risks/study notes:** Standard wrapper pattern.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_isnan.c`
- **Purpose:** Alpha-specific `isnan` implementation + alias web for float/long double compatibility.
- **Important symbols/config:** Bit test `ix * 2 > 0xffe...`; aliases `__isnanf`, `isnanf`, optional long-double compat symbols.
- **Dependencies/integration:** `math_private.h` extraction macros, `math_ldbl_opt.h`, versioned compat symbols.
- **Risks/study notes:** Alias layering includes GCC 4.8 workaround; fragile if symbol plumbing is “simplified”.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_isnanf.c`
- **Purpose:** Placeholder indicating float variant is provided by `s_isnan.c`.
- **Important symbols/config:** Comment-only redirect.
- **Dependencies/integration:** Build system must map this to shared implementation.
- **Risks/study notes:** Easy to misread as missing code; intentional dedup.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_rint.c`
- **Purpose:** Alpha asm-backed `rint` for `double`.
- **Important symbols/config:** NaN pass-through (`x+x`), magnitude guard `< 2^DBL_MANT_DIG`, conversion sequence `cvttq/svid` + `cvtqt/d`, sign fix via `copysign`.
- **Dependencies/integration:** `math.h`, Alpha FP asm, `libm_alias_double`.
- **Risks/study notes:** Depends on hardware conversion semantics and current rounding mode.

### `sources/base-system/glibc/sysdeps/alpha/fpu/s_rintf.c`
- **Purpose:** Alpha asm-backed `rintf` for `float`.
- **Important symbols/config:** Similar flow to `s_rint.c`; extra `cvtst/s` step for denormals/T-format register behavior; guard `< 2^FLT_MANT_DIG`.
- **Dependencies/integration:** `math.h`, Alpha asm, `libm_alias_float`.
- **Risks/study notes:** Architecture-specific register format note is important for understanding extra conversion step.

