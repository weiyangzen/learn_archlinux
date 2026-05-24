# Research: sources/base-system/glibc/sysdeps/i386/fpu/math-use-builtins-sqrt.h

Source group: `group-002712-32c65631ddd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/i386/fpu/Implies`
- **Purpose / symbols / deps / integration:** Declares this sysdeps subtree implies `x86/fpu`, so build logic inherits generic x86 FPU math/fenv behavior.
- **Risks / study notes:** Dependency layering file only; study with neighboring `sysdeps` resolution rules.

## `sources/base-system/glibc/sysdeps/i386/fpu/Versions`
- **Purpose / symbols / deps / integration:** Defines symbol-version map for i386 libm; exports `__expl`/`__expm1l` at `GLIBC_2.2`, and `fmod`/`fmodf` at `GLIBC_2.43` (no SVID error wrappers).
- **Risks / study notes:** ABI-critical; changes require compatibility review across wrappers and `versioned_symbol` usage.

## `sources/base-system/glibc/sysdeps/i386/fpu/doasin.c`
- **Purpose / symbols / deps / integration:** Stub marker (“Not needed”); indicates i386 path uses other asin implementation.
- **Risks / study notes:** No runtime logic; verify build system still resolves intended implementation.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_acos.S`
- **Purpose / symbols / deps / integration:** x87 `__ieee754_acos` via `atan(sqrt(1-x^2)/x)`; aliased to `__acos` through `libm_alias_finite`.
- **Risks / study notes:** Relies on x87 edge-case behavior (NaN/|x|>1) rather than explicit branching; validate special-value conformance.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_acosh.S`
- **Purpose / symbols / deps / integration:** i387 `__ieee754_acosh` piecewise algorithm with constants `one`, `limit`; uses `fyl2xp1` near 1 and asymptotic forms for large x; alias to `__acosh`.
- **Risks / study notes:** Comment typo says “arcsinh”; delicate thresholds (`2`, `2^28`, `0.29`) affect accuracy/rounding.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_acoshl.S`
- **Purpose / symbols / deps / integration:** Long-double `__ieee754_acoshl` variant of acosh piecewise strategy (`2`, `2^34`, `limit`), using x87 extended precision.
- **Risks / study notes:** Mixes double constants with long-double computation intentionally; check threshold rationale and NaN generation path.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_acosl.c`
- **Purpose / symbols / deps / integration:** Inline-asm long-double `acosl` core: `atanl(sqrtl((1-x)(1+x))/x)`; finite aliasing via `libm_alias_finite`.
- **Risks / study notes:** Minimal guards; special-case semantics delegated to x87 ops and wrapper layers.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_asin.S`
- **Purpose / symbols / deps / integration:** x87 `__ieee754_asin` as `atan(x/sqrt(1-x^2))`; uses `DBL_CHECK_FORCE_UFLOW`.
- **Risks / study notes:** Underflow-flag forcing macro is easy to overlook; read with `i386-math-asm.h`.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_atan2.S`
- **Purpose / symbols / deps / integration:** Thin x87 wrapper for `fpatan` implementing `__ieee754_atan2`; includes narrow/underflow macro.
- **Risks / study notes:** Behavior mostly hardware-defined; verify signed-zero quadrant handling via x87 `fpatan`.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_atan2l.c`
- **Purpose / symbols / deps / integration:** Long-double `atan2l` via single inline `fpatan`; aliased finite entrypoint.
- **Risks / study notes:** No software edge branching; IEEE corner behavior depends on FPU instruction semantics.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_atanh.S`
- **Purpose / symbols / deps / integration:** Double `atanh` with magnitude-based formulas, constants `half/one/limit/ln2_2`, and sign extraction from bits.
- **Risks / study notes:** Complex stack choreography; rounding-sensitive branch between `fyl2xp1` and `fyl2x`.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_atanhl.S`
- **Purpose / symbols / deps / integration:** Long-double `atanhl` analogue; includes tiny-exponent fast return and optional underflow forcing for subnormals.
- **Risks / study notes:** Exponent-bit logic (`0x3fdf`, etc.) is format-specific; easy portability trap.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_exp.S`
- **Purpose / symbols / deps / integration:** Double exponential using `2^(x*log2(e))`; explicit handling for ±Inf to avoid historical x87 NaN issue; finite/nonfinite entrypoints.
- **Risks / study notes:** Legacy `fxam` classification bit tricks are fragile; check overflow/underflow signaling macros.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_exp10.S`
- **Purpose / symbols / deps / integration:** Implements `10^x` similarly to `exp`, with `fldl2t` for `log2(10)`.
- **Risks / study notes:** Shares same classification workaround and macro-based underflow behavior as `e_exp.S`.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_exp10l.S`
- **Purpose / symbols / deps / integration:** Reuses `e_expl.S` with `USE_AS_EXP10L` to generate long-double exp10 implementation.
- **Risks / study notes:** Behavior controlled by preprocessor path; study `e_expl.S` branches for true logic.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_exp2.S`
- **Purpose / symbols / deps / integration:** Implements `2^x` directly via `f2xm1` + `fscale`; includes ±Inf workaround.
- **Risks / study notes:** Same x87 classification fragility; narrow-eval macros influence exception behavior.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_exp2l.S`
- **Purpose / symbols / deps / integration:** Long-double `exp2l`; adds tiny-argument shortcut (exponent < -65 -> return `1+x` rounded to 1).
- **Risks / study notes:** Exponent cutoff is architecture-format-specific; verify with long-double ABI assumptions.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_exp_data.c`
- **Purpose / symbols / deps / integration:** Stub (`Not needed`) because i386 path uses asm constants/macros, not generic data tables.
- **Risks / study notes:** No logic; confirms override of generic table-driven exp path.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_expl.S`
- **Purpose / symbols / deps / integration:** Core long-double engine for `expl`, `exp10l`, and `expm1l` via macros; high-precision range reduction using split constants `c0/c1`.
- **Risks / study notes:** Most complex exponent code here; pay attention to mode-specific branches and saturation constant `csat`.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_fmod.c`
- **Purpose / symbols / deps / integration:** i386 double `fmod` front-end: explicit invalid checks for `Inf/0` cases, then `fmod_inline`; versioned at `GLIBC_2_43`.
- **Risks / study notes:** ABI transition to non-SVID handling is key integration detail.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_fmodf.c`
- **Purpose / symbols / deps / integration:** Float analogue of `e_fmod.c`, using `flt-32` math config and `__math_invalidf`.
- **Risks / study notes:** Note alias macro line references `__fmod` (not `__fmodf`) in `libm_alias_float_other`; verify this is intentional pattern.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_fmodf_ver.h`
- **Purpose / symbols / deps / integration:** Declares `FMODF_NOSVID_VER GLIBC_2_43` to coordinate wrapper/version behavior.
- **Risks / study notes:** Pure config; keep synchronized with `Versions` and `versioned_symbol` definitions.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_fmodl.c`
- **Purpose / symbols / deps / integration:** Long-double `fmodl` via x87 `fprem` loop until C2 clear; returns remainder in ST0.
- **Risks / study notes:** Hardware remainder semantics and status-bit loop are critical; ensure no infinite loop on unusual control states.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_hypot.c`
- **Purpose / symbols / deps / integration:** i386-optimized `hypot` uses long-double intermediates for precision; handles infinities/signaling NaN; sets `ERANGE` on overflow.
- **Risks / study notes:** Interaction with SVID-compat versioning and errno policy is integration-sensitive.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_ilogbl.S`
- **Purpose / symbols / deps / integration:** Long-double `ilogbl`: special-cases Inf -> `INT_MAX`, zero -> `FP_ILOGB0`, else extracts exponent via `fxtract`.
- **Risks / study notes:** Bit-pattern classification via `fxam` is compact but opaque; study for C99 corner-case compliance.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_log.S`
- **Purpose / symbols / deps / integration:** Double natural log using `fyl2xp1` near 1 (`limit=0.29`) and `fyl2x` otherwise; finite wrapper included.
- **Risks / study notes:** NaN/Inf path uses `fxam` flags; sign-of-zero behavior for `log(1)` explicitly normalized.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_log10.S`
- **Purpose / symbols / deps / integration:** Double `log10` variant of `e_log.S`, replacing `fldln2` with `fldlg2`.
- **Risks / study notes:** Same threshold/branching sensitivity as `e_log.S`.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_log10l.S`
- **Purpose / symbols / deps / integration:** Long-double `log10l` equivalent with extended input load and finite aliasing.
- **Risks / study notes:** NaN handling returns via `fadd` to quiet signaling cases; verify test expectations.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_log2.S`
- **Purpose / symbols / deps / integration:** Double `log2`, using constant `1` as scale factor and same near-1 optimization pattern.
- **Risks / study notes:** Same classification logic; correctness depends on x87 status-word interpretation.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_log2_data.c`
- **Purpose / symbols / deps / integration:** Stub; no extra data table needed for i386 x87 implementation.
- **Risks / study notes:** Build-override marker only.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_log2l.S`
- **Purpose / symbols / deps / integration:** Long-double `log2l` assembly variant using x87 operations and limit-based fast path.
- **Risks / study notes:** Similar to `e_log10l.S`; ensure special-value behavior matches `libm-test` cases.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_log_data.c`
- **Purpose / symbols / deps / integration:** Stub (“Not needed”) for generic log data tables.
- **Risks / study notes:** None beyond confirming intended override.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_logl.S`
- **Purpose / symbols / deps / integration:** Long-double `logl` with negative-large guard (`x <= -2`) before subtracting 1 to avoid overflow.
- **Risks / study notes:** Subtle guard logic plus finite wrapper; high-value for edge-case regression study.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_pow.S`
- **Purpose / symbols / deps / integration:** Full double `pow` state machine handling infinities, zeros, NaNs, integer-exponent fast paths, odd/even sign rules, and generic `2^(y*log2(x))`.
- **Risks / study notes:** Extremely branch-heavy and ABI-critical; integer-detection via `fistpll` thresholds is a major risk area.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_pow_log_data.c`
- **Purpose / symbols / deps / integration:** Stub; i386 pow path does not use separate log-data tables here.
- **Risks / study notes:** No runtime content.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_powl.S`
- **Purpose / symbols / deps / integration:** Long-double `powl` counterpart of `e_pow.S`, with additional saturation logic (`p78`, `pm79`) and helper call `__powl_helper`.
- **Risks / study notes:** Mixed hand-coded and helper-based path; correctness depends on boundary constants and odd-integer detection for huge magnitudes.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_remainder.c`
- **Purpose / symbols / deps / integration:** Double `remainder` front-end with explicit invalid guard, then `remainder_inline`; versioned at `GLIBC_2_43`.
- **Risks / study notes:** Parallel to new `fmod` ABI strategy; wrapper behavior consistency matters.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_remainderf.c`
- **Purpose / symbols / deps / integration:** Float remainder front-end, same invalid logic and versioning pattern.
- **Risks / study notes:** Check alias macro argument names for intended pattern consistency.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_remainderl.S`
- **Purpose / symbols / deps / integration:** Long-double remainder via x87 `fprem1` loop; aliases to `__remainderl`.
- **Risks / study notes:** Distinguish `fprem1` (IEEE remainder) from `fprem` (fmod-like semantics).

