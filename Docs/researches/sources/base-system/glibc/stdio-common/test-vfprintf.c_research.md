# Research: sources/base-system/glibc/stdio-common/test-vfprintf.c

Source group: `group-002589-aae764dc2726`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/stdio-common/reg-printf.c`
- **Purpose:** Registers custom `printf` conversion specifiers and arginfo handlers at runtime.
- **Important symbols/config:** Global tables `__printf_function_table` and `__printf_arginfo_table` (size `UCHAR_MAX+1`), lazy-allocated in one `calloc`; guarded by static libc lock.
- **Dependencies/integration:** Uses `<printf.h>` extension types, `__libc_lock_*`, `__set_errno`; exports `register_printf_specifier` and legacy `register_printf_function` aliases.
- **Risks/study notes:** Registration is process-global mutable state; invalid spec sets `EINVAL`; allocation failure returns `-1`; free-memory hook alias (`__libc_reg_printf_freemem_ptr`) is part of glibc cleanup plumbing.

### `sources/base-system/glibc/stdio-common/reg-type.c`
- **Purpose:** Allocates/registers custom `printf` argument types for user-defined conversions.
- **Important symbols/config:** `__printf_va_arg_table`, `pa_next_type` initialized at `PA_LAST`; max type id capped at `0x100`.
- **Dependencies/integration:** Uses `<printf.h>` (`printf_va_arg_function`, `PA_LAST`), libc locking, errno reporting (`ENOSPC`).
- **Risks/study notes:** Finite type namespace; global registration order matters; thread-safe by lock but not reversible/unregisterable.

### `sources/base-system/glibc/stdio-common/remove.c`
- **Purpose:** Stub `remove` implementation for generic/unsupported targets.
- **Important symbols/config:** `remove(const char *file)` unconditionally sets `ENOSYS` and returns `-1`.
- **Dependencies/integration:** `libc_hidden_def(remove)` and `stub_warning(remove)` mark it as placeholder in build/link diagnostics.
- **Risks/study notes:** Any target using this object lacks file deletion support at this layer; higher-level code must tolerate `ENOSYS`.

### `sources/base-system/glibc/stdio-common/rename.c`
- **Purpose:** Stub `rename` implementation.
- **Important symbols/config:** Validates non-NULL `old/new` (`EINVAL`), otherwise returns `ENOSYS`.
- **Dependencies/integration:** Standard `stdio/errno`; `stub_warning(rename)` signals non-functional fallback.
- **Risks/study notes:** Parameter validation behavior exists even in stub; real rename semantics must come from sysdeps override.

### `sources/base-system/glibc/stdio-common/renameat.c`
- **Purpose:** Stub `renameat` with basic argument validation.
- **Important symbols/config:** Checks fds (`AT_FDCWD` accepted, else `EBADF`), checks path pointers (`EINVAL`), then `ENOSYS`.
- **Dependencies/integration:** Exports internal `__renameat` and weak public `renameat`.
- **Risks/study notes:** Useful for API conformance tests of error precedence; no actual filesystem operation.

### `sources/base-system/glibc/stdio-common/renameat2.c`
- **Purpose:** Generic `renameat2` fallback.
- **Important symbols/config:** If `flags==0`, delegates to `__renameat`; any nonzero flags return `EINVAL`.
- **Dependencies/integration:** Bridges newer API to older primitive when feature flags unsupported.
- **Risks/study notes:** Even valid Linux `renameat2` flags are rejected here; behavior depends on sysdeps replacing this generic file.

### `sources/base-system/glibc/stdio-common/scanf.c`
- **Purpose:** Defines deprecated `scanf` variant entry point.
- **Important symbols/config:** Forces `__GLIBC_USE_DEPRECATED_SCANF=1`; wrapper calls `__vfscanf_internal(stdin, ..., 0)`.
- **Dependencies/integration:** Uses `libioP.h` internals; aliased to public `scanf`.
- **Risks/study notes:** Compatibility path for historical GNU scanf semantics; flag `0` passed to internal scanner is key behavioral switch point.

### `sources/base-system/glibc/stdio-common/scanf1.c`
- **Purpose:** Regression test for `%n` position tracking with `sscanf`.
- **Important symbols/config:** Parses `"1234:567"` using `"%d%n"` expecting `r==1`, `i==1234`, `n==4`.
- **Dependencies/integration:** Uses `abort()`-on-failure style common in old glibc tests.
- **Risks/study notes:** Ensures `%n` counts consumed chars even when subsequent input remains.

### `sources/base-system/glibc/stdio-common/scanf10.c`
- **Purpose:** Tests `%n` behavior with suppressed conversions (`%*s`) and scanset-like parsing.
- **Important symbols/config:** Format `"<%*s `%n%*s%n'>"`; expects `retc==-1`, `a==6`, `b==12`.
- **Dependencies/integration:** Exercises EOF/matching return conventions of `sscanf`.
- **Risks/study notes:** Subtle expected `-1` highlights glibc-specific corner semantics around conversion count and input exhaustion.

### `sources/base-system/glibc/stdio-common/scanf11.c`
- **Purpose:** Validates `%e %d` rejects non-digit/non-space leading chars.
- **Important symbols/config:** Iterates ASCII 1..126 excluding `isdigit/isspace`, expects `sscanf(...)=0`.
- **Dependencies/integration:** Uses `<ctype.h>` classification logic.
- **Risks/study notes:** Locale/classification changes could affect edge chars; helps guard against over-accepting float prefixes.

### `sources/base-system/glibc/stdio-common/scanf12.c`
- **Purpose:** Checks failed numeric scan leaves next input character untouched.
- **Important symbols/config:** `scanf("%lg",&d)` on input `"+ foo"` must return `0`; `getchar()` should then read `' '`.
- **Dependencies/integration:** Paired with `scanf12.input`.
- **Risks/study notes:** Verifies pushback/consumption boundaries on partial numeric tokens.

### `sources/base-system/glibc/stdio-common/scanf12.input`
- **Purpose:** Test fixture input for `scanf12.c`.
- **Important symbols/config:** Exact content `"+ foo\n"` drives partial parse case.
- **Dependencies/integration:** Coupled to `%lg` failure behavior test.
- **Risks/study notes:** Whitespace placement is significant for post-failure `getchar` assertion.

### `sources/base-system/glibc/stdio-common/scanf13.c`
- **Purpose:** Large regression suite for POSIX `%m` allocation modifiers across multibyte/wide scans.
- **Important symbols/config:** Sets locale `de_DE.UTF-8`; extensive `%ms/%mc/%m[...]`, `%mS/%mls/%ml[...]` width and scanset cases; uses `FAIL()` and many `free()` checks.
- **Dependencies/integration:** Relies on locale availability, `wchar`, `libc-diag` warning suppressions, and dynamic allocation behavior of scanf internals.
- **Risks/study notes:** High-value for buffer-length/null-termination correctness and UTF-8 boundary handling; locale-dependent fragility in minimal test environments.

### `sources/base-system/glibc/stdio-common/scanf14.c`
- **Purpose:** Tests non-deprecated scanf mode where `%m` allocates strings but `%a` remains float hex/scientific behavior.
- **Important symbols/config:** Compile-time guard rejects deprecated mode; covers `sscanf/fscanf/scanf` with temp file.
- **Dependencies/integration:** Uses `mkstemp`, `fdopen`, `freopen`, `remove`; validates consistent behavior across input sources.
- **Risks/study notes:** Ensures ABI/API split between legacy `%a...` allocation and modern `%m...` allocation.

### `sources/base-system/glibc/stdio-common/scanf15.c`
- **Purpose:** Tests non-deprecated interpretation of `%as/%aS/%a[...]` as floating conversions, not allocation.
- **Important symbols/config:** Compile guard `!__GLIBC_USE_DEPRECATED_SCANF`; expects float/double results.
- **Dependencies/integration:** Same file/stream path coverage as scanf14.
- **Risks/study notes:** Critical compatibility check for C99-era `%a` meaning.

### `sources/base-system/glibc/stdio-common/scanf16.c`
- **Purpose:** Same semantic coverage as `scanf14.c`, but through variadic wrappers with `format(scanf)` attributes.
- **Important symbols/config:** `xsscanf/xscanf/xfscanf` wrappers validate compiler format checking and runtime behavior.
- **Dependencies/integration:** Uses `vsscanf/vscanf/vfscanf` paths.
- **Risks/study notes:** Guards against regressions in varargs forwarding and fortified format diagnostics interplay.

### `sources/base-system/glibc/stdio-common/scanf17.c`
- **Purpose:** Same as `scanf15.c` but via variadic wrappers without explicit format attributes.
- **Important symbols/config:** Tests `%a...` numeric semantics through `v*scanf` wrappers.
- **Dependencies/integration:** Complements scanf16 by covering non-annotated wrapper callsites.
- **Risks/study notes:** Helps detect runtime-only regressions independent of compile-time format attribute tooling.

### `sources/base-system/glibc/stdio-common/scanf18.c`
- **Purpose:** Deprecated-mode test where `%as/%aS/%a[...]` perform dynamic allocation.
- **Important symbols/config:** Compile guard requires `__GLIBC_USE_DEPRECATED_SCANF`; file compiled in gnu89 per comment.
- **Dependencies/integration:** Mirrors scanf14 structure but with legacy expectations (allocated `char*/wchar_t*`).
- **Risks/study notes:** Preserves backward compatibility for old GNU extensions; easy to break during scanf parser cleanups.

### `sources/base-system/glibc/stdio-common/scanf19.c`
- **Purpose:** Deprecated-mode + varargs-wrapper version of scanf18.
- **Important symbols/config:** Wrapper trio with `format(scanf)` attributes; expects allocated outputs for `%a...`.
- **Dependencies/integration:** Exercises `v*scanf` internals under legacy parsing mode.
- **Risks/study notes:** Confirms legacy mode is preserved through wrapper/attribute call patterns, not just direct `scanf`.

### `sources/base-system/glibc/stdio-common/scanf2.c`
- **Purpose:** Basic integer-format parsing regression (`%x`, fixed-width `%1d%4d%4d`).
- **Important symbols/config:** Verifies hex parsing and field width splitting.
- **Dependencies/integration:** Simple smoke test for tokenizer and numeric conversions.
- **Risks/study notes:** Confirms deterministic chunking when digits run together.

### `sources/base-system/glibc/stdio-common/scanf3.c`
- **Purpose:** `%n` behavior test with and without separating whitespace in format.
- **Important symbols/config:** Expects `%u%n` and `%u %n` both set `n==3` and return one conversion.
- **Dependencies/integration:** Focuses on conversion count rules.
- **Risks/study notes:** `%n` does not increase assignment count; easy source of parser regressions.

### `sources/base-system/glibc/stdio-common/scanf4.c`
- **Purpose:** Edge-case `fscanf` test on `/dev/null` for `%n`, empty format string, and literal mismatch.
- **Important symbols/config:** Uses `libc-diag` to suppress zero-length-format warning; expects `fscanf(fp,"")==0`, `fscanf(fp,"BLURB")<0`.
- **Dependencies/integration:** Streams at EOF path.
- **Risks/study notes:** Contains duplicate `return 0;`; intentional weird inputs ensure robust EOF/error distinctions.

### `sources/base-system/glibc/stdio-common/scanf5.c`
- **Purpose:** Tests `%n` with trailing literal text in format.
- **Important symbols/config:** `"%dab%n"` and `"%dab%n100"` should record position `4`.
- **Dependencies/integration:** Exercises literal matching after successful numeric parse.
- **Risks/study notes:** Verifies `%n` is updated before later literal mismatch/exhaustion effects.

### `sources/base-system/glibc/stdio-common/scanf7.c`
- **Purpose:** Tests valid `%lld` and invalid `%llld` format handling.
- **Important symbols/config:** Expects `%lld` success; malformed `%llld` should not produce positive conversion.
- **Dependencies/integration:** Uses warning suppressions for intentionally invalid format.
- **Risks/study notes:** Useful for parser robustness and failure containment on malformed length modifiers.

### `sources/base-system/glibc/stdio-common/scanf8.c`
- **Purpose:** Validates `%s` token extraction in mixed literal format.
- **Important symbols/config:** Parses identifier-like token `"Term_bits[]"` from C-like declaration text.
- **Dependencies/integration:** Simple `%s` delimiter behavior test.
- **Risks/study notes:** Confirms `%s` stops at whitespace, not punctuation.

### `sources/base-system/glibc/stdio-common/scanf9.c`
- **Purpose:** Scanset corner-case tests involving `]` in set definitions.
- **Important symbols/config:** Uses `%[^] ]` and `%[] ]` patterns with expected outputs `"x"` and `" ] "`.
- **Dependencies/integration:** Targets scanf scanset grammar details.
- **Risks/study notes:** Historically fragile parser corner; high regression value for bracket parsing.

### `sources/base-system/glibc/stdio-common/siglist-gen.c`
- **Purpose:** Generates static signal description/abbreviation tables.
- **Important symbols/config:** `__sys_siglist[NSIG]` and `__sys_sigabbrev[NSIG]` populated via macro expansion from `<siglist.h>`.
- **Dependencies/integration:** Depends on platform signal set (`NSIG`, `siglist.h`) and message strings.
- **Risks/study notes:** Table indices rely on signal-number consistency; missing entries remain default-null.

### `sources/base-system/glibc/stdio-common/siglist.S`
- **Purpose:** Assembly dispatch wrapper selecting shared vs non-shared siglist auxiliary implementation.
- **Important symbols/config:** `#ifdef SHARED` includes `siglist-aux-shared.S` else `siglist-aux.S`; then includes compatibility layer.
- **Dependencies/integration:** Build-mode-dependent symbol/version glue.
- **Risks/study notes:** ABI symbol export behavior likely controlled in included files, not here.

