# Research: sources/base-system/glibc/math/w_tgamma_template.c

Source group: `group-002464-738a80081cef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/math/w_sqrt_template.c`

- **Purpose:** Generic wrapper-template implementation of `sqrt`-family entry points that adds `errno` handling for domain errors, then delegates to IEEE core sqrt.
- **Important symbols/config:**
  - `__USE_WRAPPER_TEMPLATE` gates whether this type-specific wrapper is emitted.
  - `M_DECL_FUNC(__sqrt)`, `FLOAT`, `M_SUF(...)`, `M_LIT(...)` drive per-floating-type generation.
  - Domain check: `isless(x, 0.0)`; sets `errno = EDOM` for strictly negative values.
  - Aliasing: `declare_mgen_alias(__sqrt, sqrt)` and `declare_mgen_alias_narrow(...)`.
- **Dependencies:** `errno.h`, `fenv.h`, `math.h`, `math_private.h`, `math-narrow-alias.h`; temporary symbol hiding around `math.h` include to avoid redirect collisions.
- **Integration role:** Sits between public `sqrt*` API symbols and `__ieee754_sqrt*` backends, standardizing wrapper behavior across float types.
- **Risks/edge behavior:** Uses `isless`, so `-0.0` is not treated as domain error; NaN won’t trigger EDOM via this branch. Wrapper sets `errno` but does not raise/inspect FP exceptions directly.
- **Study notes:** Compare with non-template compat wrappers to understand how modern errno-only behavior differs from legacy SVID error paths.

---

### FILE: `sources/base-system/glibc/math/w_sqrtf_compat.c`

- **Purpose:** Legacy SVID compatibility wrapper for `sqrtf` with versioned symbol export for older ABI consumers.
- **Important symbols/config:**
  - Built only when `LIBM_SVID_COMPAT && SHLIB_COMPAT(libm, GLIBC_2_0, GLIBC_2_43)`.
  - `__sqrtf_svid(float)` checks `x < 0` and `_LIB_VERSION != _IEEE_`; dispatches to `__kernel_standard_f(..., 126)` for “sqrt(negative)”.
  - `compat_symbol(..., sqrtf, GLIBC_2_0)` binds old ABI symbol.
- **Dependencies:** `math.h`, `math_private.h`, `math-svid-compat.h`, `libm-alias-float.h`.
- **Integration role:** Preserves historical libm error-reporting semantics for old symbol versions while current wrappers/backends exist separately.
- **Risks/edge behavior:** Behavior depends on global `_LIB_VERSION`; may diverge from pure IEEE/modern POSIX expectations. Compatibility range end (`GLIBC_2_43`) is a maintenance boundary to watch.
- **Study notes:** Track kernel_standard code `126` mapping in SVID tables to understand user-visible errno/exception/message behavior.

---

### FILE: `sources/base-system/glibc/math/w_sqrtl_compat.c`

- **Purpose:** SVID-style long-double `sqrtl` wrapper with legacy error routing.
- **Important symbols/config:**
  - Enabled by `LIBM_SVID_COMPAT`.
  - `__sqrtl(long double)` routes negative non-IEEE mode inputs to `__kernel_standard_l(..., 226)`.
  - Otherwise returns `__ieee754_sqrtl(x)`.
  - Exports aliases via `libm_alias_ldouble(__sqrt, sqrt)` and narrow alias macro.
- **Dependencies:** `math.h` (with temporary `f64xsqrtf128` hide), `math_private.h`, `math-svid-compat.h`, `math-narrow-alias.h`, `libm-alias-ldouble.h`.
- **Integration role:** Long-double compatibility layer parallel to float/double compat wrappers.
- **Risks/edge behavior:** Same `_LIB_VERSION` global-mode dependence; symbol hiding around include indicates fragile namespace/redirect interactions.
- **Study notes:** Useful to compare alias macro expansion with template-based path to see how long-double ABIs are unified or specialized.

---

### FILE: `sources/base-system/glibc/math/w_tgamma_compat.c`

- **Purpose:** SVID-compatible `tgamma` (double) wrapper, derived from SunPro-origin logic, with legacy kernel_standard error signaling.
- **Important symbols/config:**
  - Enabled by `LIBM_SVID_COMPAT`.
  - Calls `__ieee754_gamma_r(x, &local_signgam)`.
  - Error gate when result non-finite/zero and input finite or negative infinity, and `_LIB_VERSION != _IEEE_`.
  - Cases:
    - `x == 0.0` -> `__kernel_standard(..., 50)` (pole)
    - negative integer -> `...41` (domain)
    - `y == 0` -> `errno = ERANGE` (underflow)
    - else -> `...40` (overflow)
  - Applies sign via `local_signgam`.
