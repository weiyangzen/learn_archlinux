# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-obstack-ldbl-compat-template.c

Source group: `group-002748-584f4d39b69e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/Makeconfig`
Purpose: enables this sysdeps layer early via `ibm128-fcts = yes`.  
Key config/deps: consumed by glibc make logic before subdir Makefiles.  
Integration/risk/study: global switch that gates ieee128 wrapper generation; wrong ordering would miss symbol builds.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/Makefile`
Purpose: central build/test orchestration for IBM-long-double compatibility plus IEEE binary128 wrappers.  
Key symbols/config: `ldbl-extra-routines`, many `CFLAGS-*` with `-mabi=ibmlongdouble` and `-mfloat128`, `routines += ieee128-*`, extensive `tests-internal/tests-special`, scanf/wscanf binary-format test matrices, and explicit object list `ldbl-ibm128-files` with forced ABI flags.  
Deps/integration: ties into many subdirs (`stdio-common`, `wcsmbs`, `debug`, `misc`, `stdlib`, `math`, etc.), shell test scripts, perl/mtrace branches, locale generation.  
Risks/study: ABI-flag mismatches are the core failure mode; nested conditionals are easy to regress when adding new wrappers.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/Versions`
Purpose: symbol-version map exporting `*ieee128` compatibility symbols in `libm`/`libc`.  
Key symbols/config: `LDBL_IBM128_VERSION` include/guard, plus GLIBC version blocks (`2.35`, `2.38`, `2.40`, `2.41`, `2.42`, `2.43`) for newer function sets.  
Deps/integration: binds wrapper object symbols to public ABI and versioned namespaces.  
Risks/study: version-node placement is ABI-critical; duplicates/omissions here break runtime linking compatibility.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/e_scalbf128.c`
Purpose: builds `_Float128` scalb implementation via template.  
Key symbols/config: disables deprecated finite alias emission (`declare_mgen_finite_alias`).  
Deps/integration: `math-type-macros-float128.h` + `math/e_scalb_template.c`.  
Risks/study: alias suppression is intentional for this compat layer; verify no stale `_finite` exports.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-argp-help.c`
Purpose: ieee128 wrappers for `argp_error`/`argp_failure`.  
Key symbols/config: `___ieee128_argp_error`, `___ieee128_argp_failure`, mode flag `PRINTF_LDBL_USES_FLOAT128`, strong aliases to `__argp_*ieee128`.  
Deps/integration: `argp` internals + `libioP` printf-mode plumbing.  
Risks/study: varargs forwarding correctness and mode-flag propagation are key.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-asprintf.c`
Purpose: ieee128 `asprintf` wrapper.  
Key symbols/config: calls `__vasprintf_internal(..., PRINTF_LDBL_USES_FLOAT128)`, exports `__asprintfieee128`.  
Deps/integration: stdarg + libio internal formatter path.  
Risks/study: allocation/error semantics are inherited; wrapper logic is minimal.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-asprintf_chk.c`
Purpose: fortified ieee128 `__asprintf_chk` wrapper.  
Key symbols/config: mode combines `PRINTF_LDBL_USES_FLOAT128` and conditional `PRINTF_FORTIFY`.  
Deps/integration: feeds same internal vasprintf engine with fortify mode.  
Risks/study: flag handling must match glibc fortify contracts.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-dprintf.c`
Purpose: ieee128 `dprintf` wrapper.  
Key symbols/config: `__vdprintf_internal(..., PRINTF_LDBL_USES_FLOAT128)`, strong alias `__dprintfieee128`.  
Deps/integration: libio internal descriptor-print path.  
Risks/study: output semantics rely entirely on internal formatter mode.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-dprintf_chk.c`
Purpose: fortified ieee128 `__dprintf_chk` wrapper.  
Key symbols/config: merges float128 mode with optional `PRINTF_FORTIFY`.  
Deps/integration: routes to `__vdprintf_internal`.  
Risks/study: ensure fortify flag translation stays consistent with non-ieee wrappers.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-err.c`
Purpose: full ieee128 wrapper family for `err.h` (`warn*`, `err*`, `verr*`).  
Key symbols/config: macroized alias/decl/call plumbing; internal calls `__vwarn_internal`/`__vwarnx_internal` with float128 mode; `verr/verrx` exit.  
Deps/integration: err API compatibility surface in libc with ieee128-aware formatting.  
Risks/study: macro indirection can obscure call flow; confirm exit behavior and hidden defs are preserved.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-error.c`
Purpose: ieee128 wrappers for GNU `error`/`error_at_line`.  
Key symbols/config: `__error_internal` and `__error_at_line_internal` called with `PRINTF_LDBL_USES_FLOAT128`.  
Deps/integration: hooks error-reporting APIs into ieee128 formatting path.  
Risks/study: varargs correctness and symbol aliasing are the only local logic.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-fprintf.c`
Purpose: ieee128 `fprintf` wrapper plus local symbol redirection.  
Key symbols/config: calls `__vfprintf_internal(..., PRINTF_LDBL_USES_FLOAT128)`; `asm(".local fprintf ...")` maps local `fprintf` to ieee128 symbol.  
Deps/integration: affects in-object call binding for compatibility mode.  
Risks/study: asm redirection is subtle and ABI-sensitive.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-fprintf_chk.c`
Purpose: fortified ieee128 `__fprintf_chk`.  
Key symbols/config: mode with optional `PRINTF_FORTIFY`; hidden + strong alias export.  
Deps/integration: stdio fortify path for FILE streams.  
Risks/study: must align with fortify expectation for checked variants.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-fscanf.c`
Purpose: ieee128 `fscanf` wrapper.  
Key symbols/config: `__vfscanf_internal(..., SCANF_LDBL_USES_FLOAT128)` alias `__fscanfieee128`.  
Deps/integration: scanf parser long-double interpretation toggle.  
Risks/study: mode bit is the critical behavior switch.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-fwprintf.c`
Purpose: ieee128 wide `fwprintf` wrapper.  
Key symbols/config: `__vfwprintf_internal(..., PRINTF_LDBL_USES_FLOAT128)`.  
Deps/integration: wide-output formatting path.  
Risks/study: wchar formatting conversion correctness delegated to internals.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-fwprintf_chk.c`
Purpose: fortified ieee128 `__fwprintf_chk`.  
Key symbols/config: optional fortify mode OR-ed into float128 mode.  
Deps/integration: checked wide-output API route.  
Risks/study: same fortify-mode consistency risk as other `_chk` wrappers.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-fwscanf.c`
Purpose: ieee128 wide `fwscanf` wrapper.  
Key symbols/config: `__vfwscanf_internal(..., SCANF_LDBL_USES_FLOAT128)`.  
Deps/integration: wide scanf layer (`libioP.h`) with float128 long-double parsing mode.  
Risks/study: include-path variance (`<libioP.h>`) is intentional but easy to overlook during refactors.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc23_fscanf.c`
Purpose: ISOC23 ieee128 `fscanf` wrapper.  
Key symbols/config: mode flags `SCANF_ISOC99_A | SCANF_ISOC23_BIN_CST | SCANF_LDBL_USES_FLOAT128`.  
Deps/integration: adds C23 binary-constant behavior and float128 long-double.  
Risks/study: standards-flag combinations are compatibility-critical.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc23_fwscanf.c`
Purpose: ISOC23 ieee128 wide `fwscanf` wrapper.  
Key symbols/config: same mode trio for wide scanner.  
Deps/integration: `__vfwscanf_internal` C23 path.  
Risks/study: mismatch with narrow flags would create subtle standard divergence.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc23_scanf.c`
Purpose: ISOC23 ieee128 `scanf` (stdin) wrapper.  
Key symbols/config: same C23 mode flags; uses `stdin`.  
Deps/integration: stdin-front wrapper over `__vfscanf_internal`.  
Risks/study: no local validation; parser semantics fully internal.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc23_sscanf.c`
Purpose: ISOC23 ieee128 `sscanf` wrapper.  
Key symbols/config: `_IO_strfile_read` creates FILE facade over input string; same mode flags.  
Deps/integration: string-backed scanning into unified vfscanf engine.  
Risks/study: stack `_IO_strfile` lifetime assumptions must match internal API contract.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc23_swscanf.c`
Purpose: ISOC23 ieee128 wide-string `swscanf` wrapper.  
Key symbols/config: `_IO_strfile_readw`, `_IO_wstrfile_fclose_stack`, C23 mode flags.  
Deps/integration: wide string FILE shim + wide vfscanf engine.  
Risks/study: cleanup call is essential; leaks/corruption if removed.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc23_vfscanf.c`
Purpose: va_list form of ISOC23 ieee128 `vfscanf`.  
Key symbols/config: fixed mode flags; hidden alias.  
Deps/integration: base entry used by higher-level variadic wrappers.  
Risks/study: simple pass-through; wrong flags would fan out broadly.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc23_vfwscanf.c`
Purpose: va_list form of ISOC23 ieee128 `vfwscanf`.  
Key symbols/config: same mode flags into `__vfwscanf_internal`.  
Deps/integration: wide va_list base scanner entry.  
Risks/study: consistency with narrow variant.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc23_vscanf.c`
Purpose: va_list ISOC23 ieee128 `vscanf`.  
Key symbols/config: stdin + C23 mode flags.  
Deps/integration: stdin convenience wrapper.  
Risks/study: no extra safety checks.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc23_vsscanf.c`
Purpose: va_list ISOC23 ieee128 `vsscanf`.  
Key symbols/config: `_IO_strfile_read`, C23 mode flags, hidden alias.  
Deps/integration: shared engine entry for string scans.  
Risks/study: stack FILE shim lifetime correctness.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc23_vswscanf.c`
Purpose: va_list ISOC23 ieee128 `vswscanf`.  
Key symbols/config: `_IO_strfile_readw` + close-stack; C23 mode flags.  
Deps/integration: wide string scan va_list entry.  
Risks/study: function takes mutable `wchar_t *string` (not const), worth checking against upstream API expectations.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc23_vwscanf.c`
Purpose: va_list ISOC23 ieee128 `vwscanf`.  
Key symbols/config: stdin with C23 mode flags.  
Deps/integration: wide stdin convenience wrapper.  
Risks/study: relies entirely on internal parser correctness.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc23_wscanf.c`
Purpose: variadic ISOC23 ieee128 `wscanf`.  
Key symbols/config: mode flags with C23 binary constants support.  
Deps/integration: top-level wide API variant.  
Risks/study: varargs bridge correctness.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc99_fscanf.c`
Purpose: ISOC99 ieee128 `fscanf` wrapper.  
Key symbols/config: `SCANF_ISOC99_A | SCANF_LDBL_USES_FLOAT128`.  
Deps/integration: C99 behavior path in narrow scanning.  
Risks/study: must stay distinct from C23 wrappers.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc99_fwscanf.c`
Purpose: ISOC99 ieee128 wide `fwscanf`.  
Key symbols/config: same two ISOC99+float128 flags.  
Deps/integration: wide C99 scanner mode.  
Risks/study: parity with narrow variant required.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc99_scanf.c`
Purpose: ISOC99 ieee128 `scanf` wrapper (stdin).  
Key symbols/config: same mode bits.  
Deps/integration: input convenience API.  
Risks/study: none beyond flag correctness.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc99_sscanf.c`
Purpose: ISOC99 ieee128 `sscanf` wrapper.  
Key symbols/config: `_IO_strfile_read`; hidden def export.  
Deps/integration: string-based C99 scanner entry.  
Risks/study: stack object lifetime and alias mapping.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc99_swscanf.c`
Purpose: ISOC99 ieee128 `swscanf` wrapper.  
Key symbols/config: wide string FILE shim + close call; ISOC99 flags.  
Deps/integration: wide string scanner entry.  
Risks/study: cleanup must remain paired with readw.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc99_vfscanf.c`
Purpose: va_list ISOC99 ieee128 `vfscanf`.  
Key symbols/config: two mode bits only; hidden alias.  
Deps/integration: base narrow va_list scanner.  
Risks/study: shared by multiple front-ends; regression surface high.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc99_vfwscanf.c`
Purpose: va_list ISOC99 ieee128 `vfwscanf`.  
Key symbols/config: same flags into wide internal scanner.  
Deps/integration: base wide scanner entry.  
Risks/study: consistency with non-wide variant.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc99_vscanf.c`
Purpose: va_list ISOC99 ieee128 `vscanf`.  
Key symbols/config: stdin + ISOC99 flags.  
Deps/integration: convenience wrapper.  
Risks/study: minimal local logic.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc99_vsscanf.c`
Purpose: va_list ISOC99 ieee128 `vsscanf`.  
Key symbols/config: `_IO_strfile_read` string shim; hidden alias.  
Deps/integration: supports vsscanf API for this mode.  
Risks/study: stack shim lifetime.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc99_vswscanf.c`
Purpose: va_list ISOC99 ieee128 `vswscanf`.  
Key symbols/config: wide shim read/close and ISOC99 flags.  
Deps/integration: wide string va_list scanner.  
Risks/study: signature uses mutable input pointer; verify const expectations.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc99_vwscanf.c`
Purpose: va_list ISOC99 ieee128 `vwscanf`.  
Key symbols/config: stdin + ISOC99 flags.  
Deps/integration: wide stdin scanner entry.  
Risks/study: only flag correctness.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-isoc99_wscanf.c`
Purpose: variadic ISOC99 ieee128 `wscanf`.  
Key symbols/config: `SCANF_ISOC99_A | SCANF_LDBL_USES_FLOAT128`.  
Deps/integration: wide API front-end.  
Risks/study: varargs bridge.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-obprintf.c`
Purpose: ieee128 wrappers for `obstack_printf`/`obstack_vprintf`.  
Key symbols/config: both call `__obstack_vprintf_internal(..., PRINTF_LDBL_USES_FLOAT128)`.  
Deps/integration: obstack formatting path in libc.  
Risks/study: varargs to va_list bridge and obstack state handling are delegated.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-obstack_chk.c`
Purpose: fortified ieee128 `__obstack_printf_chk` wrapper.  
Key symbols/config: mode adds `PRINTF_FORTIFY` when `flag>0`.  
Deps/integration: fortify-enabled obstack formatter entry.  
Risks/study: fortify semantics rely on internal handler.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-printf.c`
Purpose: ieee128 `printf` wrapper with local binding redirection.  
Key symbols/config: `__vfprintf_internal(stdout, ..., PRINTF_LDBL_USES_FLOAT128)` and asm local `printf` set to `__printfieee128`.  
Deps/integration: makes local `printf` calls resolve to compat symbol in this build context.  
Risks/study: asm aliasing is fragile across toolchains.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-printf_chk.c`
Purpose: fortified ieee128 `__printf_chk`.  
Key symbols/config: float128 mode + optional fortify bit.  
Deps/integration: checked stdout formatting path.  
Risks/study: must align behavior with generic `_chk` APIs.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-printf_size.c`
Purpose: ieee128 `printf_size` hook adapting `printf_info` semantics.  
Key symbols/config: copies `printf_info`, sets `is_binary128 = info->is_long_double`, then calls internal `__printf_size`.  
Deps/integration: bridges long-double format metadata to binary128-aware handler.  
Risks/study: struct-field contract changes in `printf_info` could break this adaptation.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-qefgcvt.c`
Purpose: non-reentrant ieee128 `qecvt/qfcvt/qgcvt` family instantiation.  
Key symbols/config: template-driven via `efgcvt-template.c`, private renamed static buffers, `SPRINTF` redirected to `___ieee128_sprintf`, aliases to `__q*ieee128`.  
Deps/integration: conversion helpers used by legacy formatting/conversion APIs.  
Risks/study: static buffer ownership and freeres handling are easy leak/race spots.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-qefgcvt_r.c`
Purpose: reentrant ieee128 `qecvt_r/qfcvt_r` instantiation.  
Key symbols/config: template include with `SNPRINTF` redirected to `___ieee128_snprintf`; strong aliases for exported names.  
Deps/integration: thread-safe companion to non-`_r` converters.  
Risks/study: template macro setup must stay synchronized with non-reentrant file.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-scanf.c`
Purpose: ieee128 `scanf` wrapper.  
Key symbols/config: stdin + `SCANF_LDBL_USES_FLOAT128`.  
Deps/integration: top-level narrow scanner variant.  
Risks/study: mode-bit regression would silently parse `%Lf` as IBM format.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-snprintf.c`
Purpose: ieee128 `snprintf` wrapper with hidden/shared aliases and local redirection.  
Key symbols/config: `__vsnprintf_internal(..., PRINTF_LDBL_USES_FLOAT128)`, `ldbl_hidden_def`, optional `__GI____ieee128___snprintf`, asm local `snprintf` binding.  
Deps/integration: internal and shared-lib symbol plumbing for compat ABI.  
Risks/study: symbol-visibility/linker details are high-risk maintenance points.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-snprintf_chk.c`
Purpose: fortified ieee128 `__snprintf_chk`.  
Key symbols/config: bounds precheck `if (slen < maxlen) __chk_fail();`, float128 + fortify mode.  
Deps/integration: checked bounded formatting entry.  
Risks/study: precondition logic is security-sensitive.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-sprintf.c`
Purpose: ieee128 `sprintf` wrapper with local symbol redirection.  
Key symbols/config: `__vsprintf_internal(..., -1, ..., PRINTF_LDBL_USES_FLOAT128)`; hidden alias + asm local mapping.  
Deps/integration: unbounded formatting path for compat ABI.  
Risks/study: unbounded call semantics are inherited and inherently unsafe for callers.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-sprintf_chk.c`
Purpose: fortified ieee128 `__sprintf_chk`.  
Key symbols/config: adds `PRINTF_CHK` unconditionally, optional `PRINTF_FORTIFY`, rejects `slen==0`.  
Deps/integration: checked unbounded-style formatting with explicit size channel.  
Risks/study: `PRINTF_CHK` bit is subtle but required for internal semantics.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-sscanf.c`
Purpose: ieee128 `sscanf` wrapper.  
Key symbols/config: string FILE shim via `_IO_strfile_read`; scanner mode set to float128.  
Deps/integration: string parsing API integration.  
Risks/study: no explicit close for narrow strfile (matching internal stack shim pattern).

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-strfmon.c`
Purpose: ieee128 `strfmon` wrapper.  
Key symbols/config: `__vstrfmon_l_internal(..., _NL_CURRENT_LOCALE, ..., STRFMON_LDBL_USES_FLOAT128)`, weak alias.  
Deps/integration: monetary formatting path with default locale.  
Risks/study: locale source and long-double mode flag are the key behavior controls.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-strfmon_l.c`
Purpose: ieee128 `strfmon_l` wrapper.  
Key symbols/config: passes caller locale + `STRFMON_LDBL_USES_FLOAT128` to `__vstrfmon_l_internal`.  
Deps/integration: locale-explicit monetary formatting.  
Risks/study: weak alias means external symbol resolution policy matters.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-swprintf.c`
Purpose: ieee128 `swprintf` wrapper.  
Key symbols/config: `__vswprintf_internal(..., PRINTF_LDBL_USES_FLOAT128)`.  
Deps/integration: wide bounded formatting path.  
Risks/study: maxlen semantics enforced by internals.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-swprintf_chk.c`
Purpose: fortified ieee128 `__swprintf_chk`.  
Key symbols/config: checks `slen < maxlen`, mode adds fortify as needed.  
Deps/integration: wide checked formatting path.  
Risks/study: bounds check is security-sensitive.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-swscanf.c`
Purpose: ieee128 `swscanf` wrapper.  
Key symbols/config: wide string shim read + close; float128 scan mode.  
Deps/integration: wide string scanning API for compat ABI.  
Risks/study: mandatory close-stack call after scan.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-syslog.c`
Purpose: ieee128 wrappers for `syslog`, `vsyslog`, and `_chk` variants.  
Key symbols/config: `__vsyslog_internal` with float128/fortify modes; multiple strong aliases including double-underscore variant bridge.  
Deps/integration: logging path formatting in libc/misc.  
Risks/study: alias naming complexity (`____ieee128___vsyslog_chk`) is brittle and worth careful symbol-map audits.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vasprintf.c`
Purpose: ieee128 `vasprintf` wrapper.  
Key symbols/config: direct pass-through to `__vasprintf_internal` with float128 mode.  
Deps/integration: va_list allocation formatter path.  
Risks/study: wrapper is thin; memory/error behavior delegated.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vasprintf_chk.c`
Purpose: fortified ieee128 `__vasprintf_chk`.  
Key symbols/config: optional `PRINTF_FORTIFY` mode bit plus float128 mode.  
Deps/integration: checked va_list allocation formatting.  
Risks/study: fortify flag semantics must mirror generic implementation.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vdprintf.c`
Purpose: ieee128 `vdprintf` wrapper.  
Key symbols/config: `__vdprintf_internal(..., PRINTF_LDBL_USES_FLOAT128)`.  
Deps/integration: descriptor-based va_list formatting.  
Risks/study: trivial wrapper; critical point is mode bit.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vdprintf_chk.c`
Purpose: fortified ieee128 `__vdprintf_chk`.  
Key symbols/config: float128 mode with optional fortify bit.  
Deps/integration: checked descriptor formatting.  
Risks/study: consistent `_chk` behavior across family.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vfprintf.c`
Purpose: ieee128 `vfprintf` wrapper.  
Key symbols/config: direct internal call with float128 mode; hidden def.  
Deps/integration: base variadic FILE formatter entry for many callers.  
Risks/study: this is a central compatibility pivot; regressions have broad fallout.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vfprintf_chk.c`
Purpose: fortified ieee128 `__vfprintf_chk`.  
Key symbols/config: mode toggles fortify based on `flag`.  
Deps/integration: checked FILE va_list formatter.  
Risks/study: same flag-consistency concerns.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vfscanf.c`
Purpose: ieee128 `vfscanf` wrapper.  
Key symbols/config: `__vfscanf_internal(..., SCANF_LDBL_USES_FLOAT128)`.  
Deps/integration: base variadic scanner entry.  
Risks/study: parser behavior entirely mode-driven.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vfwprintf.c`
Purpose: ieee128 `vfwprintf` wrapper.  
Key symbols/config: `__vfwprintf_internal(..., PRINTF_LDBL_USES_FLOAT128)`.  
Deps/integration: wide va_list formatter base entry.  
Risks/study: thin wrapper.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vfwprintf_chk.c`
Purpose: fortified ieee128 `__vfwprintf_chk` wrapper.  
Key symbols/config: float128 mode + optional fortify bit.  
Deps/integration: checked wide FILE va_list formatting.  
Risks/study: standard `_chk` consistency.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vfwscanf.c`
Purpose: ieee128 `vfwscanf` wrapper.  
Key symbols/config: `__vfwscanf_internal(..., SCANF_LDBL_USES_FLOAT128)`.  
Deps/integration: wide variadic scanner base entry.  
Risks/study: mode bit correctness.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vobstack_chk.c`
Purpose: fortified ieee128 `__obstack_vprintf_chk` wrapper.  
Key symbols/config: float128 mode + optional fortify; forwards to `__obstack_vprintf_internal`.  
Deps/integration: checked obstack va_list formatting.  
Risks/study: low local complexity; relies on internal enforcement.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vprintf.c`
Purpose: ieee128 `vprintf` wrapper.  
Key symbols/config: `__vfprintf_internal(stdout, ..., PRINTF_LDBL_USES_FLOAT128)`.  
Deps/integration: stdout va_list formatting API.  
Risks/study: central mode bridge for `%Lf`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vprintf_chk.c`
Purpose: fortified ieee128 `__vprintf_chk`.  
Key symbols/config: adds optional fortify bit.  
Deps/integration: checked stdout va_list formatting path.  
Risks/study: must match behavior expectations of `_FORTIFY_SOURCE`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vscanf.c`
Purpose: ieee128 `vscanf` wrapper.  
Key symbols/config: stdin + `SCANF_LDBL_USES_FLOAT128`.  
Deps/integration: variadic stdin scanner API.  
Risks/study: no local validation, purely delegation.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vsnprintf.c`
Purpose: ieee128 `vsnprintf` wrapper.  
Key symbols/config: `__vsnprintf_internal(..., PRINTF_LDBL_USES_FLOAT128)`.  
Deps/integration: bounded va_list formatting.  
Risks/study: delegated bounds semantics.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vsnprintf_chk.c`
Purpose: fortified ieee128 `__vsnprintf_chk`.  
Key symbols/config: precheck `slen < maxlen` triggers `__chk_fail`, optional fortify bit.  
Deps/integration: checked bounded va_list formatting.  
Risks/study: correctness/security depends on exact precheck logic.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vsprintf.c`
Purpose: ieee128 `vsprintf` wrapper.  
Key symbols/config: calls `__vsprintf_internal(..., -1, ..., PRINTF_LDBL_USES_FLOAT128)`.  
Deps/integration: unbounded va_list formatting entry.  
Risks/study: caller-side overflow risk remains by design.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vsprintf_chk.c`
Purpose: fortified ieee128 `__vsprintf_chk`.  
Key symbols/config: adds `PRINTF_CHK`, optional fortify, rejects `slen==0`.  
Deps/integration: checked unbounded-style va_list formatter path.  
Risks/study: `PRINTF_CHK` behavior is easy to miss during maintenance.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vsscanf.c`
Purpose: ieee128 `vsscanf` wrapper.  
Key symbols/config: `_IO_strfile_read` + float128 scan mode.  
Deps/integration: string va_list scanner entry.  
Risks/study: stack FILE shim lifetime assumption.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vswprintf.c`
Purpose: ieee128 `vswprintf` wrapper.  
Key symbols/config: `__vswprintf_internal(..., PRINTF_LDBL_USES_FLOAT128)`.  
Deps/integration: wide bounded va_list formatter.  
Risks/study: thin bridge only.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vswprintf_chk.c`
Purpose: fortified ieee128 `__vswprintf_chk`.  
Key symbols/config: checks `slen < maxlen`; optional fortify mode.  
Deps/integration: checked wide bounded formatter.  
Risks/study: bound check path is security-critical.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vswscanf.c`
Purpose: ieee128 `vswscanf` wrapper.  
Key symbols/config: wide string FILE shim with close; float128 scan mode.  
Deps/integration: wide string va_list scanning.  
Risks/study: proper close call required to avoid resource issues.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vwprintf.c`
Purpose: ieee128 `vwprintf` wrapper.  
Key symbols/config: `__vfwprintf_internal(stdout, ..., PRINTF_LDBL_USES_FLOAT128)`.  
Deps/integration: wide stdout va_list formatting.  
Risks/study: minimal wrapper risk.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vwprintf_chk.c`
Purpose: fortified ieee128 `__vwprintf_chk`.  
Key symbols/config: float128 mode + optional fortify.  
Deps/integration: checked wide stdout va_list formatting.  
Risks/study: same `_chk` flag consistency theme.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-vwscanf.c`
Purpose: ieee128 `vwscanf` wrapper.  
Key symbols/config: stdin + `SCANF_LDBL_USES_FLOAT128`.  
Deps/integration: wide variadic stdin scanner.  
Risks/study: thin delegation.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-wprintf.c`
Purpose: ieee128 `wprintf` wrapper.  
Key symbols/config: variadic bridge to `__vfwprintf_internal(stdout, ..., PRINTF_LDBL_USES_FLOAT128)`.  
Deps/integration: wide top-level printing API.  
Risks/study: varargs path only local logic.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-wprintf_chk.c`
Purpose: fortified ieee128 `__wprintf_chk`.  
Key symbols/config: optional fortify bit added to float128 mode.  
Deps/integration: checked wide print front-end.  
Risks/study: straightforward but security-significant entrypoint.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/ieee128-wscanf.c`
Purpose: ieee128 `wscanf` wrapper.  
Key symbols/config: variadic bridge to `__vfwscanf_internal(stdin, ..., SCANF_LDBL_USES_FLOAT128)`.  
Deps/integration: wide stdin scanning API.  
Risks/study: parser mode fidelity is core.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/libm-alias-float128.h`
Purpose: macro framework for exporting `_Float128` math symbols and ieee128 aliases without exposing internal names incorrectly.  
Key symbols/config: `libm_alias_float128_*` macros, conditional handling of `__HAVE_FLOAT64X` and `__HAVE_FLOAT64X_LONG_DOUBLE`, includes ABI header.  
Deps/integration: used by libm source templates to generate public alias sets.  
Risks/study: macro misuse can create wrong visibility or duplicate symbol definitions across FloatN types.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/math-narrow-alias-float128.h`
Purpose: helper macros for functions returning narrower types when implemented on float128 backend.  
Key symbols/config: conditional weak aliases for `f64x` and ieee128 names when `float64x` is not long double.  
Deps/integration: complements alias-generation in narrow-return math funcs.  
Risks/study: architecture-dependent branching can silently skew exported alias surface.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/math_ldbl.h`
Purpose: compatibility trampoline header for long-double bit-manipulation helpers.  
Key symbols/config: includes next `math_ldbl.h` only when `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI == 0`.  
Deps/integration: header-layer redirection control for old vs redirected ABI builds.  
Risks/study: wrong condition can cause duplicate/incorrect declarations in mixed ABI builds.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/s_nextafterf128.c`
Purpose: provides ieee128 `nextafterl`/`nexttowardl` based on float128 implementation.  
Key symbols/config: includes shared float128 source and aliases `__nextafterieee128` to `__nexttowardieee128`.  
Deps/integration: math lib nextafter/nexttoward compat symbol set.  
Risks/study: alias assumptions rely on identical semantics for this ABI mapping.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/s_nexttowardf128.c`
Purpose: builds `nexttoward` and `nexttowardf` “to_ieee128” helper symbols by template reuse.  
Key symbols/config: temporarily disables weak/libm alias macros, renames internal function macros, then includes ldbl-128 templates.  
Deps/integration: provides conversion-direction helper functions used by versioned exports (`__nexttoward*_to_ieee128`).  
Risks/study: macro-state hygiene is critical; include order mistakes can bleed macro overrides.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/s_significandf128.c`
Purpose: ieee128 significand implementation from shared template.  
Key symbols/config: maps `__significandf128` to `__significandieee128`, suppresses generic alias generation.  
Deps/integration: math template instantiation for compatibility symbol.  
Risks/study: alias suppression ensures only desired exported names appear.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/set-freeres-fp.h`
Purpose: registers ieee128 efgcvt static buffer pointer for freeres cleanup.  
Key symbols/config: `__libc_efgcvtieee128_freemem_ptr` and `call_freeres_fp_funcs` macro.  
Deps/integration: libc shutdown/resource-release path.  
Risks/study: missing hookup would leak static conversion buffers.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/strfromf128.c`
Purpose: imports core `strfromf128` and exposes compat alias.  
Key symbols/config: `weak_alias (strfromf128, __strfromieee128)`.  
Deps/integration: libc string conversion export surface.  
Risks/study: depends on float128 shared implementation behavior.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/strtof128.c`
Purpose: imports `strtof128` and exports `__strtoieee128`.  
Key symbols/config: weak alias only.  
Deps/integration: numeric parsing entry for ieee128 compat ABI.  
Risks/study: locale-independent conversion semantics inherited unchanged.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/strtof128_l.c`
Purpose: locale-aware `strtof128_l` import + compat alias.  
Key symbols/config: weak alias to `__strtoieee128_l`.  
Deps/integration: locale-sensitive parse path.  
Risks/study: aliasing only; behavior lives in shared float128 source.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-isoc99-scanf-ibm128.c`
Purpose: test shim instantiating ISOC99 scanf compatibility test in IBM mode.  
Key symbols/config: single include of shared test body.  
Deps/integration: build-mode difference comes from Makefile CFLAGS (`-mabi=ibmlongdouble`).  
Risks/study: no local logic.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-isoc99-scanf-ieee128.c`
Purpose: same shim for IEEE mode.  
Key symbols/config: shared include; mode selected by `-mfloat128 -mabi=ieeelongdouble`.  
Deps/integration: dual-mode validation matrix.  
Risks/study: mode coverage depends on build flags, not source.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-isoc99-wscanf-ibm128.c`
Purpose: wide ISOC99 IBM-mode shim test.  
Key symbols/config: includes shared wide test body.  
Deps/integration: compiled with IBM ABI flags.  
Risks/study: trivial.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-isoc99-wscanf-ieee128.c`
Purpose: wide ISOC99 IEEE-mode shim test.  
Key symbols/config: include-only; behavior from compile flags.  
Deps/integration: complements IBM variant for parity checks.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-obstack-chk-ibm128.c`
Purpose: IBM-mode shim for fortified obstack test template.  
Key symbols/config: include-only.  
Deps/integration: paired with compile flags and template macros.  
Risks/study: local no-op.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-obstack-chk-ieee128.c`
Purpose: IEEE-mode shim for fortified obstack tests.  
Key symbols/config: include-only.  
Deps/integration: dual ABI validation.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-obstack-chk-ldbl-compat.c`
Purpose: config header for fortified obstack test variant.  
Key symbols/config: `_FORTIFY_SOURCE 2`, selects `__obstack_printf_chk`/`__obstack_vprintf_chk` macros and params.  
Deps/integration: feeds shared `test-obstack-ldbl-compat-template.c`.  
Risks/study: macro wiring mistakes would test wrong function family.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-obstack-ibm128.c`
Purpose: IBM-mode shim for non-fortified obstack tests.  
Key symbols/config: include-only.  
Deps/integration: compile mode drives ABI behavior.  
Risks/study: none.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-obstack-ieee128.c`
Purpose: IEEE-mode shim for non-fortified obstack tests.  
Key symbols/config: include-only.  
Deps/integration: together with IBM file validates both long-double modes.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-obstack-ldbl-compat-template.c`
Purpose: reusable test logic for obstack printf/vprintf long-double behavior.  
Key symbols/config: macro-selected function names, verifies fixed expected string for `%.30Lf` with `long double -1`, uses `support/check.h`.  
Deps/integration: imported by fortified/non-fortified and IBM/IEEE shim files.  
Risks/study: strict string compare can be locale/format-sensitive if environment drifts.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-obstack-ldbl-compat.c`
Purpose: config header for non-fortified obstack template run.  
Key symbols/config: `_FORTIFY_SOURCE 0`, maps to `obstack_printf`/`obstack_vprintf`.  
Deps/integration: baseline counterpart to `_chk` test file.  
Risks/study: macro-level only.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-printf-chk-ibm128.c`
Purpose: IBM-mode shim for fortified printf-family compatibility test.  
Key symbols/config: include-only.  
Deps/integration: build flags choose ABI.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-printf-chk-ieee128.c`
Purpose: IEEE-mode shim for fortified printf-family test.  
Key symbols/config: include-only.  
Deps/integration: completes dual-mode coverage.  
Risks/study: none.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-printf-chk-ldbl-compat.c`
Purpose: comprehensive runtime test for `__*printf_chk` + `__v*printf_chk` long-double behavior.  
Key symbols/config: `_FORTIFY_SOURCE 2`, subprocess capture, compares exact expected outputs for decimal/hex/positional forms.  
Deps/integration: validates wrappers and fortify mode propagation for narrow APIs.  
Risks/study: brittle exact-output assertions but strong regression detector.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-printf-chk-redir-ibm128.c`
Purpose: IBM-mode redirection test build for fortified printf.  
Key symbols/config: defines `_FORTIFY_SOURCE 2`, includes common printf compat test source directly from sysdeps path.  
Deps/integration: exercises header redirection behavior in fortified context.  
Risks/study: include-path coupling can break if source moves.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-printf-chk-redir-ieee128.c`
Purpose: IEEE-mode equivalent of fortified redirection test.  
Key symbols/config: same pattern as IBM variant.  
Deps/integration: verifies ieee128 redirection layer under fortify.  
Risks/study: compile-flag-driven behavior only.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-printf-ibm128.c`
Purpose: IBM-mode shim for regular printf family tests.  
Key symbols/config: include-only.  
Deps/integration: baseline for IBM long-double mode.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-printf-ieee128.c`
Purpose: IEEE-mode shim for regular printf family tests.  
Key symbols/config: include-only.  
Deps/integration: parity check against IBM variant.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-printf-ldbl-compat.c`
Purpose: end-to-end output correctness test for `printf`/`fprintf`/`asprintf` and variadic counterparts with `%Lf`.  
Key symbols/config: subprocess capture and exact expected output across decimal/hex/positional formats.  
Deps/integration: detects long-double routing regressions for non-fortified narrow APIs.  
Risks/study: strict expected strings may need updates if formatting canonicalization changes intentionally.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-printf-size-ibm128.c`
Purpose: IBM-mode shim for `printf_size` long-double test.  
Key symbols/config: includes `tst-printfsz-islongdouble.c`.  
Deps/integration: checks `%m`/size formatting long-double classification in IBM mode.  
Risks/study: no local logic.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-printf-size-ieee128.c`
Purpose: IEEE-mode shim for `printf_size` test.  
Key symbols/config: include-only.  
Deps/integration: verifies `is_long_double` -> binary128 adaptation path.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-scanf-ibm128.c`
Purpose: IBM-mode shim for scanf-family compatibility template.  
Key symbols/config: include-only.  
Deps/integration: runtime input-driven scanner behavior validation.  
Risks/study: local none.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-scanf-ieee128.c`
Purpose: IEEE-mode shim for scanf-family compatibility template.  
Key symbols/config: include-only.  
Deps/integration: complementary scan-mode validation.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-scanf-ldbl-compat-template.c`
Purpose: reusable scanner test logic for fscanf/scanf/sscanf and va_list variants in narrow/wide modes.  
Key symbols/config: macro abstraction for char/wchar and function names; checks parsed values for decimal + hex; conditional `%as` behavior tied to `DEPRECATED_SCANF`.  
Deps/integration: shared core for both char and wchar test front-ends.  
Risks/study: format-string standard differences (`%a`/`%as`) are subtle and intentionally covered.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-scanf-ldbl-compat.c`
Purpose: narrow-character instantiation of shared scanf template.  
Key symbols/config: maps macros to `scanf` family and `char` string operations; includes libio `stdio.h` workaround for `-std=c89`.  
Deps/integration: used by IBM/IEEE compiled variants.  
Risks/study: c89 header workaround is important historical build compatibility detail.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-scanf-ldbl-compat.sh`
Purpose: driver script for scanf compatibility executables; feeds deterministic input and compares expected output.  
Key symbols/config: parameters (`test_program`, prefix, output), `set -e`, `cmp`-based validation, reports `*** output comparison failed`.  
Deps/integration: invoked by Makefile `tests-special` rules.  
Risks/study: shell quoting/prefix handling can break cross-runner execution.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-strfmon-ibm128.c`
Purpose: IBM-mode shim for strfmon compatibility test.  
Key symbols/config: include-only.  
Deps/integration: monetary formatting validation in IBM ABI mode.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-strfmon-ieee128.c`
Purpose: IEEE-mode shim for strfmon compatibility test.  
Key symbols/config: include-only.  
Deps/integration: verifies float128 long-double path for strfmon wrappers.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-strfmon-ldbl-compat.c`
Purpose: runtime test for `strfmon`/`strfmon_l` `%Li` handling with long double.  
Key symbols/config: sets C locale/newlocale, compares exact expected monetary strings.  
Deps/integration: covers monetary wrapper path and locale-aware variant.  
Risks/study: locale setup assumptions must hold in test env.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-strfrom-ibm128.c`
Purpose: IBM-mode shim for strfrom/strtold compatibility test.  
Key symbols/config: include-only.  
Deps/integration: conversion roundtrip validation in IBM mode.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-strfrom-ieee128.c`
Purpose: IEEE-mode shim for strfrom/strtold compatibility test.  
Key symbols/config: include-only.  
Deps/integration: conversion wrappers regression check for ieee128 mode.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-strfrom-ldbl-compat.c`
Purpose: verifies `strfroml` output and `strtold` parse for expected value.  
Key symbols/config: writes with `"%.10f"` and compares `"-1.0000000000"`, then parses back and checks `-1.0L`.  
Deps/integration: exercises string conversion wrappers used in this compat layer.  
Risks/study: equality comparison to literal `-1.0L` is simple but sufficient for this case.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-syslog-chk-ibm128.c`
Purpose: IBM-mode shim for fortified syslog compatibility template.  
Key symbols/config: include-only.  
Deps/integration: compiled with `_FORTIFY_SOURCE` via included config.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-syslog-chk-ieee128.c`
Purpose: IEEE-mode shim for fortified syslog template.  
Key symbols/config: include-only.  
Deps/integration: verifies ieee128 syslog `_chk` wrappers.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-syslog-chk-ldbl-compat.c`
Purpose: config wrapper selecting fortified syslog APIs for shared template.  
Key symbols/config: `_FORTIFY_SOURCE 2`, function macros for `__syslog_chk` and `__vsyslog_chk`.  
Deps/integration: pairs with common syslog test logic.  
Risks/study: macro mismap would bypass intended tested APIs.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-syslog-ibm128.c`
Purpose: IBM-mode shim for non-fortified syslog tests.  
Key symbols/config: include-only.  
Deps/integration: baseline syslog wrapper validation.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-syslog-ieee128.c`
Purpose: IEEE-mode shim for non-fortified syslog tests.  
Key symbols/config: include-only.  
Deps/integration: complements IBM variant.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-syslog-ldbl-compat-template.c`
Purpose: reusable syslog/vsyslog long-double test using captured stderr output.  
Key symbols/config: sets `openlog(..., LOG_PERROR, ...)`, macro-selected function calls, exact expected lines.  
Deps/integration: validates formatting mode propagation into logging backend.  
Risks/study: syslog facility/environment differences can affect output stability.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-syslog-ldbl-compat.c`
Purpose: non-fortified config for syslog template.  
Key symbols/config: `_FORTIFY_SOURCE 0`, selects `syslog`/`vsyslog`.  
Deps/integration: baseline counterpart to `_chk` test.  
Risks/study: macro configuration only.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-wcstold-ibm128.c`
Purpose: IBM-mode shim for `wcstold` compatibility test.  
Key symbols/config: include-only.  
Deps/integration: wide string conversion path in IBM mode.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-wcstold-ieee128.c`
Purpose: IEEE-mode shim for `wcstold` compatibility test.  
Key symbols/config: include-only.  
Deps/integration: wide conversion wrapper validation in ieee128 mode.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-wcstold-ldbl-compat.c`
Purpose: minimal `wcstold` correctness test for `-1.0000000000`.  
Key symbols/config: reads wide literal and asserts `read == -1.0L`.  
Deps/integration: validates wide parse wrapper chain.  
Risks/study: simple equality test may miss rounding corner cases, but catches mode mismatch.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-wprintf-chk-ibm128.c`
Purpose: IBM-mode shim for fortified wide printf-family tests.  
Key symbols/config: include-only.  
Deps/integration: checked wide printing compatibility coverage.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-wprintf-chk-ieee128.c`
Purpose: IEEE-mode shim for fortified wide printf tests.  
Key symbols/config: include-only.  
Deps/integration: validates ieee128 wide `_chk` wrappers.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-wprintf-chk-ldbl-compat.c`
Purpose: runtime output test for wide `__*wprintf_chk` and va_list variants.  
Key symbols/config: `_FORTIFY_SOURCE 2`, subprocess capture, exact expected decimal/hex/positional lines.  
Deps/integration: direct guard against wide-formatting wrapper regressions.  
Risks/study: output string strictness can fail on intentional formatting changes.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-wprintf-chk-redir-ibm128.c`
Purpose: IBM-mode fortified redirection test include for wide printf path.  
Key symbols/config: defines `_FORTIFY_SOURCE 2` and includes common source by sysdeps path.  
Deps/integration: exercises header/function redirection behavior.  
Risks/study: path-coupled include.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-wprintf-chk-redir-ieee128.c`
Purpose: IEEE-mode fortified redirection test include for wide path.  
Key symbols/config: same as IBM redir variant.  
Deps/integration: ensures ieee128 redirection correctness under fortify.  
Risks/study: compile-mode reliant.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-wprintf-ibm128.c`
Purpose: IBM-mode shim for non-fortified wide printf tests.  
Key symbols/config: include-only.  
Deps/integration: baseline wide print coverage.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-wprintf-ieee128.c`
Purpose: IEEE-mode shim for non-fortified wide printf tests.  
Key symbols/config: include-only.  
Deps/integration: ieee128 wide print baseline.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-wprintf-ldbl-compat.c`
Purpose: runtime output test for wide `fwprintf/swprintf/wprintf` and variadic variants.  
Key symbols/config: captures subprocess output and compares exact expected lines for decimal/hex/positional cases.  
Deps/integration: validates wide wrapper family end-to-end.  
Risks/study: exact output matching is powerful but brittle.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-wscanf-ibm128.c`
Purpose: IBM-mode shim for wide scanf compatibility template.  
Key symbols/config: include-only.  
Deps/integration: wide scanner mode test matrix.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-wscanf-ieee128.c`
Purpose: IEEE-mode shim for wide scanf template.  
Key symbols/config: include-only.  
Deps/integration: complements IBM wide scanner tests.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/test-wscanf-ldbl-compat.c`
Purpose: wide-character instantiation of shared scanf template.  
Key symbols/config: macro maps to wide scanf APIs/types and `wcscpy`; uses libio `stdio.h` for c89 compatibility.  
Deps/integration: core source for wide IBM/IEEE test executables.  
Risks/study: c89 header workaround and macro mapping are key maintenance points.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ibm128-scanf-binary-c11.c`
Purpose: IBM-mode binary-constant scanf standards test shim (`c11`).  
Key symbols/config: defines `STDX "ibm128-"` then includes generic test.  
Deps/integration: part of standards/compiler matrix from Makefile.  
Risks/study: no local logic.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ibm128-scanf-binary-c23.c`
Purpose: IBM-mode C23 binary-constant scanf shim (implemented with c11 compile fallback).  
Key symbols/config: `STDX` prefix only.  
Deps/integration: validates C23 behavior gates independent of compiler `-std=c23` support.  
Risks/study: dependent on generic test using feature macros correctly.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ibm128-scanf-binary-gnu11.c`
Purpose: IBM-mode GNU11 scanf binary-constant shim.  
Key symbols/config: `STDX` define + include.  
Deps/integration: language-mode coverage.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ibm128-scanf-binary-gnu89.c`
Purpose: IBM-mode GNU89 scanf binary-constant shim.  
Key symbols/config: include generic test with IBM prefix.  
Deps/integration: legacy language mode coverage.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ibm128-wscanf-binary-c11.c`
Purpose: IBM-mode wide scanf binary-constant C11 shim.  
Key symbols/config: `STDX "ibm128-"`.  
Deps/integration: wide parser standards matrix.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ibm128-wscanf-binary-c23.c`
Purpose: IBM-mode wide C23 binary-constant shim.  
Key symbols/config: prefix define + shared include.  
Deps/integration: wide C23 behavior validation.  
Risks/study: feature-macro path dependency.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ibm128-wscanf-binary-gnu11.c`
Purpose: IBM-mode wide GNU11 binary scanf shim.  
Key symbols/config: prefix define only.  
Deps/integration: wide language-mode matrix.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ibm128-wscanf-binary-gnu89.c`
Purpose: IBM-mode wide GNU89 binary scanf shim.  
Key symbols/config: include-only with prefix.  
Deps/integration: legacy wide-mode coverage.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ieee128-scanf-binary-c11.c`
Purpose: IEEE-mode scanf binary-constant C11 shim.  
Key symbols/config: `STDX "ieee128-"`.  
Deps/integration: ieee128 half of standards matrix.  
Risks/study: no local logic.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ieee128-scanf-binary-c23.c`
Purpose: IEEE-mode scanf binary-constant C23 shim.  
Key symbols/config: prefix define only.  
Deps/integration: validates ISOC23 binary constants with ieee128 long-double mode.  
Risks/study: reliant on generic test internals.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ieee128-scanf-binary-gnu11.c`
Purpose: IEEE-mode scanf GNU11 binary-constant shim.  
Key symbols/config: prefix define + include.  
Deps/integration: cross-language mode coverage for ieee128 wrappers.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ieee128-scanf-binary-gnu89.c`
Purpose: IEEE-mode scanf GNU89 binary-constant shim.  
Key symbols/config: include-only with prefix.  
Deps/integration: legacy mode coverage for ieee128 path.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ieee128-wscanf-binary-c11.c`
Purpose: IEEE-mode wide scanf binary-constant C11 shim.  
Key symbols/config: `STDX "ieee128-"`.  
Deps/integration: wide parser ieee128 matrix coverage.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ieee128-wscanf-binary-c23.c`
Purpose: IEEE-mode wide scanf binary-constant C23 shim.  
Key symbols/config: prefix define + include generic.  
Deps/integration: wide ISOC23 behavior test in ieee128 mode.  
Risks/study: no local logic.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ieee128-wscanf-binary-gnu11.c`
Purpose: IEEE-mode wide scanf GNU11 binary-constant shim.  
Key symbols/config: prefix define only.  
Deps/integration: language-mode matrix.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/tst-ieee128-wscanf-binary-gnu89.c`
Purpose: IEEE-mode wide scanf GNU89 binary-constant shim.  
Key symbols/config: include-only with prefix.  
Deps/integration: legacy wide-mode coverage.  
Risks/study: none local.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/w_scalbf128.c`
Purpose: wrapper-level `_Float128` `scalb` implementation from template with ieee128 alias control.  
Key symbols/config: maps `__ieee754_scalbl` to `__ieee754_scalbf128`, suppresses generic aliases, then `libm_alias_float128_other_r_ldbl (__scalb, scalb,)`.  
Deps/integration: math template + alias macro framework.  
Risks/study: alias macro correctness is essential for public symbol set.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/wcstof128.c`
Purpose: imports `wcstof128` and exports `__wcstoieee128`.  
Key symbols/config: weak alias only.  
Deps/integration: wide string to binary128 conversion entry in libc compat ABI.  
Risks/study: behavior comes from shared float128 source.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm-compat/wcstof128_l.c`
Purpose: imports locale-aware `wcstof128_l` and aliases to `__wcstoieee128_l`.  
Key symbols/config: weak alias only.  
Deps/integration: locale-sensitive wide conversion path for ieee128 compat symbols.  
Risks/study: no local logic; integration risk is symbol-map consistency.