## `sources/base-system/glibc/sysdeps/i386/fpu/e_scalb.S`
- **Purpose / symbols / deps / integration:** Double `scalb(x,y)` via `fscale` when y integral; detailed handling for NaN/Inf cases and invalid signaling.
- **Risks / study notes:** Old API semantics, tricky status decoding, and explicit NaN construction table.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_scalbf.S`
- **Purpose / symbols / deps / integration:** Float version of `scalb` logic from `e_scalb.S`.
- **Risks / study notes:** Same control-flow hazards; ensure float-specific narrowing macro use is correct.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_scalbl.S`
- **Purpose / symbols / deps / integration:** Long-double `scalbl` variant; similar classification, but NaN path uses `faddp` to preserve signaling behavior.
- **Risks / study notes:** SSE-independent x87 behavior and signaling differences vs double/float versions.

## `sources/base-system/glibc/sysdeps/i386/fpu/e_sqrt.S`
- **Purpose / symbols / deps / integration:** `__ieee754_sqrt` using temporary control-word change (clear precision-control bitmask path) around `fsqrt`.
- **Risks / study notes:** Known not correctly rounded for public `sqrt` API (see wrappers `w_sqrt*`).

## `sources/base-system/glibc/sysdeps/i386/fpu/fclrexcpt.c`
- **Purpose / symbols / deps / integration:** `__feclearexcept`: clears selected exception flags in x87 env and SSE MXCSR when available; symbol compatibility shims included.
- **Risks / study notes:** Uses `fnstenv/fldenv` side effects; dual-unit consistency is key.