### `sources/base-system/glibc/stdio-common/snprintf.c`
- **Purpose:** Variadic frontend for `snprintf`.
- **Important symbols/config:** Calls `__vsnprintf_internal(s,maxlen,format,arg,0)`; exports weak alias `snprintf`.
- **Dependencies/integration:** Central formatting semantics delegated to internal v* engine.
- **Risks/study notes:** Return semantics and truncation behavior are entirely in internal backend; this is thin ABI glue.

### `sources/base-system/glibc/stdio-common/sprintf.c`
- **Purpose:** Variadic frontend for `sprintf`.
- **Important symbols/config:** Calls `__vsprintf_internal(s,-1,format,arg,0)`; strong aliases to `sprintf` and `_IO_sprintf`.
- **Dependencies/integration:** Shared formatting core with no explicit bound (`-1` sentinel).
- **Risks/study notes:** Classic unbounded output API; safety issues are by design of interface, not this wrapper.

### `sources/base-system/glibc/stdio-common/sscanf.c`
- **Purpose:** Deprecated `sscanf` variant wrapper.
- **Important symbols/config:** Forces deprecated scanf mode macro; constructs `_IO_strfile` via `_IO_strfile_read`, then `__vfscanf_internal(...,0)`.
- **Dependencies/integration:** Uses libio string-backed `FILE` internals.
- **Risks/study notes:** Compatibility path mirrors `scanf.c`; parsing mode toggled at compile unit level.

