# Research: sources/base-system/glibc/stdio-common/Xprintf_function_invoke.c

Source group: `group-002588-16e01f06b433`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/stdio-common/Depend`
- **Purpose/Integration:** Declares subdir build dependency on `localedata`, ensuring locale artifacts exist before stdio-common tests/features that need locale data.
- **Key points/Risks/Study:** Minimal but critical ordering edge; if missing, locale-sensitive tests can fail nondeterministically.

### FILE: `sources/base-system/glibc/stdio-common/Makefile`
- **Purpose/Integration:** Central build/test orchestration for `stdio-common`: routines, generated files, ABI tests, locale-driven tests, malloc-trace leak checks, and per-test env/cflags.
- **Key symbols/config/deps:** Massive lists (`routines`, `tests`, `tests-special`), generated asm for err/sig lists, `run-built-tests` gates, locale generation via `gen-locales.mk`, compatibility flags (`-std=gnu89`, no-fortify cases), `LD_PRELOAD` with `libc_malloc_debug.so`.
- **Risks/Study:** High churn risk due to conditional complexity; easy to break test matrix across compilers/architectures. Study dependency flow for generated sources and `printf/scanf` parametrized test expansion.

### FILE: `sources/base-system/glibc/stdio-common/Versions`
- **Purpose/Integration:** Symbol version script for stdio-common exports in `libc`, preserving ABI across releases.
- **Key symbols/config/deps:** Versioned groups (`GLIBC_2.0`..`GLIBC_2.38`), legacy and ISO variants (`__isoc99_*`, `__isoc23_*`), compat notes for `_IO_vfscanf`, private `_itoa_lower_digits`.
- **Risks/Study:** ABI edits are high risk; wrong version tag breaks backward compatibility.

### FILE: `sources/base-system/glibc/stdio-common/Xprintf_buffer_done.c`
- **Purpose/Integration:** Generic finalizer returning total written count or `-1`, used by char/wchar printf-buffer backends.
- **Key symbols/config/deps:** `Xprintf_buffer_done`, `Xprintf_buffer_has_failed`, `INT_ADD_WRAPV`, `__set_errno(EOVERFLOW)`, `uintptr_t` delta math.
- **Risks/Study:** Overflow handling correctness is critical for `snprintf`/`sprintf` semantics and errno behavior.

### FILE: `sources/base-system/glibc/stdio-common/Xprintf_buffer_flush.c`
- **Purpose/Integration:** Generic flush wrapper for templated printf buffers; delegates mode-specific flush implementation.
- **Key symbols/config/deps:** `Xprintf(buffer_do_flush)` contract, failure propagation rules, asserts post-flush capacity.
- **Risks/Study:** Chained-buffer error propagation is subtle; study comments carefully before modifying flush logic.

### FILE: `sources/base-system/glibc/stdio-common/Xprintf_buffer_pad_1.c`
- **Purpose/Integration:** Generic repeated-char writer with automatic flush.
- **Key symbols/config/deps:** `Xprintf(buffer_pad_1)`, `MEMSET`, `Xprintf_buffer_flush`, progressive chunk filling.
- **Risks/Study:** Must preserve zero-length assumptions from caller and failure short-circuiting.

### FILE: `sources/base-system/glibc/stdio-common/Xprintf_buffer_putc_1.c`
- **Purpose/Integration:** Generic overflow-path single-character write for templated buffers.
- **Key symbols/config/deps:** `Xprintf(buffer_putc_1)`, failure check + flush + direct store.
- **Risks/Study:** Tiny but hot path; flush/failure ordering affects correctness and performance.

### FILE: `sources/base-system/glibc/stdio-common/Xprintf_buffer_puts_1.c`
- **Purpose/Integration:** Generic NUL-terminated string write for templated buffers.
- **Key symbols/config/deps:** Loop with `STRNLEN`, `MEMCPY`, flush on exhaustion.
- **Risks/Study:** Correctly handles partial copies; avoid regressions in end-pointer math.

### FILE: `sources/base-system/glibc/stdio-common/Xprintf_buffer_write.c`
- **Purpose/Integration:** Generic fixed-length blob write into templated buffers.
- **Key symbols/config/deps:** `Xprintf_buffer_write`, chunked copy/flush, no NUL assumptions.
- **Risks/Study:** Core primitive used broadly; pointer arithmetic bugs propagate widely.

### FILE: `sources/base-system/glibc/stdio-common/Xprintf_function_invoke.c`
- **Purpose/Integration:** Invokes registered printf specifier callbacks through FILE-adapter over internal buffer.
- **Key symbols/config/deps:** stack-vs-heap arg pointer array, `Xprintf(buffer_as_file_*)`, callback invocation, cleanup.
- **Risks/Study:** Error merge from callback and terminate path can mask source; memory allocation path must stay leak-free.

### FILE: `sources/base-system/glibc/stdio-common/_fitoa_word.c`
- **Purpose/Integration:** Fast integer-to-ASCII conversion for word-sized values; helper for numeric formatting.
- **Key symbols/config/deps:** `_itoa_word`, `_fitoa_word`, base-specialized loops (10/16/8), digit tables.
- **Risks/Study:** Performance-sensitive; base handling must stay exact for formatting correctness.

### FILE: `sources/base-system/glibc/stdio-common/_i18n_number.h`
- **Purpose/Integration:** Rewrites formatted numeric strings using locale outdigits and locale decimal/thousands punctuation.
- **Key symbols/config/deps:** `_i18n_number_rewrite`, `__wctrans("to_outpunct")`, `outdigit_value/outdigitwc_value`, scratch buffer copy-back.
- **Risks/Study:** Multibyte/wide branching and reverse rewrite are subtle; allocation failure intentionally degrades output fidelity.

### FILE: `sources/base-system/glibc/stdio-common/_itoa.c`
- **Purpose/Integration:** Full-width unsigned long long conversion engine (2..36), including architecture-tuned division/multiplication strategies.
- **Key symbols/config/deps:** `_itoa_base_table`, GMP limb ops (`umul_ppmm`, `udiv_qrnnd*`), `_ITOA_NEEDED` gating, `_fitoa`.
- **Risks/Study:** Extremely architecture-dependent and performance-critical; easy to break on 32-bit limb paths or normalization edge cases.

### FILE: `sources/base-system/glibc/stdio-common/_itowa.c`
- **Purpose/Integration:** Wide-character analog of `_itoa`, producing `wchar_t` digits.
- **Key symbols/config/deps:** Shared `_itoa_base_table`, `_itowa_{lower,upper}_digits`, same GMP-based conversion patterns.
- **Risks/Study:** Mirrors `_itoa` complexity; keep parity across narrow/wide implementations.

### FILE: `sources/base-system/glibc/stdio-common/_itowa.h`
- **Purpose/Integration:** Declarations/inlines for wide integer conversion helpers.
- **Key symbols/config/deps:** `_itowa`, inline `_itowa_word`, `_ITOA_NEEDED` fallback macro alias.
- **Risks/Study:** Header-level macro substitution affects call-sites globally; verify compile-time gating logic.

### FILE: `sources/base-system/glibc/stdio-common/asprintf.c`
- **Purpose/Integration:** Variadic wrapper implementing `asprintf` via internal `__vasprintf_internal`.
- **Key symbols/config/deps:** `___asprintf`, long-double alias macros.
- **Risks/Study:** Thin wrapper; ABI aliasing is the primary concern.

### FILE: `sources/base-system/glibc/stdio-common/bug-vfprintf-nargs.c`
- **Purpose/Integration:** Regression test for positional-argument count overflow in `vfprintf` parsing (BZ#13656).
- **Key symbols/config/deps:** `format_failed`, 32-bit-specific crafted format with huge positional index.
- **Risks/Study:** Architecture-conditional expectations; validates parser overflow hardening.

### FILE: `sources/base-system/glibc/stdio-common/bug1.c`
- **Purpose/Integration:** Tests `open_memstream` size/content updates across `fflush` and `fclose`.
- **Key symbols/config/deps:** `%Zu` diagnostics guarded for clang warnings.
- **Risks/Study:** Legacy format warnings and stream semantics coverage.

### FILE: `sources/base-system/glibc/stdio-common/bug1.input`
- **Purpose/Integration:** Input fixture (`95`) for legacy test harness.
- **Key points/Risks/Study:** Ensure harness mapping remains intact; content itself is trivial.

### FILE: `sources/base-system/glibc/stdio-common/bug10.c`
- **Purpose/Integration:** Tests `sscanf` `%u %n` behavior, including empty-string `" %n"` non-EOF behavior.
- **Key symbols/config/deps:** Verifies parsed value and consumed-length semantics.
- **Risks/Study:** `%n` corner semantics are historically regression-prone.

### FILE: `sources/base-system/glibc/stdio-common/bug11.c`
- **Purpose/Integration:** Regression test for `%s` tokenization with literal suffix text.
- **Key symbols/config/deps:** `sscanf("static char Term_bits[] = {", "static char %s = {", ...)`.
- **Risks/Study:** `%s` termination around punctuation (`[]`) parsing correctness.

### FILE: `sources/base-system/glibc/stdio-common/bug12.c`
- **Purpose/Integration:** File read/seek boundary regression with large buffered reads/writes.
- **Key symbols/config/deps:** `tmpfile`, `xfread`, expected cross-block substrings.
- **Risks/Study:** Validates stream buffer state consistency after mixed sequential and relative seek/read operations.

### FILE: `sources/base-system/glibc/stdio-common/bug13.c`
- **Purpose/Integration:** Checks `sprintf` return lengths for multiple flags/combinations.
- **Key symbols/config/deps:** macro-driven tests for `+`, space, `#`, left-justify interactions.
- **Risks/Study:** Length accounting regressions can slip even when visible output looks plausible.