## `sources/base-system/glibc/sysdeps/i386/fpu/fedisblxcpt.c`
- **Purpose / symbols / deps / integration:** `fedisableexcept`: masks selected traps in x87 control word and MXCSR mask bits.
- **Risks / study notes:** Returns old enabled-set; callers may assume trap state for both units.

## `sources/base-system/glibc/sysdeps/i386/fpu/feenablxcpt.c`
- **Purpose / symbols / deps / integration:** `feenableexcept`: unmasks selected exceptions in x87 and SSE units.
- **Risks / study notes:** Trap-enabling APIs are nonstandard extensions; behavior depends on SSE availability.

## `sources/base-system/glibc/sysdeps/i386/fpu/fegetenv.c`
- **Purpose / symbols / deps / integration:** `__fegetenv` saves x87 environment then reloads immediately to undo implicit masking side effect; stores MXCSR in env payload.
- **Risks / study notes:** Reuse of `envp->__eip` for MXCSR is ABI-struct convention; easy to misread.

## `sources/base-system/glibc/sysdeps/i386/fpu/fegetexcept.c`
- **Purpose / symbols / deps / integration:** Simple getter of enabled exceptions from x87 control word (`~cw & FE_ALL_EXCEPT`).
- **Risks / study notes:** Does not inspect SSE separately; consistent with API contract but worth confirming in tests.