### `sources/base-system/glibc/stdio-common/stdio_ext.h`
- **Purpose:** Public GNU/Solaris-compatible extensions for `FILE*` internals and locking behavior.
- **Important symbols/config:** Defines `FSETLOCKING_*`; declares `__fbufsize`, `__freading`, `__fwriting`, `__freadable`, `__fwritable`, `__flbf`, `__fpurge`, `__fpending`, `_flushlbf`, `__fsetlocking`.
- **Dependencies/integration:** API surface for advanced stdio control/introspection used by performance-sensitive or compatibility code.
- **Risks/study notes:** Non-portable extensions; callers may couple to glibc internals/semantics.

### `sources/base-system/glibc/stdio-common/tempnam.c`
- **Purpose:** Implements `tempnam` pathname generation.
- **Important symbols/config:** Uses `__path_search` then `__gen_tempname(...,__GT_NOCREATE)` and returns `__strdup(buf)`.
- **Dependencies/integration:** Includes `tmpdir.h`; link-time warning marks API as dangerous.
- **Risks/study notes:** TOCTOU-prone by design (name generation without atomic create); modern replacement is `mkstemp`.

### `sources/base-system/glibc/stdio-common/tempname.c`
- **Purpose:** Generic stub for `__gen_tempname`.
- **Important symbols/config:** Always sets `ENOSYS` and returns `-1`; documents expected `kind` modes.
- **Dependencies/integration:** Intended to be overridden by sysdeps with real implementation.
- **Risks/study notes:** Any code reaching this stub cannot create secure temp names/files/dirs.

