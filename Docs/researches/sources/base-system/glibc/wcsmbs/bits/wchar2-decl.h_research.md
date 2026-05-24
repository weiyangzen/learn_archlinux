# Research: sources/base-system/glibc/wcsmbs/bits/wchar2-decl.h

Source group: `group-003281-39173c5f14d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/wcsmbs/bits/wchar-ldbl.h`

- **Purpose**: Internal `<wchar.h>` companion for `-mlong-double-64`/long-double ABI compatibility. It rewires wide-character APIs so public names resolve to ABI-appropriate symbols.
- **Important symbols/configuration**:
  - Gatekeeping: `_WCHAR_H` required.
  - Redirection macros: `__LDBL_REDIR_DECL`, `__LDBL_REDIR1_DECL`, `__LDBL_REDIR2_DECL`.
  - Feature switches: `__USE_ISOC95`, `__USE_UNIX98`, `__USE_ISOC99`, `__USE_GNU`.
  - ABI/behavior switches: `__LDBL_COMPAT`, `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI`, `__GLIBC_USE(DEPRECATED_SCANF)`, `__GLIBC_USE(C23_STRTOL)`, `__USE_FORTIFY_LEVEL`.
- **Dependencies**: Relies on glibc internal redirection macro framework and feature-test macro state established before/inside `<wchar.h>`.
- **Integration role**: Bridges user-visible wchar I/O/parse/convert functions (`wprintf`/`wscanf` family, `wcstold`, fortify `_chk` printf variants) to the correct symbol set (`__nldbl_*`, `*ieee128`, etc.) without changing caller source.
- **Risks**:
  - Mis-set feature/ABI macros can redirect to wrong symbol family (link/runtime ABI issues).
  - Compile-time `#error` branches intentionally hard-fail inconsistent include/config states.
  - `scanf` variant routing differs across C23/C99 and deprecated mode; behavior changes if macro policy changes.
- **Study notes**:
  - Read alongside glibc’s long-double redirect macro definitions to understand generated prototypes.
  - Track three dimensions together: standards mode, deprecated scanf policy, and long-double ABI mode.

## `sources/base-system/glibc/wcsmbs/bits/wchar2-decl.h`

- **Purpose**: Declaration-only layer for fortified wchar APIs: `_chk` entry points, plain aliases, and warning aliases used by inline wrappers.
- **Important symbols/configuration**:
  - Guarding: `_BITS_WCHAR2_DECL_H`, `_WCHAR_H`.
  - Pattern repeated per API: `__foo_chk`, `__foo_alias`, `__foo_chk_warn`.
  - Redirection helpers: `__REDIRECT_NTH`, `__REDIRECT_FORTIFY_NTH`, `__REDIRECT_NTH_LDBL`, `__REDIRECT`.
  - Conditional exposure: `__USE_GNU`, `__USE_XOPEN2K8`, `__USE_MISC`, `__USE_FORTIFY_LEVEL > 1`.
- **Dependencies**: Depends on glibc attributes/macros (`__warnattr`, `__THROW`, `__wur`), internal stdio/types (`__FILE`, `__gnuc_va_list`, `mbstate_t`), and long-double redirect support for `swprintf`/`vswprintf`.
- **Integration role**: Supplies the ABI-level function declarations consumed by `bits/wchar2.h` inline fortify wrappers and by libc internals.
- **Risks**:
  - Signature drift between declarations and actual libc symbols would break fortify dispatch.
  - Warning aliases are compile-time diagnostics only; weak object-size knowledge can limit protection.
  - Heavy macro indirection can hide which concrete symbol is called in debugging.
- **Study notes**:
  - This file defines the contract; behavior lives in libc implementations and `wchar2.h` wrapper logic.
  - Useful to map function triads (`_alias/_chk/_chk_warn`) before reading wrapper code.

## `sources/base-system/glibc/wcsmbs/bits/wchar2.h`

- **Purpose**: Fortify wrapper implementations for wchar APIs. Performs object-size checks and routes calls to normal aliases or checked `_chk` variants.
- **Important symbols/configuration**:
  - Core fortify helpers: `__glibc_objsize`, `__glibc_objsize0`, `__glibc_fortify`, `__glibc_fortify_n`, `__glibc_safe_or_unknown_len`, `__glibc_unsafe_len`.
  - Compiler-mode branches:
    - `__va_arg_pack` path (GCC-style varargs forwarding),
    - `__fortify_use_clang` overloadable path,
    - macro fallback for non-C++ in some cases.
  - Feature gates: `__USE_GNU`, `__USE_MISC`, `__USE_XOPEN2K8`, `__USE_FORTIFY_LEVEL`.
  - Hard assumption: local `__WCHAR_MB_LEN_MAX` set to `16` with compile-time consistency check against `MB_LEN_MAX` if defined.
- **Dependencies**: Requires declarations from `wchar2-decl.h` (`__*chk`, aliases, warn variants) and glibc fortify macro infrastructure.
- **Integration role**: This is the public-call interception layer in fortified builds; it enforces bounds-aware dispatch for copy/concat/format/convert wide-char routines.
- **Risks**:
  - Protection quality depends on compiler object-size inference; unknown sizes fall back to unchecked alias.
  - Different compiler/C++ paths can produce subtle diagnostic/behavior differences.
  - Varargs wrapper branches (`swprintf`, `wprintf`, `fwprintf`) are macro/compiler-sensitive and easy to misread.
- **Study notes**:
  - Follow one API end-to-end (e.g., `wcsncpy` or `fgetws`) to internalize the fortify decision pattern.
  - Compare char-string fortify headers for shared design and divergence in wchar-specific size scaling (`sizeof(wchar_t)`).