## `sources/base-system/glibc/sysdeps/i386/fpu/fegetmode.c`
- **Purpose / symbols / deps / integration:** `fegetmode` captures control modes (`cw` and optionally `mxcsr`) into `femode_t`.
- **Risks / study notes:** Mode object is not full environment; pair with `fesetmode` semantics, not `fe{get,set}env`.

## `sources/base-system/glibc/sysdeps/i386/fpu/fegetround.c`
- **Purpose / symbols / deps / integration:** Returns x87 rounding bits (`cw & 0xc00`), exported via hidden/weak aliases.
- **Risks / study notes:** No explicit SSE read; round mode expected synchronized by setters.

## `sources/base-system/glibc/sysdeps/i386/fpu/feholdexcpt.c`
- **Purpose / symbols / deps / integration:** `__feholdexcept`: saves env, masks exceptions, clears flags (`fnclex`), and updates MXCSR analogously.
- **Risks / study notes:** Uses packed struct fields for SSE state; review with `fenv_t` layout.

## `sources/base-system/glibc/sysdeps/i386/fpu/fesetenv.c`
- **Purpose / symbols / deps / integration:** Core env installer with custom handling for `FE_DFL_ENV` and `FE_NOMASK_ENV`; normalizes control/status and synchronizes MXCSR.
- **Risks / study notes:** Highly ABI-sensitive (assert size 28); wrong bit handling breaks global FP semantics.

## `sources/base-system/glibc/sysdeps/i386/fpu/fesetexcept.c`
- **Purpose / symbols / deps / integration:** Sets exception flags safely: prefer SSE write (non-trapping), fallback x87 with trap-safety check.
- **Risks / study notes:** Returns `-1` when setting would trap on x87-only CPUs; C23 conformance note is important.

## `sources/base-system/glibc/sysdeps/i386/fpu/fesetmode.c`
- **Purpose / symbols / deps / integration:** Applies control-mode state (`cw`, `mxcsr`) while preserving existing SSE exception flags.
- **Risks / study notes:** Distinguishes mode restore from env restore; preserving flags is intentional and subtle.

## `sources/base-system/glibc/sysdeps/i386/fpu/fesetround.c`
- **Purpose / symbols / deps / integration:** Validates rounding constant and sets both x87 CW and MXCSR rounding fields.
- **Risks / study notes:** Rejects unknown modes with return `1`; mismatch between units would cause hard-to-debug divergence.

## `sources/base-system/glibc/sysdeps/i386/fpu/feupdateenv.c`
- **Purpose / symbols / deps / integration:** Saves current exception flags, installs new env via `__fesetenv`, then re-raises saved exceptions.
- **Risks / study notes:** Combines x87 and SSE flags; relies on shared numeric representation of `fexcept_t` constants.

## `sources/base-system/glibc/sysdeps/i386/fpu/fgetexcptflg.c`
- **Purpose / symbols / deps / integration:** `__fegetexceptflag` snapshots requested flags from x87 status and MXCSR.
- **Risks / study notes:** OR-combination means either unit contributes; matches `fetestexcept` design.

## `sources/base-system/glibc/sysdeps/i386/fpu/fraiseexcpt.c`
- **Purpose / symbols / deps / integration:** Raises exceptions one-by-one in standard order using actual operations or manual status-word injection + `fwait`.
- **Risks / study notes:** Explicit ordering (inexact relative to overflow/underflow) is deliberate and standards-driven.

## `sources/base-system/glibc/sysdeps/i386/fpu/fsetexcptflg.c`
- **Purpose / symbols / deps / integration:** `__fesetexceptflag`: clears in both units; sets preferably through SSE, x87 fallback with trap-prevention.
- **Risks / study notes:** Another C23 non-trapping guarantee path; dual-unit coherence is the main complexity.