### FILE: `sources/base-system/glibc/stdio-common/bug14.c`
- **Purpose/Integration:** Locale/UTF-8 scanset regression for multibyte sequence scanning.
- **Key symbols/config/deps:** `setlocale("de_DE.UTF-8")`, `%l[...]` into `wchar_t`.
- **Risks/Study:** Locale prerequisite; validates multibyte-to-wide scanning path.

### FILE: `sources/base-system/glibc/stdio-common/bug16.c`
- **Purpose/Integration:** Validates hex-float `%A` rounding/normalization equivalences for long double.
- **Key symbols/config/deps:** expected alternative representations accepted.
- **Risks/Study:** Accepts equivalent normalized forms, preventing over-strict test fragility.

### FILE: `sources/base-system/glibc/stdio-common/bug17.c`
- **Purpose/Integration:** Ensures `%0d/%0u` with zero values do not mis-handle width/padding.
- **Key symbols/config/deps:** compares against `"0, 0, 0"` for signed/unsigned families.
- **Risks/Study:** Zero-padding behavior corner case.

### FILE: `sources/base-system/glibc/stdio-common/bug18.c`
- **Purpose/Integration:** Verifies `sscanf` does not clobber parse behavior when `errno` preset (`EINTR`).
- **Key symbols/config/deps:** `%i - %i %n` parsing with expected `n=4`.
- **Risks/Study:** Ensures stale errno doesn’t imply false failure path.

