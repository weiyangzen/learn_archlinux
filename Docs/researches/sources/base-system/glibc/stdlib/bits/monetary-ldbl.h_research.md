# Research: sources/base-system/glibc/stdlib/bits/monetary-ldbl.h

Source group: `group-002604-1ff706656f6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/stdlib/bits/monetary-ldbl.h`
- **Purpose:** Declares long-double ABI redirections for monetary formatting APIs when glibc is built/used in `-mlong-double-64` compatibility mode.
- **Important symbols/config:** `_MONETARY_H` include guard enforcement; `__LDBL_REDIR_DECL(strfmon)`; GNU extension gate `__USE_GNU` for `strfmon_l`.
- **Dependencies:** Relies on `<monetary.h>` inclusion order and redirection macros (`__LDBL_REDIR_DECL`) defined elsewhere in glibc headers.
- **Integration role:** Part of glibc’s public-header ABI shim layer, making caller-visible `long double` functions resolve to ABI-appropriate implementations.
- **Risks:** Mis-inclusion (direct include) is blocked; incorrect feature-test macros may hide `strfmon_l`; ABI mismatch risk if redirection macros/config are inconsistent across translation units.
- **Study notes:** This file is declaration-only; behavior is determined by macro machinery and libc symbol versioning outside this snippet.

### `sources/base-system/glibc/stdlib/bits/stdlib-float.h`
- **Purpose:** Provides an inline `atof` implementation that delegates to `strtod`, primarily for optimization and consistency.
- **Important symbols/config:** `_STDLIB_H` enforcement; `__USE_EXTERN_INLINES` gate; `__extern_inline`; `__NTH(atof(...))`.
- **Dependencies:** Depends on `strtod` declaration/definition from `<stdlib.h>` path and glibc inline/no-throw macro infrastructure.
- **Integration role:** Ensures `atof` in headers can inline into callers while keeping conversion semantics centralized in `strtod`.
- **Risks:** Inline behavior differs by compiler flags (`__USE_EXTERN_INLINES`); no error-reporting improvements vs `strtod` (classic `atof` caveat remains).
- **Study notes:** Useful for tracing why `atof` often has no standalone heavy implementation path in optimized builds.

### `sources/base-system/glibc/stdlib/bits/stdlib-ldbl.h`
- **Purpose:** Maps `long double`-related stdlib APIs to compatible backend symbols depending on glibc long-double ABI mode.
- **Important symbols/config:** `_STDLIB_H` check; feature gates `__USE_ISOC99`, `__USE_GNU`, `__USE_MISC`, `__GLIBC_USE(IEC_60559_BFP_EXT_C23)`; mode switches `__LDBL_COMPAT`, `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI`; redirection macro `__LDBL_REDIR1_DECL`.
- **Dependencies:** Requires redirection macro framework and backend symbols like `strtod`, `__strtoieee128`, locale variants, `strfromd`/`__strfromieee128`, and `q*` conversion families.
- **Integration role:** Core ABI adaptation layer so source-level APIs (`strtold`, `strfroml`, `qecvt`, etc.) stay stable while binary targets vary by architecture/ABI policy.
- **Risks:** Compile-time `#error` path if included without a valid redirection scenario; subtle ABI/runtime mismatches possible if toolchain/glibc config disagree on long-double mode.
- **Study notes:** This file captures transition pressure between legacy long-double ABIs and float128-based ABIs; macro conditions are critical to understand per-target behavior.

### `sources/base-system/glibc/stdlib/bits/stdlib.h`
- **Purpose:** Supplies fortified wrapper declarations/overloads for selected stdlib functions to improve compile-time/runtime buffer safety diagnostics.
- **Important symbols/config:** `_STDLIB_H` guard; fortified entry points and aliases such as `__realpath_chk`, `__ptsname_r_chk`, `__wctomb_chk`, `__mbstowcs_chk`, `__wcstombs_chk`; warning redirects (`*_chk_warn`); macros `__fortify_function`, `__fortify_clang_warning_only_if_*`, `__glibc_objsize`, `__glibc_fortify`, `__glibc_fortify_n`.
- **Dependencies:** Depends on glibc fortify infrastructure, compiler builtins (`__builtin_constant_p`), object-size analysis, and feature availability like `_LIBC_LIMITS_H_`/`PATH_MAX`.
- **Integration role:** Header-level hardening layer in front of libc symbols, balancing compatibility (aliases) with stronger diagnostics and checked calls.
- **Risks:** Behavior is compiler/macro sensitive; diagnostics differ between Clang/non-Clang paths; object-size unknown cases fall back to alias paths; `wctomb` assumes internal `MB_LEN_MAX` constant (guarded by compile-time check).
- **Study notes:** Good file for understanding glibc’s dual strategy: static warnings where possible, checked runtime entry points otherwise.