## `sources/base-system/glibc/sysdeps/i386/fpu/ftestexcept.c`
- **Purpose / symbols / deps / integration:** `__fetestexcept` reads x87 status and MXCSR, returns masked union.
- **Risks / study notes:** Central to how “flags exist in either unit”; impacts all flag-setting APIs.

## `sources/base-system/glibc/sysdeps/i386/fpu/i386-math-asm.h`
- **Purpose / symbols / deps / integration:** Macro library for asm math: narrow-eval stores/reloads, subnormal underflow forcing, min constants, and NaN/non-NaN variants.
- **Risks / study notes:** Foundational dependency for many `.S` files; macro side effects on stack/flags must be understood before modifying algorithms.

## `sources/base-system/glibc/sysdeps/i386/fpu/libm-test-ulps`
- **Purpose / symbols / deps / integration:** Architecture-specific tolerated ULP deviations (notably `acosh`, `asinh`, `atanh`, `cbrt`, `cosh`, `tanh`).
- **Risks / study notes:** Encodes accepted non-correct-rounding behavior; important baseline for regression triage.

## `sources/base-system/glibc/sysdeps/i386/fpu/math-tests-snan.h`
- **Purpose / symbols / deps / integration:** Test configuration toggling sNaN tests by type/compiler capability (`SNAN_TESTS_*`).
- **Risks / study notes:** Documents GCC/x87 limitations causing unavoidable test exclusions.

## `sources/base-system/glibc/sysdeps/i386/fpu/math-tests-trap-force.h`
- **Purpose / symbols / deps / integration:** Defines `EXCEPTION_SET_FORCES_TRAP` based on SSE availability for trap-related math tests.
- **Risks / study notes:** Connects hardware capabilities to expected test behavior.