### `sources/base-system/glibc/stdio-common/temptest.c`
- **Purpose:** Stress test/example creating many names via `tempnam` and files.
- **Important symbols/config:** Generates 500 names, `fopen` each, then `remove`.
- **Dependencies/integration:** Depends on working `tempnam` and `remove`.
- **Risks/study notes:** Leaks allocated name strings (`tempnam` results never freed); if stubs are active this test will fail quickly.

### `sources/base-system/glibc/stdio-common/test-fseek.c`
- **Purpose:** Verifies `fseek` correctness for `SEEK_END`, `SEEK_SET`, `SEEK_CUR`.
- **Important symbols/config:** Writes bytes `0..255`, reopens read mode, iterates positions and checks `getc` matches expectations.
- **Dependencies/integration:** Uses `test-skeleton.c` harness and `OBJPFX` output path.
- **Risks/study notes:** Good behavioral oracle for signed offsets and mixed seek/read sequencing.

### `sources/base-system/glibc/stdio-common/test-fwrite.c`
- **Purpose:** Smoke test for `fputs` + large `fwrite/fread` round-trip with `getline`.
- **Important symbols/config:** Writes line then 99,999-byte block; validates line and binary block integrity.
- **Dependencies/integration:** Uses `tmpfile`, support helper `xasprintf`, `test-skeleton`.
- **Risks/study notes:** `xasprintf` result stored in `line` and not freed (minor test leak); primary focus is stdio data consistency.