- **Dependencies:** `errno.h`, `math.h`, `math_private.h`, `math-svid-compat.h`, `libm-alias-double.h`.
- **Integration role:** Double-precision compatibility entry point preserving historical libm behavior and symbolic error codes.
- **Risks/edge behavior:** Mixed handling style (sometimes kernel_standard return path, sometimes direct errno set) can complicate behavioral guarantees.
- **Study notes:** Compare code numbers `40/41/50` with float/long-double variants (`140/141/150`, `240/241/250`) for precision-specific error tables.

---

### FILE: `sources/base-system/glibc/math/w_tgamma_template.c`

- **Purpose:** Modern template wrapper for `tgamma` that standardizes errno behavior across floating types without SVID kernel_standard dispatch.
- **Important symbols/config:**
  - Guarded by `__USE_WRAPPER_TEMPLATE`.
  - Calls type-suffixed reentrant core: `M_SUF(__ieee754_gamma)_r(x, &local_signgam)`.
  - Error gate similar to compat path; sets errno:
    - `x == 0` -> `ERANGE` (pole)
    - negative integer -> `EDOM` (domain)
    - otherwise overflow/underflow -> `ERANGE`
  - Returns signed magnitude using `local_signgam`.
  - Exports via `declare_mgen_alias(__tgamma, tgamma)`.
- **Dependencies:** `errno.h`, `fenv.h`, `math.h`, `math_private.h`.
- **Integration role:** Type-generic primary wrapper path for non-compat builds/types.
- **Risks/edge behavior:** Collapses overflow/underflow into same errno (`ERANGE`) and does not use kernel_standard legacy codes; behavior differs intentionally from SVID wrappers.
- **Study notes:** Key file for understanding glibc’s post-SVID direction: keep IEEE core math, add minimal errno policy in wrappers.

---

### FILE: `sources/base-system/glibc/math/w_tgammaf_compat.c`

- **Purpose:** Float SVID compatibility shim for `tgammaf` with old symbol version binding.
- **Important symbols/config:**
  - Built under `LIBM_SVID_COMPAT && SHLIB_COMPAT(libm, GLIBC_2_1, GLIBC_2_43)`.
  - `__tgammaf_svid` computes `y = __tgammaf(x)`, then applies legacy error handling if non-IEEE mode.
  - Kernel codes:
    - `150` pole, `141` domain, `140` overflow; underflow uses `errno = ERANGE`.
  - Export: `compat_symbol(..., tgammaf, GLIBC_2_1)`.
- **Dependencies:** `errno.h`, `math.h`, `stddef.h`, `math_private.h`, `math-svid-compat.h`, `libm-alias-float.h`, `shlib-compat.h`.
- **Integration role:** ABI compatibility bridge for older `tgammaf` callers.
- **Risks/edge behavior:** Calls public `__tgammaf` first, then applies SVID post-checking; potential subtle differences versus direct core-call wrappers if upstream `__tgammaf` behavior changes.
- **Study notes:** Good example of compatibility layering on top of existing wrapper instead of directly invoking `__ieee754_*_r`.

---

### FILE: `sources/base-system/glibc/math/w_tgammal_compat.c`

- **Purpose:** Long-double SVID compatibility wrapper for `tgammal`.
- **Important symbols/config:**
  - Enabled by `LIBM_SVID_COMPAT`.
  - Calls `__ieee754_gammal_r(x, &local_signgam)`.
  - Legacy error routing when non-IEEE mode:
    - `250` pole (`x==0`)
    - `241` domain (negative integer)
    - underflow -> `errno = ERANGE`
    - `240` overflow
  - Applies sign and exports alias via `libm_alias_ldouble(__tgamma, tgamma)`.
- **Dependencies:** `errno.h`, `math.h`, `math_private.h`, `math-svid-compat.h`, `libm-alias-ldouble.h`.
- **Integration role:** Long-double counterpart to double/float compatibility wrappers.
- **Risks/edge behavior:** Depends on `_LIB_VERSION` global mode and legacy kernel_standard machinery; behavior intentionally not identical to template wrappers.
- **Study notes:** Together with `w_tgamma_template.c`, this shows dual-track design: modern errno wrappers plus retained historical ABI semantics.