## `sources/base-system/glibc/sysdeps/i386/fpu/math-use-builtins-sqrt.h`
- **Purpose / symbols / deps / integration:** Build-time config: builtin sqrt for float/double enabled, long double/float128 disabled.
- **Risks / study notes:** Reflects correctness/perf tradeoffs in this arch backend.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_asinh.S`
- **Purpose / symbols / deps / integration:** Double `asinh` piecewise implementation with small/medium/large magnitude formulas; sign restored from original bits.
- **Risks / study notes:** Uses `huge` trick to raise inexact/underflow; threshold tuning impacts ulp profile (noted in test-ulps).

## `sources/base-system/glibc/sysdeps/i386/fpu/s_asinhl.S`
- **Purpose / symbols / deps / integration:** Long-double `asinhl` analogue with type-appropriate exponent thresholds and extended constants.
- **Risks / study notes:** Includes NaN quieting via `fadd`; same rounding-risk zones as double variant.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_atan.S`
- **Purpose / symbols / deps / integration:** Double `atan` as `fpatan(x,1)` plus underflow-force macro.
- **Risks / study notes:** Minimal logic; dependent on macro behavior for tiny results.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_atanl.c`
- **Purpose / symbols / deps / integration:** Long-double `atanl` inline asm (`fld1` + `fpatan`).
- **Risks / study notes:** No explicit special-case handling; hardware semantics dominate.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_cbrt.S`
- **Purpose / symbols / deps / integration:** Double `cbrt` using exponent decomposition, polynomial seed (`f1..f7`), Newton-like refinement, and factor table for exponent mod 3.
- **Risks / study notes:** Complex mixed integer/FPU optimization; known 1-ulp non-correct rounding in tests.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_cbrtf.S`
- **Purpose / symbols / deps / integration:** Float `cbrtf` variant with smaller polynomial (`f1..f3`) and same decomposition/factor strategy.
- **Risks / study notes:** Same algorithmic sensitivity; explicitly called out in `libm-test-ulps`.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_cbrtl.S`
- **Purpose / symbols / deps / integration:** Long-double `cbrtl` version with extended polynomial (`f1..f8`) and 16-byte factor entries.
- **Risks / study notes:** Very format-specific exponent/sign handling for 80-bit extended values.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_ceil.c`
- **Purpose / symbols / deps / integration:** Double `ceil` generated by `s_nearestint_387_template.c` with `FE_UPWARD`.
- **Risks / study notes:** Template-driven; behavior tied to control-word manipulation in shared template.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_ceilf.c`
- **Purpose / symbols / deps / integration:** Float `ceilf` using same template and rounding-mode selection.
- **Risks / study notes:** Verify alias macro names reflect intended symbol mapping conventions.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_expm1.S`
- **Purpose / symbols / deps / integration:** Double `expm1` custom implementation for cancellation-safe `exp(x)-1`, with range classification and x87 decomposition.
- **Risks / study notes:** Large negative path returns `-1`; branch thresholds and control-word rounding are critical.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_expm1l.S`
- **Purpose / symbols / deps / integration:** Generates `expm1l` by defining `USE_AS_EXPM1L` and including `e_expl.S`.
- **Risks / study notes:** Must read `e_expl.S`’s `USE_AS_EXPM1L` code path for true behavior.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_f32xaddf64.c`
- **Purpose / symbols / deps / integration:** Implements `_Float32x` add from `_Float64` inputs; temporarily forces x87 double precision to avoid double rounding.
- **Risks / study notes:** Requires careful CW restore; `CHECK_NARROW_ADD` enforces correctness assumptions.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_f32xdivf64.c`
- **Purpose / symbols / deps / integration:** `_Float32x` divide using round-to-odd narrowing macro on long-double intermediates.
- **Risks / study notes:** Macro-heavy; correctness tied to `math-narrow.h` machinery and long-double layout union.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_f32xmulf64.c`
- **Purpose / symbols / deps / integration:** `_Float32x` multiply with round-to-odd narrowing macro.
- **Risks / study notes:** Same dependency and verification considerations as divide variant.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_f32xsubf64.c`
- **Purpose / symbols / deps / integration:** `_Float32x` subtract; temporary double-precision CW plus `math_narrow_eval`.
- **Risks / study notes:** Same CW save/restore risk as add.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_fdim.c`
- **Purpose / symbols / deps / integration:** Double `fdim`: returns `0` if `x<=y`, else computes `x-y` with CW forced to double precision to avoid double rounding; sets `ERANGE` on overflow.
- **Risks / study notes:** Distinguishes finite overflow from infinite inputs.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_finite.S`
- **Purpose / symbols / deps / integration:** Bit-hack `__finite` for double classification without branches.
- **Risks / study notes:** Opaque arithmetic trick; ensure assumptions match IEEE binary64 encoding.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_finitef.S`
- **Purpose / symbols / deps / integration:** Float equivalent of branchless finiteness test.
- **Risks / study notes:** Same encoding dependency for binary32.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_finitel.S`
- **Purpose / symbols / deps / integration:** Long-double finiteness check via exponent-field test.
- **Risks / study notes:** Depends on 80-bit extended word layout.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_floor.c`
- **Purpose / symbols / deps / integration:** Double `floor` via nearest-int template with `FE_DOWNWARD`.
- **Risks / study notes:** Template path centralizes behavior; rounding-mode switching correctness is key.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_floorf.c`
- **Purpose / symbols / deps / integration:** Float `floorf` template instantiation.
- **Risks / study notes:** Same as above with float ABI symbols.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_frexp.S`
- **Purpose / symbols / deps / integration:** Double `frexp`: normalizes significand to [0.5,1), handles subnormals by scaling (`two54`), writes exponent out-parameter.
- **Risks / study notes:** In-place stack-argument rewriting is subtle; verify calling-convention assumptions.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_frexpf.S`
- **Purpose / symbols / deps / integration:** Float `frexpf` analog using `two25`.
- **Risks / study notes:** Same structure and subnormal handling risks as double version.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_frexpl.S`
- **Purpose / symbols / deps / integration:** Long-double `frexpl` with subnormal scaling (`two64`) and explicit NaN/Inf quieting path.
- **Risks / study notes:** 80-bit format bitfields make this hard to maintain.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_isinfl.c`
- **Purpose / symbols / deps / integration:** C bit-level `isinfl` for long double; returns sign-sensitive infinity indicator.
- **Risks / study notes:** Uses explicit-integer-bit quirks of x87 extended format; nonportable logic by design.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_llrint.S`
- **Purpose / symbols / deps / integration:** Double `llrint` by `fistpll` according to current rounding mode.
- **Risks / study notes:** Invalid exceptions on out-of-range conversions propagate per hardware.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_llrintf.S`
- **Purpose / symbols / deps / integration:** Float `llrintf` same pattern as double.
- **Risks / study notes:** Same conversion exception behavior.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_llrintl.S`
- **Purpose / symbols / deps / integration:** Long-double `llrintl` same pattern.
- **Risks / study notes:** Depends on x87 integer-store semantics.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_log1p.S`
- **Purpose / symbols / deps / integration:** Double `log1p`, choosing `fyl2xp1` for `|x|<0.29`, otherwise `log(1+x)` path.
- **Risks / study notes:** Near-`-1` domain behavior and NaN/Inf handling are sensitive; no explicit alias macro in snippet implies external wrapper linkage.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_log1pl.S`
- **Purpose / symbols / deps / integration:** Long-double `log1pl` with similar threshold logic and extra exponent checks before adding 1.
- **Risks / study notes:** Uses long-double constant for limit; negative-large guard prevents invalid intermediate.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_logb.S`
- **Purpose / symbols / deps / integration:** Double `logb` via `fxtract` exponent extraction.
- **Risks / study notes:** Special cases handled by x87 instruction behavior; minimal software guards.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_logbf.S`
- **Purpose / symbols / deps / integration:** Float `logbf` using same `fxtract` pattern.
- **Risks / study notes:** Same hardware-defined corner semantics.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_logbl.c`
- **Purpose / symbols / deps / integration:** Long-double `logbl` inline asm `fxtract`.
- **Risks / study notes:** Relies on extended-format exponent extraction behavior.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_lrint.S`
- **Purpose / symbols / deps / integration:** Double `lrint` via `fistpl` in current rounding mode.
- **Risks / study notes:** Out-of-range/NaN conversions raise invalid as per FPU.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_lrintf.S`
- **Purpose / symbols / deps / integration:** Float `lrintf` analog.
- **Risks / study notes:** Same as double path.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_lrintl.S`
- **Purpose / symbols / deps / integration:** Long-double `lrintl` analog.
- **Risks / study notes:** Same conversion caveats.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_nearbyint.S`
- **Purpose / symbols / deps / integration:** Double `nearbyint`: `frndint` with saved/restored env so inexact is not raised.
- **Risks / study notes:** Depends on `fnstenv/fldenv` side effects and env layout.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_nearbyintf.S`
- **Purpose / symbols / deps / integration:** Float `nearbyintf` same env-save approach.
- **Risks / study notes:** Same hazard profile.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_nearbyintl.S`
- **Purpose / symbols / deps / integration:** Long-double `nearbyintl` variant with extra status-word manipulation before restoring env.
- **Risks / study notes:** The `andl/orl` tweak is subtle and worth focused review.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_nextafterl.c`
- **Purpose / symbols / deps / integration:** Long-double nextafter implementation with explicit bit-manipulation of 80-bit format; raises underflow/overflow and sets `ERANGE`.
- **Risks / study notes:** Very delicate format-specific arithmetic; high regression risk on ABI/layout changes.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_nexttoward.c`
- **Purpose / symbols / deps / integration:** Double `nexttoward` towards long-double target, manipulating binary64 bits and raising appropriate flags.
- **Risks / study notes:** Mixed-precision comparison/corner handling must align with IEEE and errno expectations.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_nexttowardf.c`
- **Purpose / symbols / deps / integration:** Float `nexttowardf` toward long-double target; bitwise ulp step logic with overflow/underflow signaling.
- **Risks / study notes:** Similar precision-domain risks as double variant.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_remquo.S`
- **Purpose / symbols / deps / integration:** Double `remquo` using `fprem1` loop; decodes low quotient bits from x87 status word and applies sign.
- **Risks / study notes:** Quotient-bit decode (`0xef2a60` table trick) is compact but non-obvious.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_remquof.S`
- **Purpose / symbols / deps / integration:** Float `remquof` same `fprem1`+status decoding approach.
- **Risks / study notes:** Same quotient-congruence extraction complexity.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_remquol.S`
- **Purpose / symbols / deps / integration:** Long-double `remquol` variant with sign extraction from long-double sign word.
- **Risks / study notes:** Same algorithm, with 80-bit sign-field handling sensitivity.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_rint.S`
- **Purpose / symbols / deps / integration:** Double `rint` as direct `frndint` respecting current rounding mode.
- **Risks / study notes:** Unlike `nearbyint`, may raise inexact.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_rintf.S`
- **Purpose / symbols / deps / integration:** Float `rintf` analog.
- **Risks / study notes:** Same distinction vs nearbyint.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_rintl.c`
- **Purpose / symbols / deps / integration:** Long-double `rintl` inline asm `frndint`.
- **Risks / study notes:** Hardware rounding/exception behavior is primary source of semantics.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_scalbln.c`
- **Purpose / symbols / deps / integration:** Stub note that `scalbln` is aliased to `scalbn` on this target.
- **Risks / study notes:** Alias correctness lives in asm files/symbol maps.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_scalblnf.c`
- **Purpose / symbols / deps / integration:** Stub note for `scalblnf` aliasing `scalbnf`.
- **Risks / study notes:** No standalone logic.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_scalblnl.c`
- **Purpose / symbols / deps / integration:** Stub note for `scalblnl` aliasing `scalbnl`.
- **Risks / study notes:** No standalone logic.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_scalbn.S`
- **Purpose / symbols / deps / integration:** Double `scalbn` via `fildl(n)` + `fscale`, with narrow-eval and alias to `scalbln`; includes old compat symbol.
- **Risks / study notes:** Symbol-version compatibility in libc is key integration point.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_scalbnf.S`
- **Purpose / symbols / deps / integration:** Float `scalbnf` analog with alias to `scalblnf`.
- **Risks / study notes:** Same compatibility and narrowing concerns.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_scalbnl.S`
- **Purpose / symbols / deps / integration:** Long-double `scalbnl` analog with alias to `scalblnl`.
- **Risks / study notes:** No narrowing macro; relies on extended precision semantics.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_significand.S`
- **Purpose / symbols / deps / integration:** Double `significand` via `fxtract`, discarding exponent.
- **Risks / study notes:** Legacy API; semantics tied to x87 extraction behavior.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_significandf.S`
- **Purpose / symbols / deps / integration:** Float `significandf` same method.
- **Risks / study notes:** Same caveats.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_significandl.c`
- **Purpose / symbols / deps / integration:** Long-double `significandl` inline asm `fxtract`.
- **Risks / study notes:** Format-specific but straightforward.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_trunc.c`
- **Purpose / symbols / deps / integration:** Double `trunc` via nearest-int template using `FE_TOWARDZERO`.
- **Risks / study notes:** Template logic central; ensure mode-switch restore correctness.

## `sources/base-system/glibc/sysdeps/i386/fpu/s_truncf.c`
- **Purpose / symbols / deps / integration:** Float `truncf` template instantiation.
- **Risks / study notes:** Same.

## `sources/base-system/glibc/sysdeps/i386/fpu/w_exp.c`
- **Purpose / symbols / deps / integration:** Includes generic wrapper `math/w_exp.c` for errno/compat behavior around ieee exp core.
- **Risks / study notes:** Wrapper-level policy changes propagate here without local code.

## `sources/base-system/glibc/sysdeps/i386/fpu/w_exp10_compat.c`
- **Purpose / symbols / deps / integration:** Compatibility wrapper selection for exp10; shared builds set `NO_COMPAT_NEEDED` because i386 has optimized `__ieee754_exp10`.
- **Risks / study notes:** Dual include-path (`SHARED` vs static) can diverge if templates change.

## `sources/base-system/glibc/sysdeps/i386/fpu/w_exp2.c`
- **Purpose / symbols / deps / integration:** Pulls in generic `w_exp2.c` wrapper.
- **Risks / study notes:** Depends on wrapper template behavior for error handling.

## `sources/base-system/glibc/sysdeps/i386/fpu/w_log.c`
- **Purpose / symbols / deps / integration:** Generic `log` wrapper include for policy around ieee core.
- **Risks / study notes:** No local algorithm, but ABI/errno behavior comes from included file.

## `sources/base-system/glibc/sysdeps/i386/fpu/w_log2.c`
- **Purpose / symbols / deps / integration:** Generic `log2` wrapper include.
- **Risks / study notes:** Same wrapper dependency considerations.

## `sources/base-system/glibc/sysdeps/i386/fpu/w_pow.c`
- **Purpose / symbols / deps / integration:** Generic `pow` wrapper include around i386 `__ieee754_pow`.
- **Risks / study notes:** Wrapper policy (errno, special errors) should be reviewed alongside asm core behavior.

## `sources/base-system/glibc/sysdeps/i386/fpu/w_sqrt.c`
- **Purpose / symbols / deps / integration:** Non-compat sqrt wrapper explicitly avoids inline `__ieee754_sqrt` redirection due to known rounding issues; binds external asm core carefully.
- **Risks / study notes:** Important correctness workaround; macro undef/redef sequence is integration-critical.

## `sources/base-system/glibc/sysdeps/i386/fpu/w_sqrt_compat.c`
- **Purpose / symbols / deps / integration:** Compatibility sqrt wrapper with same “avoid inline ieee sqrt” workaround as `w_sqrt.c`.
- **Risks / study notes:** Must stay in sync with `w_sqrt.c` to avoid regressions between default and compat symbols.