### `sources/base-system/glibc/stdio-common/test-popen.c`
- **Purpose:** End-to-end test of `popen/pclose` read/write modes and invalid mode error handling.
- **Important symbols/config:** Writes numbers through `/bin/cat` redirection, reads back through `/bin/cat file`; asserts `popen(...,"m")==NULL` and `errno==EINVAL`.
- **Dependencies/integration:** Uses external `/bin/cat`; unsets `LD_LIBRARY_PATH` to avoid child using in-tree libs.
- **Risks/study notes:** Environment/process interaction test; can fail on unusual shell/path setups.

### `sources/base-system/glibc/stdio-common/test-strerr.c`
- **Purpose:** Massive verification of `strerrorname_np` and `strerrordesc_np` mappings.
- **Important symbols/config:** `TEST_COMPARE_STRING` across many `#ifdef` errno constants, including GNU/Hurd-specific ones.
- **Dependencies/integration:** Uses support test framework (`support/check.h`, `test-driver.c`).
- **Risks/study notes:** Platform-conditional coverage; protects stable textual ABI for these non-portable helper APIs.

### `sources/base-system/glibc/stdio-common/test-vfprintf.c`
- **Purpose:** Stress test for large formatted output sizes across locales.
- **Important symbols/config:** Writes 50k + 30k + 19999 + 5 bytes via varied `fprintf` patterns; checks resulting file size for each locale in `locs[]`.
- **Dependencies/integration:** Locale subsystem, `mkstemp/dup/ftruncate/fstat`, `mtrace` for leak diagnostics.
- **Risks/study notes:** Locale availability (`de_DE.*`, `ja_JP.EUC-JP`) may make this environment-sensitive; validates large-precision/width handling.

### `sources/base-system/glibc/stdio-common/test_rdwr.c`
- **Purpose:** Tests mixed read/write stream operations and position correctness.
- **Important symbols/config:** Writes greeting, rewinds/readbacks, seeks with `ftell`, overwrites middle bytes, verifies final string equals `"Hewwo, world.\n"`.
- **Dependencies/integration:** Uses `support/xstdio.h` (`xfgets`), `libc-diag` suppressions, `OBJPFX` file naming.
- **Risks/study notes:** Good coverage of update-mode stream state transitions; prints diagnostic file path when failing for forensic inspection.

