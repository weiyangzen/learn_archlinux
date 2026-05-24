# Research: sources/base-system/glibc/misc/bits/syslog-ldbl.h

Source group: `group-002471-6664edd9218c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/misc/bits/err-ldbl.h`
- **Purpose:** Declares long-double ABI redirections for `<err.h>` APIs when `-mlong-double-64` compatibility is active.
- **Important symbols/config:** `_ERR_H` inclusion guard enforcement; `__LDBL_REDIR_DECL` for `warn`, `vwarn`, `warnx`, `vwarnx`, `err`, `verr`, `errx`, `verrx`.
- **Dependencies:** Relies on `<err.h>` setup and glibc redirection macro definitions.
- **Integration role:** Header-layer ABI glue so user code keeps calling standard names while binding to the correct symbol variant.
- **Risks/study notes:** Direct inclusion is forbidden; correctness depends on upstream macro plumbing and target ABI mode.

### FILE: `sources/base-system/glibc/misc/bits/error-ldbl.h`
- **Purpose:** Long-double compatibility specialization for `<error.h>` functions.
- **Important symbols/config:** `_ERROR_H` enforcement; conditional inline wrappers when `__extern_always_inline` and `__va_arg_pack` exist; `__REDIRECT_LDBL` aliases (`__error_alias`, `__error_noreturn`, `__error_at_line_alias`, `__error_at_line_noreturn`); fallback `__LDBL_REDIR_DECL(error)` and `__LDBL_REDIR_DECL(error_at_line)`.
- **Dependencies:** GCC/clang builtin support (`__builtin_constant_p`, vararg pack), glibc redirect macros, `<error.h>` declarations.
- **Integration role:** Preserves optimizer-visible `noreturn` behavior for constant nonzero `status` while still honoring long-double symbol redirection.
- **Risks/study notes:** Compiler-feature-dependent behavior can diverge across toolchains; varargs and inline redirection paths are easy regression points.

### FILE: `sources/base-system/glibc/misc/bits/error.h`
- **Purpose:** Base (non-ldbl-specific) specialization for `<error.h>` inline behavior.
- **Important symbols/config:** `_ERROR_H` enforcement; `__REDIRECT` alias/noreturn pairs for `error` and `error_at_line`; inline wrappers branch on `__builtin_constant_p(__status) && __status != 0`.
- **Dependencies:** Redirect macros, `__extern_always_inline`, `__va_arg_pack`.
- **Integration role:** Gives better diagnostics/optimization by preserving `noreturn` semantics in common constant-status call sites.
- **Risks/study notes:** Same toolchain sensitivity as ldbl variant; wrappers must stay signature/attribute-synchronized with real libc implementations.

### FILE: `sources/base-system/glibc/misc/bits/select-decl.h`
- **Purpose:** Declares helper check functions used by fortified/select macros.
- **Important symbols/config:** `_BITS_SELECT_DECL_H` guard; `_SYS_SELECT_H` enforcement; `__fdelt_chk`; `__fdelt_warn` with `__warnattr("bit outside of fd_set selected")`.
- **Dependencies:** `<sys/select.h>` context and attribute macro definitions.
- **Integration role:** Provides callable hooks for compile-time/runtime FD index bounds validation.
- **Risks/study notes:** Warning/error quality depends on compiler honoring `__warnattr`; runtime checking path depends on `__fdelt_chk` implementation elsewhere.

### FILE: `sources/base-system/glibc/misc/bits/select2.h`
- **Purpose:** Defines checked `__FD_ELT` expansion for fd_set bit indexing.
- **Important symbols/config:** Requires `_SYS_SELECT_H`; includes `bits/select-decl.h`; undef/redef of `__FD_ELT(d)` using GNU statement expression and `__builtin_constant_p`.
- **Dependencies:** `__FD_SETSIZE`, `__NFDBITS`, `__fdelt_warn`, `__fdelt_chk`, compiler GNU extensions.
- **Integration role:** Central fortify-like safety gate for `FD_SET`-family macros, emitting warnings for constant out-of-range descriptors and checks for dynamic values.
- **Risks/study notes:** GNU-extension-heavy macro may be portability-sensitive; macro argument evaluation semantics must remain side-effect safe (current code stores `d` once in `__d`).

### FILE: `sources/base-system/glibc/misc/bits/stab.def`
- **Purpose:** Canonical table of DBX/STABS symbol code definitions via macro invocations.
- **Important symbols/config:** Repeated `__define_stab(name, code, "label")` entries such as `N_FUN`, `N_SO`, `N_LSYM`, etc.; documented overlaps/conflicts (`N_BSLINE`/`N_BROWS`, `N_EHDECL`/`N_MOD2`).
- **Dependencies:** Consumer must define `__define_stab` before including this `.def` file.
- **Integration role:** Shared data source for generating enums/tables/docs of stab constants without duplicating numeric mappings.
- **Risks/study notes:** Historical ambiguities and conflicting numeric assignments are intentional and must be preserved for compatibility; comments are part of semantic context.

### FILE: `sources/base-system/glibc/misc/bits/syslog-decl.h`
- **Purpose:** Declarations for checked syslog entry points used by fortify wrappers.
- **Important symbols/config:** `_BITS_SYSLOG_DECL_H` guard; `_SYS_SYSLOG_H` enforcement; `__syslog_chk` and (under `__USE_MISC`) `__vsyslog_chk` with `__printf__` format attributes.
- **Dependencies:** `<sys/syslog.h>` inclusion path, `__gnuc_va_list`, feature-test macro `__USE_MISC`.
- **Integration role:** Backend declarations that fortify inline wrappers call after deciding check level.
- **Risks/study notes:** Format-attribute indices must remain correct to preserve compiler format checking.

### FILE: `sources/base-system/glibc/misc/bits/syslog-ldbl.h`
- **Purpose:** Long-double ABI compatibility redirections for syslog APIs.
- **Important symbols/config:** `_SYS_SYSLOG_H` enforcement; `__LDBL_REDIR_DECL(syslog)` and optional `vsyslog`; fortified redirections via `__LDBL_REDIR2_DECL(syslog_chk)` and optional `vsyslog_chk` when `__USE_FORTIFY_LEVEL > 0 && defined __fortify_function`.
- **Dependencies:** Long-double redirect macro framework, fortify config macros, `__USE_MISC`.
- **Integration role:** Ensures both normal and fortified syslog paths resolve to ABI-correct long-double symbol variants.
- **Risks/study notes:** Conditional matrix (misc + fortify + ldbl mode) is easy to misconfigure; needs consistency with `bits/syslog.h`.

### FILE: `sources/base-system/glibc/misc/bits/syslog.h`
- **Purpose:** Fortify/checking wrappers for `syslog` and `vsyslog`.
- **Important symbols/config:** Includes `bits/syslog-decl.h`; conditionally includes `bits/syslog-ldbl.h` when `__LDBL_COMPAT` or `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI == 1`; wrapper variants for `__va_arg_pack`, clang overload mode, and C macro fallback; uses `__USE_FORTIFY_LEVEL - 1`.
- **Dependencies:** Fortify infrastructure (`__fortify_function`, `__fortify_use_clang`, overload helpers), varargs builtins, `__USE_MISC`.
- **Integration role:** Frontline header logic that routes public API calls to checked implementations while preserving ABI redirections and compiler diagnostics.
- **Risks/study notes:** Multiple compiler/language-mode branches can diverge behavior; C++ and non-C++ paths differ; verify overload/macro path parity during toolchain upgrades.