### FILE: `sources/base-system/glibc/stdio-common/bug18a.c`
- **Purpose/Integration:** Wide-char variant of bug18 via macro reuse.
- **Key symbols/config/deps:** maps `SSCANF` to `swscanf`, `CHAR` to `wchar_t`.
- **Risks/Study:** Keeps char/wchar behavior parity.

### FILE: `sources/base-system/glibc/stdio-common/bug19.c`
- **Purpose/Integration:** Stream `fscanf` analogue of bug18 with temporary file input.
- **Key symbols/config/deps:** `FSCANF` macro indirection, `%n` validation.
- **Risks/Study:** Confirms file-stream path matches string-scanner behavior.

### FILE: `sources/base-system/glibc/stdio-common/bug19a.c`
- **Purpose/Integration:** Wide-stream variant of bug19.
- **Key symbols/config/deps:** `fputws`/`fwscanf` remapping.
- **Risks/Study:** Wide file parsing regression coverage.

### FILE: `sources/base-system/glibc/stdio-common/bug2.c`
- **Purpose/Integration:** Simple stress loop printing repeated formatted lines.
- **Key symbols/config/deps:** repetitive `printf` call path exercise.
- **Risks/Study:** Low sophistication; mostly smoke coverage.

### FILE: `sources/base-system/glibc/stdio-common/bug20.c`
- **Purpose/Integration:** Regression for `swscanf` mutating read-only format string (BZ#5225).
- **Key symbols/config/deps:** `static const wchar_t format[]`.
- **Risks/Study:** Ensures scanner treats format as immutable.

### FILE: `sources/base-system/glibc/stdio-common/bug21.c`
- **Purpose/Integration:** Tests `%ms` allocation behavior on whitespace-only input.
- **Key symbols/config/deps:** expects `sscanf` returns `-1` and leaves `str==NULL`.
- **Risks/Study:** GNU `%m` extension edge-case.

### FILE: `sources/base-system/glibc/stdio-common/bug22.c`
- **Purpose/Integration:** Overflow semantics test for extremely large `fprintf` widths/precisions (BZ#5424).
- **Key symbols/config/deps:** checks `ret==-1` and `errno==EOVERFLOW` around `INT_MAX` boundaries.
- **Risks/Study:** Compiler warning suppression is intentional; validates hard overflow contracts.

### FILE: `sources/base-system/glibc/stdio-common/bug23.c`
- **Purpose/Integration:** Positional argument formatting regression with `%` escaping and repeated refs.
- **Key symbols/config/deps:** large composite format, `snprintf` expected exact output.
- **Risks/Study:** Parser argument indexing stability.

### FILE: `sources/base-system/glibc/stdio-common/bug24.c`
- **Purpose/Integration:** Tests `fopen` error mapping with mode `"re"` on missing file.
- **Key symbols/config/deps:** expects `errno==ENOENT`.
- **Risks/Study:** Platform/filesystem variance possible if path unexpectedly exists.

### FILE: `sources/base-system/glibc/stdio-common/bug25.c`
- **Purpose/Integration:** Extended positional-format stress test with repeated segments.
- **Key symbols/config/deps:** dynamically allocated output, exact expected multiline string.
- **Risks/Study:** Large format parsing consistency.

### FILE: `sources/base-system/glibc/stdio-common/bug26.c`
- **Purpose/Integration:** Regression for failed float parse preserving next unread character.
- **Key symbols/config/deps:** input `"+.e"`, `fscanf("%lf")` should fail and leave `'e'`.
- **Risks/Study:** Scanner rollback/input pointer correctness.

### FILE: `sources/base-system/glibc/stdio-common/bug27.c`
- **Purpose/Integration:** Similar to bug25; repeated positional-format stress.
- **Key symbols/config/deps:** long format expansion and exact compare.
- **Risks/Study:** Good for parser stability under many references.

### FILE: `sources/base-system/glibc/stdio-common/bug28.c`
- **Purpose/Integration:** Very large compile-time-expanded format stress (16384 instances), runtime validation of every emitted chunk.
- **Key symbols/config/deps:** macro-expanded format constants (`X0..X14`), trailer check.
- **Risks/Study:** Known historical clang compile-time pain; build-time scalability concern.

### FILE: `sources/base-system/glibc/stdio-common/bug29.c`
- **Purpose/Integration:** Stress test for large format string and limited stack; validates `snprintf` with 1,000,000 positional inserts.
- **Key symbols/config/deps:** reduces `RLIMIT_STACK`, huge heap format/output buffers.
- **Risks/Study:** Resource-heavy; can expose parser stack/heap strategy regressions.

### FILE: `sources/base-system/glibc/stdio-common/bug3.c`
- **Purpose/Integration:** File overwrite-at-offset regression ensuring localized patch write/read correctness.
- **Key symbols/config/deps:** write 9000 bytes, overwrite at 8180, verify exact inserted phrase.
- **Risks/Study:** Checks buffering/seek coherence.

### FILE: `sources/base-system/glibc/stdio-common/bug4.c`
- **Purpose/Integration:** Similar to bug3 with optional block-read/write toggles via globals and getopt flags.
- **Key symbols/config/deps:** `stdio_block_read/write` globals, offset write/read roundtrip.
- **Risks/Study:** Exercises configurable buffering code paths.

### FILE: `sources/base-system/glibc/stdio-common/bug5.c`
- **Purpose/Integration:** Historic stdio bug regression where fread/fwrite pipeline could drop bytes.
- **Key symbols/config/deps:** creates input, copies via first-char + bulk fread/fwrite, shell `cmp`.
- **Risks/Study:** Uses external `cmp` and environment manipulation (`unsetenv LD_LIBRARY_PATH`); integration-sensitive.

### FILE: `sources/base-system/glibc/stdio-common/bug6.c`
- **Purpose/Integration:** scanf regression using `%2s`, whitespace scan, `%d`, `%c` sequence.
- **Key symbols/config/deps:** expects specific tokenization from input fixture.
- **Risks/Study:** Useful for simple conversion state-machine sanity.

### FILE: `sources/base-system/glibc/stdio-common/bug6.input`
- **Purpose/Integration:** Input fixture for bug6 (`XY 1234L`).
- **Key points/Risks/Study:** Must remain synchronized with expected parser outputs.

### FILE: `sources/base-system/glibc/stdio-common/bug7.c`
- **Purpose/Integration:** fseek/freopen regression suite with temp files.
- **Key symbols/config/deps:** `mkstemp`, seek relative checks, `freopen` reuse behavior.
- **Risks/Study:** Uses `/tmp`; cleanup and platform behavior matter.

### FILE: `sources/base-system/glibc/stdio-common/bug8.c`
- **Purpose/Integration:** scanf formatting tests for `%x` and fixed-width decimal splits.
- **Key symbols/config/deps:** chained `sscanf` expectations and output comparisons.
- **Risks/Study:** Parser edge behaviors around base inference and width.

### FILE: `sources/base-system/glibc/stdio-common/bug9.c`
- **Purpose/Integration:** `%n` placement and literal matching behavior tests.
- **Key symbols/config/deps:** patterns `%dab%n` and `%dab%n100`.
- **Risks/Study:** `%n` bookkeeping can regress independently from numeric conversion.

### FILE: `sources/base-system/glibc/stdio-common/ctermid.c`
- **Purpose/Integration:** Stub `ctermid` implementation returning `ENOSYS`.
- **Key symbols/config/deps:** `stub_warning(ctermid)`.
- **Risks/Study:** Behavior is intentionally non-functional in generic layer; sysdeps may override.

### FILE: `sources/base-system/glibc/stdio-common/cuserid.c`
- **Purpose/Integration:** Stub `cuserid` implementation returning `ENOSYS`.
- **Key symbols/config/deps:** `stub_warning(cuserid)`.
- **Risks/Study:** Deprecated API; generic fallback only.

### FILE: `sources/base-system/glibc/stdio-common/dprintf.c`
- **Purpose/Integration:** Variadic wrapper for fd-based formatted output.
- **Key symbols/config/deps:** `__vdprintf_internal` call, alias/export macros.
- **Risks/Study:** Thin shim; ABI symbol naming and long-double aliases matter most.

### FILE: `sources/base-system/glibc/stdio-common/err_map.h`
- **Purpose/Integration:** Error-number mapping macro indirection (`ERR_MAP(n)`), default identity mapping.
- **Key symbols/config/deps:** Used by errlist/errname generators.
- **Risks/Study:** Sysdeps may redefine mapping; consumers must always map before indexing.

### FILE: `sources/base-system/glibc/stdio-common/errlist-compat-data.h`
- **Purpose/Integration:** Placeholder include for compatibility definitions (`sys_nerr`/`_sys_nerr`) on some platforms.
- **Key points/Risks/Study:** Empty here; meaningful in overrides.

### FILE: `sources/base-system/glibc/stdio-common/errlist-data-gen.c`
- **Purpose/Integration:** Generates internal `_sys_errlist_internal` table and length from `errlist.h`.
- **Key symbols/config/deps:** `_S` macro expansion, `ERR_MAP`, includes compat data.
- **Risks/Study:** Table-index consistency with mapping is critical.

### FILE: `sources/base-system/glibc/stdio-common/errlist-data.S`
- **Purpose/Integration:** Assembly include wrapper selecting shared/non-shared generated errlist data.
- **Key symbols/config/deps:** includes `errlist-data-aux(-shared).S` plus compat header.
- **Risks/Study:** Build pipeline coupling with generated assembly targets.

### FILE: `sources/base-system/glibc/stdio-common/errlist.c`
- **Purpose/Integration:** Implements `__get_errlist(errnum)` lookup API.
- **Key symbols/config/deps:** maps via `ERR_MAP`, bounds against `_sys_errlist_internal_len`.
- **Risks/Study:** Null-return contract drives strerror fallback behavior.

### FILE: `sources/base-system/glibc/stdio-common/errname.c`
- **Purpose/Integration:** Builds compact errno-name table and index offsets for `__get_errname`.
- **Key symbols/config/deps:** union string packing trick, `_sys_errnameidx`, mapping/bounds checks.
- **Risks/Study:** Dense macro metaprogramming; offset/index alignment must remain exact.

### FILE: `sources/base-system/glibc/stdio-common/errnobug.c`
- **Purpose/Integration:** Regression test ensuring successful `fputs` on unseekable stream does not set `errno`.
- **Key symbols/config/deps:** `pipe`, `fdopen`, post-write errno check.
- **Risks/Study:** Guards against accidental errno clobbering.

### FILE: `sources/base-system/glibc/stdio-common/flockfile.c`
- **Purpose/Integration:** Stream lock function implementation.
- **Key symbols/config/deps:** `_IO_lock_lock(*stream->_lock)`, aliases `flockfile`/`_IO_flockfile`.
- **Risks/Study:** Locking primitives must align with libio threading model.

### FILE: `sources/base-system/glibc/stdio-common/fprintf.c`
- **Purpose/Integration:** Variadic `fprintf` wrapper to `__vfprintf_internal`.
- **Key symbols/config/deps:** strong/weak aliases, `_IO_fprintf` compatibility alias.
- **Risks/Study:** Symbol aliasing and ABI exposure are the main concerns.

### FILE: `sources/base-system/glibc/stdio-common/fscanf.c`
- **Purpose/Integration:** Deprecated scanf variant wrapper; explicitly enables deprecated scanf mode.
- **Key symbols/config/deps:** sets `__GLIBC_USE_DEPRECATED_SCANF=1`, calls `__vfscanf`.
- **Risks/Study:** Standards-mode differences; deprecated behavior compatibility is intentional.

### FILE: `sources/base-system/glibc/stdio-common/ftrylockfile.c`
- **Purpose/Integration:** Non-blocking stream lock attempt.
- **Key symbols/config/deps:** `_IO_lock_trylock`, aliases.
- **Risks/Study:** Return semantics must match callers expecting pthread-like trylock behavior.

### FILE: `sources/base-system/glibc/stdio-common/funlockfile.c`
- **Purpose/Integration:** Stream unlock implementation.
- **Key symbols/config/deps:** `_IO_lock_unlock`, hidden def + aliases.
- **Risks/Study:** Mispaired lock/unlock usage elsewhere can deadlock; function itself is straightforward.

### FILE: `sources/base-system/glibc/stdio-common/fxprintf.c`
- **Purpose/Integration:** Internal formatted output helpers used for diagnostics; supports narrow/wide oriented streams and nocancel variant.
- **Key symbols/config/deps:** `locked_vfxprintf`, orientation check (`_IO_fwide`), format conversion via `__mbsrtowcs`, `_IO_FLAGS2_NOTCANCEL`.
- **Risks/Study:** Orientation-sensitive conversion and temporary flag mutation on `FILE` require careful invariants.

### FILE: `sources/base-system/glibc/stdio-common/gentempfd.c`
- **Purpose/Integration:** Generic temp-fd generator stub returning failure.
- **Key symbols/config/deps:** `__gen_tempfd` hidden symbol.
- **Risks/Study:** Must be overridden by platform-specific sysdeps for functional behavior.

### FILE: `sources/base-system/glibc/stdio-common/getline.c`
- **Purpose/Integration:** Implements `getline` as newline-specialized `__getdelim`.
- **Key symbols/config/deps:** `__getline`, weak alias `getline`.
- **Risks/Study:** Thin wrapper; behavior delegates entirely to `getdelim`.

### FILE: `sources/base-system/glibc/stdio-common/getw.c`
- **Purpose/Integration:** Legacy `getw` reads `int` binary word from stream.
- **Key symbols/config/deps:** wraps `_IO_fread`.
- **Risks/Study:** Endianness/size portability limitations are inherent to API.

### FILE: `sources/base-system/glibc/stdio-common/grouping_iterator.c`
- **Purpose/Integration:** Locale grouping iterator used when emitting grouped numeric output.
- **Key symbols/config/deps:** `__grouping_iterator_init(_none)`, `__grouping_iterator_next`, handles repeating/non-repeating grouping descriptors including `CHAR_MAX`/0 semantics.
- **Risks/Study:** Group descriptor interpretation is subtle; off-by-one errors would corrupt formatted numbers.

### FILE: `sources/base-system/glibc/stdio-common/grouping_iterator.h`
- **Purpose/Integration:** Public-internal struct/function declarations for grouping iteration.
- **Key symbols/config/deps:** state fields (`remaining`, `groupings`, `separators`), hidden init APIs.
- **Risks/Study:** Comments define contract; iterator invariants should be preserved across callers.

### FILE: `sources/base-system/glibc/stdio-common/iovfscanf.c`
- **Purpose/Integration:** Compatibility implementation for legacy `_IO_vfscanf` symbol on old ports.
- **Key symbols/config/deps:** gated by `SHLIB_COMPAT(...GLIBC_2_29)`, sets optional `errp`.
- **Risks/Study:** Strictly ABI-compat scaffolding; avoid new behavior here.

### FILE: `sources/base-system/glibc/stdio-common/isoc23_fscanf.c`
- **Purpose/Integration:** ISO C23 `fscanf` variant wrapper.
- **Key symbols/config/deps:** calls `__vfscanf_internal` with `SCANF_ISOC99_A | SCANF_ISOC23_BIN_CST`.
- **Risks/Study:** Flag semantics define binary constant acceptance and allocation behavior.

### FILE: `sources/base-system/glibc/stdio-common/isoc23_scanf.c`
- **Purpose/Integration:** ISO C23 `scanf` wrapper for `stdin`.
- **Key symbols/config/deps:** same flags as C23 family.
- **Risks/Study:** Ensure consistency with other C23 entry points.

### FILE: `sources/base-system/glibc/stdio-common/isoc23_sscanf.c`
- **Purpose/Integration:** ISO C23 `sscanf` wrapper using `_IO_strfile_read`.
- **Key symbols/config/deps:** temporary string-backed `FILE`, hidden def.
- **Risks/Study:** Lifetime and flags are straightforward; parity with other wrappers is key.

### FILE: `sources/base-system/glibc/stdio-common/isoc23_vfscanf.c`
- **Purpose/Integration:** `va_list` C23 stream scanner wrapper.
- **Key symbols/config/deps:** same flag set; hidden def.
- **Risks/Study:** Thin call-through; consistency risk only.

### FILE: `sources/base-system/glibc/stdio-common/isoc23_vscanf.c`
- **Purpose/Integration:** `va_list` C23 stdin scanner wrapper.
- **Key symbols/config/deps:** same C23 flags.
- **Risks/Study:** Minimal wrapper.

### FILE: `sources/base-system/glibc/stdio-common/isoc23_vsscanf.c`
- **Purpose/Integration:** `va_list` C23 string scanner wrapper.
- **Key symbols/config/deps:** `_IO_strfile_read` + `__vfscanf_internal` flags.
- **Risks/Study:** Keep behavior aligned with non-`v` C23 variants.

### FILE: `sources/base-system/glibc/stdio-common/isoc99_fscanf.c`
- **Purpose/Integration:** ISO C99 `fscanf` variant wrapper.
- **Key symbols/config/deps:** `SCANF_ISOC99_A` flag.
- **Risks/Study:** Standards-mode compatibility.

### FILE: `sources/base-system/glibc/stdio-common/isoc99_scanf.c`
- **Purpose/Integration:** ISO C99 `scanf` wrapper for `stdin`.
- **Key symbols/config/deps:** `SCANF_ISOC99_A`.
- **Risks/Study:** Thin pass-through.

### FILE: `sources/base-system/glibc/stdio-common/isoc99_sscanf.c`
- **Purpose/Integration:** ISO C99 string scanner wrapper.
- **Key symbols/config/deps:** `_IO_strfile_read`, hidden def.
- **Risks/Study:** Common wrapper pattern.

### FILE: `sources/base-system/glibc/stdio-common/isoc99_vfscanf.c`
- **Purpose/Integration:** ISO C99 `va_list` stream wrapper.
- **Key symbols/config/deps:** `__vfscanf_internal(...SCANF_ISOC99_A)`.
- **Risks/Study:** Minimal.

### FILE: `sources/base-system/glibc/stdio-common/isoc99_vscanf.c`
- **Purpose/Integration:** ISO C99 `va_list` stdin wrapper.
- **Key symbols/config/deps:** same as above.
- **Risks/Study:** Minimal.

### FILE: `sources/base-system/glibc/stdio-common/isoc99_vsscanf.c`
- **Purpose/Integration:** ISO C99 `va_list` string wrapper.
- **Key symbols/config/deps:** `_IO_strfile_read`; contains LGPL exception notice.
- **Risks/Study:** Keep legal header intact; functional logic is tiny.

### FILE: `sources/base-system/glibc/stdio-common/itoa-digits.c`
- **Purpose/Integration:** Defines lowercase ASCII digit table for base conversions.
- **Key symbols/config/deps:** `_itoa_lower_digits`, hidden data symbol.
- **Risks/Study:** Shared low-level constant; ABI/visibility expected by conversion helpers.

### FILE: `sources/base-system/glibc/stdio-common/itoa-udigits.c`
- **Purpose/Integration:** Defines uppercase ASCII digit table.
- **Key symbols/config/deps:** `_itoa_upper_digits`.
- **Risks/Study:** Same as above.

### FILE: `sources/base-system/glibc/stdio-common/itowa-digits.c`
- **Purpose/Integration:** Wide-char digit tables (lower/upper) for wide numeric conversions.
- **Key symbols/config/deps:** `_itowa_lower_digits`, `_itowa_upper_digits`.
- **Risks/Study:** Must stay in sync with narrow tables logically.

### FILE: `sources/base-system/glibc/stdio-common/perror.c`
- **Purpose/Integration:** Implements `perror` with stream-orientation preservation strategy.
- **Key symbols/config/deps:** duplicates `stderr` fd and `fdopen` to avoid changing orientation; uses `__strerror_r` + `__fxprintf`.
- **Risks/Study:** Orientation/error-flag propagation (`_IO_ERR_SEEN`) is subtle and easy to regress.

### FILE: `sources/base-system/glibc/stdio-common/printf-parse.h`
- **Purpose/Integration:** Internal parser structures/helpers for printf format scanning.
- **Key symbols/config/deps:** `struct printf_spec`, `read_int` overflow-safe parser, `__parse_one_spec{mb,wc}`, registered modifier hooks.
- **Risks/Study:** Foundational parsing contract; argument-index overflow behavior is security-relevant.

### FILE: `sources/base-system/glibc/stdio-common/printf-parsemb.c`
- **Purpose/Integration:** Core implementation parsing one printf specifier (multibyte/wide via macro mode).
- **Key symbols/config/deps:** handles positional args, flags, width/precision `*`, length modifiers (including `w`/`wf`), built-in type mapping, user specifier tables.
- **Risks/Study:** Very high regression risk; parser correctness drives format safety and ABI behavior.

### FILE: `sources/base-system/glibc/stdio-common/printf-parsewc.c`
- **Purpose/Integration:** Wide-character parser build by compiling `printf-parsemb.c` with `COMPILE_WPRINTF`.
- **Key symbols/config/deps:** single-line macro include pattern.
- **Risks/Study:** Requires strict macro parity with multibyte build.

### FILE: `sources/base-system/glibc/stdio-common/printf-prs.c`
- **Purpose/Integration:** Implements public `parse_printf_format`, deriving argument type vectors from format strings.
- **Key symbols/config/deps:** loops `__find_specmb` + `__parse_one_specmb`, resolves width/precision arg types, invokes arginfo tables for custom specs.
- **Risks/Study:** Used by user extension APIs; wrong type inference breaks caller va_arg handling.

### FILE: `sources/base-system/glibc/stdio-common/printf.c`
- **Purpose/Integration:** `printf` front-end wrapper to `__vfprintf_internal(stdout, ...)`.
- **Key symbols/config/deps:** strong aliases for `printf` and `_IO_printf`.
- **Risks/Study:** Simple wrapper; alias integrity is key.

### FILE: `sources/base-system/glibc/stdio-common/printf.h`
- **Purpose/Integration:** Public API for printf extension mechanisms and `printf_info` metadata.
- **Key symbols/config/deps:** handler typedefs, registration APIs, `parse_printf_format`, `PA_*` type codes/flags.
- **Risks/Study:** Public contract; changes are ABI/API sensitive.

### FILE: `sources/base-system/glibc/stdio-common/printf_buffer-char.h`
- **Purpose/Integration:** Macro binding layer instantiating generic Xprintf code for multibyte buffers.
- **Key symbols/config/deps:** maps `Xprintf` prefix and `CHAR_T/MEMCPY/MEMSET/STRNLEN`.
- **Risks/Study:** Template mapping errors affect all char-buffer helpers.

### FILE: `sources/base-system/glibc/stdio-common/printf_buffer-wchar_t.h`
- **Purpose/Integration:** Macro binding layer for wide-buffer instantiation.
- **Key symbols/config/deps:** maps to `__wprintf_*` and wide memory ops.
- **Risks/Study:** Must remain parallel to char variant for functional parity.

### FILE: `sources/base-system/glibc/stdio-common/printf_buffer_as_file.c`
- **Purpose/Integration:** Adapts internal printf buffer to FILE* interface for custom formatter callbacks.
- **Key symbols/config/deps:** commit/switch synchronization of `_IO_write_*` pointers, overflow/xsputn implementations, init/terminate APIs.
- **Risks/Study:** Pointer coherence assertions and error signaling (`_IO_ERR_SEEN`) are critical; corruption here breaks callback-based formatting.

### FILE: `sources/base-system/glibc/stdio-common/printf_buffer_as_file.h`
- **Purpose/Integration:** Declares FILE-adapter structs/APIs for char and wide printf buffers.
- **Key symbols/config/deps:** `__printf_buffer_as_file`, `__wprintf_buffer_as_file`, init/get/terminate functions.
- **Risks/Study:** Layout must stay compatible with libio expectations.

### FILE: `sources/base-system/glibc/stdio-common/printf_buffer_done.c`
- **Purpose/Integration:** Char instantiation unit of generic `Xprintf_buffer_done`.
- **Key symbols/config/deps:** includes `printf_buffer-char.h` and shared generic file.
- **Risks/Study:** Template-instantiation glue; low direct logic.

### FILE: `sources/base-system/glibc/stdio-common/printf_buffer_flush.c`
- **Purpose/Integration:** Char buffer flush dispatcher selecting behavior by `__printf_buffer_mode`.
- **Key symbols/config/deps:** mode switch covers `snprintf`, file/asprintf/dprintf, fp/fphex wide bridges, obstack, `__chk_fail` for fortified mode; weak pragmas for non-shared.
- **Risks/Study:** Central state machine; missing mode handling or wrong failure propagation is high impact.

### FILE: `sources/base-system/glibc/stdio-common/printf_buffer_pad_1.c`
- **Purpose/Integration:** Char instantiation of generic repeated-char writer.
- **Key symbols/config/deps:** template include only.
- **Risks/Study:** Behavior inherited from generic implementation.

### FILE: `sources/base-system/glibc/stdio-common/printf_buffer_putc_1.c`
- **Purpose/Integration:** Char instantiation of overflow putc helper.
- **Key symbols/config/deps:** template include only.
- **Risks/Study:** Inherits generic semantics.

### FILE: `sources/base-system/glibc/stdio-common/printf_buffer_puts_1.c`
- **Purpose/Integration:** Char instantiation of string write helper.
- **Key symbols/config/deps:** template include only.
- **Risks/Study:** Inherits generic semantics.

### FILE: `sources/base-system/glibc/stdio-common/printf_buffer_to_file.c`
- **Purpose/Integration:** Writes printf-buffer output into FILE streams, switching between direct file buffer and internal staging.
- **Key symbols/config/deps:** `__printf_buffer_to_file_switch/flush/init/done`, stage buffer fallback, one-char workaround for buggy flush-only overflow path (bug 28949 mention).
- **Risks/Study:** FILE buffer pointer syncing and partial-write handling are delicate.

### FILE: `sources/base-system/glibc/stdio-common/printf_buffer_to_file.h`
- **Purpose/Integration:** Declares char/wide buffer-to-file structs/APIs.
- **Key symbols/config/deps:** stage arrays sized by `PRINTF_BUFFER_SIZE_TO_FILE_STAGE`.
- **Risks/Study:** Shared interface across multiple formatter backends.

### FILE: `sources/base-system/glibc/stdio-common/printf_buffer_write.c`
- **Purpose/Integration:** Char instantiation of generic blob write helper.
- **Key symbols/config/deps:** template include only.
- **Risks/Study:** Inherits generic semantics.

### FILE: `sources/base-system/glibc/stdio-common/printf_fp.c`
- **Purpose/Integration:** Main floating-point formatter for `%e/%f/%g` (and wide/i18n bridges), using GMP limbs for precision/rounding/grouping.
- **Key symbols/config/deps:** `__printf_fp_buffer_1`, `hack_digit`, mpn extract/multiply/divide, locale grouping iterator, i18n/outdigit translation, wide conversion bridges (`_fp_to_wide`).
- **Risks/Study:** Very high complexity and performance sensitivity; rounding mode, locale substitution, and buffer translation paths are major regression hotspots.

### FILE: `sources/base-system/glibc/stdio-common/printf_fphex.c`
- **Purpose/Integration:** Hex-float formatter `%a/%A` and wide translation support.
- **Key symbols/config/deps:** handles IEEE encodings, precision rounding, exponent formatting, locale decimal replacement, optional float128 path.
- **Risks/Study:** Edge-case rounding/exponent adjustments are subtle, especially near carry-over boundaries.

### FILE: `sources/base-system/glibc/stdio-common/printf_function_invoke.c`
- **Purpose/Integration:** Char instantiation of generic custom-specifier callback invoker.
- **Key symbols/config/deps:** includes `printf_buffer_as_file.h` and `Xprintf_function_invoke.c`.
- **Risks/Study:** Behavior inherited; callback error propagation remains important.

### FILE: `sources/base-system/glibc/stdio-common/printf_size.c`
- **Purpose/Integration:** Implements GNU `%b/%B`-style size suffix formatter (`printf_size`) and arginfo helper.
- **Key symbols/config/deps:** selects binary/decimal unit tables, scales float, delegates numeric rendering to `__printf_fp`, handles wide and padding logic.
- **Risks/Study:** Mixed responsibility (unit logic + delegated formatting) can hide width/sign bugs.

### FILE: `sources/base-system/glibc/stdio-common/psiginfo-data.h`
- **Purpose/Integration:** Macro list of `si_code` descriptions per signal for code-generated tables.
- **Key symbols/config/deps:** `P(n,s)` entries gated by `NOW`.
- **Risks/Study:** Text/data consistency with platform `si_code` values is essential.

### FILE: `sources/base-system/glibc/stdio-common/psiginfo-define.h`
- **Purpose/Integration:** Generates packed string blobs and offset tables for one signal’s `si_code` descriptions.
- **Key symbols/config/deps:** macro metaprogramming with line-based field names and `offsetof`.
- **Risks/Study:** Fragile preprocessor technique; maintain include ordering carefully.

### FILE: `sources/base-system/glibc/stdio-common/psiginfo.c`
- **Purpose/Integration:** Implements `psiginfo`, building human-readable signal/si_code messages and writing to stderr.
- **Key symbols/config/deps:** auto-generated per-signal code tables, realtime signal naming, fallback code text, `__fmemopen` + `__write_nocancel`.
- **Risks/Study:** Message assembly logic has many branches; ensure no localization or bounds regressions.

### FILE: `sources/base-system/glibc/stdio-common/psignal.c`
- **Purpose/Integration:** Implements simpler signal-description printer `psignal`.
- **Key symbols/config/deps:** looks up `__sys_siglist`, localized unknown-signal fallback via `__asprintf`/`__fxprintf`.
- **Risks/Study:** Must remain async-friendly enough for intended usage contexts (though not strictly async-signal-safe).

### FILE: `sources/base-system/glibc/stdio-common/putw.c`
- **Purpose/Integration:** Legacy `putw` writes binary `int` to stream.
- **Key symbols/config/deps:** wraps `_IO_fwrite`.
- **Risks/Study:** Non-portable API by design (size/endianness).

### FILE: `sources/base-system/glibc/stdio-common/reg-modifier.c`
- **Purpose/Integration:** Runtime registration and matching of custom printf length modifiers.
- **Key symbols/config/deps:** `__printf_modifier_table`, lock-protected `__register_printf_modifier`, modifier matchers for mb/wc, cleanup hook `__libc_printf_freemem`.
- **Risks/Study:** Global mutable registry + longest-match logic; thread safety and memory lifecycle are key concerns.

