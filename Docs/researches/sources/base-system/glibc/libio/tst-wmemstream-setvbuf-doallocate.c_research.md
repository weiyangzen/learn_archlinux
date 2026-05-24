# Research: sources/base-system/glibc/libio/tst-wmemstream-setvbuf-doallocate.c

Source group: `group-002358-d96eba1fb463`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/libio/tst-widetext.input`
- **Purpose:** UTF-8 corpus covering (almost) all BMP code points for wide/locale/libio decoding tests.
- **Important symbols/configuration:** Explicitly excludes C0/C1 controls; notes surrogates `U+D800..U+DFFF` and `U+FFFE/U+FFFF` are not normally valid UTF-8 scalar values.
- **Dependencies:** Consumed as test input data by libio/wide-char tests.
- **Integration role:** Regression fixture for decoder, stream, and wide I/O behavior across scripts/blocks.
- **Risks:** Very large/complex fixture; easy to mishandle encoding, line endings, or editor normalization.
- **Study notes:** Good reference for block-by-block Unicode coverage assumptions in historical glibc tests.

## FILE: `sources/base-system/glibc/libio/tst-wmemstream-setbuf.c`
- **Purpose:** Wide-char variant of memstream `setbuf` regression test for BZ #34019.
- **Important symbols/configuration:** `#define TEST_WCHAR` then includes shared test body `tst-memstream-setbuf.c`.
- **Dependencies:** Template-style dependency on common narrow/wide test implementation.
- **Integration role:** Ensures `open_wmemstream` follows expected buffering semantics.
- **Risks:** Behavior is mostly in included file; this wrapper can hide test intent unless both files are read together.
- **Study notes:** Pattern repeats across many `tst-wmemstream*.c` files.

## FILE: `sources/base-system/glibc/libio/tst-wmemstream-setvbuf-doallocate.c`
- **Purpose:** Tests `setvbuf` + `open_wmemstream` allocation behavior (BZ #34019).
- **Important symbols/configuration:** `TEST_WCHAR` specialization of `tst-memstream-setvbuf-doallocate.c`.
- **Dependencies:** Shared test implementation in `libio/tst-memstream-setvbuf-doallocate.c`.
- **Integration role:** Validates wide memstream buffering/allocation path parity with narrow memstream.
- **Risks:** Wrapper-only file; correctness tied to included generic source.
- **Study notes:** Useful with `wfiledoalloc.c` to understand wide-buffer allocation expectations.

## FILE: `sources/base-system/glibc/libio/tst-wmemstream1.c`
- **Purpose:** Wide memstream regression plus GCC warning-compat check for `fclose(open_wmemstream(...))`.
- **Important symbols/configuration:** `test_open_wmemstream_no_stdio`, GCC>=11 `-Wmismatched-dealloc` diagnostics, macro specialization (`CHAR_T`, `W`, `OPEN_MEMSTREAM`) then include `tst-memstream1.c`.
- **Dependencies:** `<wchar.h>`, forward-declared `fclose`, shared memstream test body.
- **Integration role:** Confirms API usage compiles cleanly and runtime memstream behavior matches generic tests.
- **Risks:** Diagnostic behavior compiler-version dependent.
- **Study notes:** Tests both direct call and function-pointer call to `open_wmemstream`.

## FILE: `sources/base-system/glibc/libio/tst-wmemstream2.c`
- **Purpose:** Wide-char instantiation of second memstream test scenario.
- **Important symbols/configuration:** `CHAR_T`, `W`, `OPEN_MEMSTREAM` macros; includes `tst-memstream2.c`.
- **Dependencies:** Shared template test file and `<wchar.h>`.
- **Integration role:** Extends memstream test matrix to `open_wmemstream`.
- **Risks:** Actual logic not local; requires reading included source.
- **Study notes:** Minimal wrapper; indicates heavy reuse strategy in libio tests.

## FILE: `sources/base-system/glibc/libio/tst-wmemstream3.c`
- **Purpose:** Wide memstream test variant with custom `fwrite`-like helper.
- **Important symbols/configuration:** `fwwrite` uses `fputwc`, macros for generic body (`PRINTF`, `FWRITE_FUNC`, `FPUTC`, `STRCMP`) then includes `tst-memstream3.c`.
- **Dependencies:** `<wchar.h>`, generic memstream test.
- **Integration role:** Verifies write paths when data is emitted via wide-char primitives.
- **Risks:** `fwwrite` return semantics (`return n` on error) are custom and worth checking against caller expectations.
- **Study notes:** Good example of adapting byte-oriented generic tests to wide interfaces.

## FILE: `sources/base-system/glibc/libio/tst-wmemstream4.c`
- **Purpose:** Wide memstream regression test wrapper for BZ #21037.
- **Important symbols/configuration:** `TEST_WCHAR` + include `tst-memstream4.c`.
- **Dependencies:** Shared memstream test source.
- **Integration role:** Ensures bug fix applies to wide memstream implementation.
- **Risks:** Wrapper-only; hidden behavior in included file.
- **Study notes:** Bug-tagged regression anchoring specific historical failure.

## FILE: `sources/base-system/glibc/libio/tst-wmemstream5.c`
- **Purpose:** Standalone warning/regression test around `open_wmemstream` + `fclose`.
- **Important symbols/configuration:** GCC diagnostic push/pop for `-Wmismatched-dealloc`, local `do_test`, `TEST_FUNCTION do_test ()`, includes `../test-skeleton.c`.
- **Dependencies:** `<wchar.h>`, glibc test skeleton framework.
- **Integration role:** Compile-time and runtime sanity for wide memstream API usage without `<stdio.h>` in same TU.
- **Risks:** Compiler-diagnostic portability differences.
- **Study notes:** Similar intent to `tst-wmemstream1.c` but self-contained with test-skeleton harness.

## FILE: `sources/base-system/glibc/libio/tst_getwc.c`
- **Purpose:** Basic `getwc` functional test in C locale.
- **Important symbols/configuration:** Reads stdin into `wchar_t buf`, compares to expected literal.
- **Dependencies:** `<stdio.h>`, `<wchar.h>`.
- **Integration role:** Smoke test for wide input path and EOF/WEOF handling.
- **Risks:** Loop bound uses `n < sizeof(buf) - 1` (bytes vs elements), potentially out-of-bounds for long input.
- **Study notes:** Input-controlled regression (`tst_getwc.input`) masks bound issue in normal runs.

## FILE: `sources/base-system/glibc/libio/tst_getwc.input`
- **Purpose:** Golden stdin content for `tst_getwc.c`.
- **Important symbols/configuration:** Single line `This is a test of getwc`.
- **Dependencies:** Paired with test executable.
- **Integration role:** Deterministic expected string.
- **Risks:** Newline and encoding normalization can affect comparison.
- **Study notes:** Keep exact trailing newline behavior.

## FILE: `sources/base-system/glibc/libio/tst_putwc.c`
- **Purpose:** End-to-end wide output/input test for `putwc`/`getwc`, reopen/rewind paths, and larger write volume.
- **Important symbols/configuration:** `OBJPFX` temp file, `test-skeleton.c`, `add_temp_file`, `%m` diagnostics, 4098-char write stress loop.
- **Dependencies:** stdio/wchar/error/test-skeleton support.
- **Integration role:** Validates persistence, buffering, and basic wide stream correctness.
- **Risks:** Same byte-vs-element bound bug pattern in read loops (`n < sizeof(buf)-1`).
- **Study notes:** Covers both in-process rewind and close/reopen behavior.

## FILE: `sources/base-system/glibc/libio/tst_swprintf.c`
- **Purpose:** Regression/behavioral tests for `swprintf` return values, truncation failure, and terminator safety.
- **Important symbols/configuration:** `tests[]` matrix, `TEST_COMPARE`/`TEST_COMPARE_STRING_WIDE`, sentinel `0xabcd`, includes `support/test-driver.c`.
- **Dependencies:** support check framework, `<wchar.h>`, `<errno.h>`.
- **Integration role:** Exercises length edge cases (`n=0,1,2,...`) and format variants (`%s`, `%ls`, precision zero).
- **Risks:** `if (res < 0 && tests[n].n < 0)` is dead code (`n` is `size_t`), likely intended to use `exp`.
- **Study notes:** Good file to inspect for glibc’s expected `swprintf` truncation semantics.

## FILE: `sources/base-system/glibc/libio/tst_swscanf.c`
- **Purpose:** Functional test of `swscanf` parsing mixed narrow/wide conversions.
- **Important symbols/configuration:** Tests `%d`, `%s`, `%S`, `%c`, `%C` from wide input string literals.
- **Dependencies:** `<wchar.h>`, `<string.h>`, `<stdio.h>`.
- **Integration role:** Confirms conversion rules and assignment counts.
- **Risks:** Uses glibc-specific `%S/%C` compatibility semantics that differ across C libraries.
- **Study notes:** Helpful for understanding deprecated/legacy scanf format behavior.

## FILE: `sources/base-system/glibc/libio/tst_wprintf.c`
- **Purpose:** Minimal runtime smoke test for `fputws` and `wprintf`.
- **Important symbols/configuration:** Mixed narrow/wide format arguments; `%Iu` integer format.
- **Dependencies:** stdio + wchar stdlib interfaces.
- **Integration role:** Confirms basic wide formatted output path to stdout.
- **Risks:** `%Iu` portability is implementation-specific.
- **Study notes:** Very small test; primarily catches obvious breakage.

## FILE: `sources/base-system/glibc/libio/tst_wprintf2.c`
- **Purpose:** More complete `fwprintf` test across locale, buffering modes, append/readback.
- **Important symbols/configuration:** `setlocale("en_US.UTF-8")`, `mkstemp`, `fdopen`, `setvbuf(...,_IONBF)`, precision string test `%6.3s`.
- **Dependencies:** locale, stdio, unistd, file descriptors, errno/error helpers.
- **Integration role:** Validates wide-output encoding/format to file and interoperability with narrow `fgets`.
- **Risks:** Hardcoded locale may fail on systems lacking `en_US.UTF-8`.
- **Study notes:** Useful example of wide write then multibyte readback validation.

## FILE: `sources/base-system/glibc/libio/tst_wscanf.c`
- **Purpose:** stdin-driven `wscanf` parsing test.
- **Important symbols/configuration:** Format `%s %S %c%C %d`; checks exact parsed values.
- **Dependencies:** `<wchar.h>`, `<string.h>`, stdin fixture.
- **Integration role:** Runtime validation of mixed narrow/wide scan assignments.
- **Risks:** Same `%S/%C` non-portable legacy behavior assumption.
- **Study notes:** Companion input fixture controls determinism.

## FILE: `sources/base-system/glibc/libio/tst_wscanf.input`
- **Purpose:** Input fixture for `tst_wscanf.c`.
- **Important symbols/configuration:** `Hello World !! 42`.
- **Dependencies:** Fed to test stdin.
- **Integration role:** Matches expected parse shape for `%s %S %c%C %d`.
- **Risks:** Whitespace/token changes break test immediately.
- **Study notes:** Keeps mixed char/wchar scan expectations simple.

## FILE: `sources/base-system/glibc/libio/vasprintf.c`
- **Purpose:** Core `vasprintf` implementation using internal printf buffer framework.
- **Important symbols/configuration:** `struct __printf_buffer_asprintf`, `direct[PRINTF_BUFFER_SIZE_ASPRINTF]`, `__printf_buffer_flush_asprintf`, `__vasprintf_internal`, `ldbl_weak_alias`.
- **Dependencies:** `printf_buffer` infra, malloc/realloc/free, errno, mode flags.
- **Integration role:** Produces dynamically allocated formatted strings for libc/public API.
- **Risks:** Allocation growth/overflow boundaries; careful `INT_MAX` guard and failure propagation required.
- **Study notes:** Uses small stack “direct” buffer first, then heap; final exact-size `realloc`/copy + NUL termination.

## FILE: `sources/base-system/glibc/libio/vscanf.c`
- **Purpose:** Deprecated `vscanf` frontend.
- **Important symbols/configuration:** Forces `__GLIBC_USE_DEPRECATED_SCANF 1`; `_IO_vscanf` delegates to `__vfscanf_internal(stdin,...)`; weak alias to `vscanf`.
- **Dependencies:** libio internals (`libioP.h`), stdio.
- **Integration role:** ABI/backward-compat layer.
- **Risks:** Legacy scanf behavior intentionally preserved, including historical quirks.
- **Study notes:** Thin wrapper; core parsing logic is elsewhere.

## FILE: `sources/base-system/glibc/libio/vsnprintf.c`
- **Purpose:** `vsnprintf` implementation via internal printf buffer with truncation/discard handling.
- **Important symbols/configuration:** `__printf_buffer_flush_snprintf`, `__printf_buffer_snprintf_init/done`, `__vsnprintf_internal`, aliases for `__vsnprintf` and `vsnprintf`.
- **Dependencies:** `printf_buffer` framework, `array_length/array_end`.
- **Integration role:** Central formatted-output path for bounded narrow buffers.
- **Risks:** Subtle null-termination/truncation semantics; code explicitly preserves historical behavior for overlaps/short buffers.
- **Study notes:** Flush switches to discard buffer after caller buffer fills, while tracking full logical length.

## FILE: `sources/base-system/glibc/libio/vswprintf.c`
- **Purpose:** Wide-char bounded formatter backend (`vswprintf`).
- **Important symbols/configuration:** `__vswprintf_internal`, `__wprintf_buffer_init`, explicit `maxlen==0` fail, exact-fill treated as failure because no room for terminator, weak alias.
- **Dependencies:** wide printf buffer internals, errno/format support.
- **Integration role:** Defines glibc `vswprintf` truncation/error behavior.
- **Risks:** Return/error semantics differ from some platforms; callers must handle `-1`.
- **Study notes:** Terminator handling is explicit and conservative.

## FILE: `sources/base-system/glibc/libio/vtables.c`
- **Purpose:** Defines and validates libio jump tables (vtables) for all FILE backends.
- **Important symbols/configuration:** `__io_vtables[]`, many `JUMP_INIT` entries (`IO_FILE_JUMPS`, `IO_WFILE_JUMPS`, cookie/proc/mem/wmem, compat old jumps), `_IO_vtable_check`, `IO_accept_foreign_vtables`, stdfile constructor check, symbol aliases.
- **Dependencies:** `libioP.h`, loader/dl internals (`ldsodefs.h`, `_dl_addr`), pointer guard, SHLIB compat macros.
- **Integration role:** Critical hardening boundary; ensures FILE vtable pointers are valid and compatible across namespaces/compat modes.
- **Risks:** Security-sensitive logic; any mistaken acceptance/rejection can cause exploitation surface or false aborts.
- **Study notes:** Includes exceptions for non-default namespaces and static-dlopen interoperability.

## FILE: `sources/base-system/glibc/libio/vwprintf.c`
- **Purpose:** `vwprintf` frontend.
- **Important symbols/configuration:** `__vwprintf` delegates to `__vfwprintf_internal(stdout,...)`, strong alias to `vwprintf`.
- **Dependencies:** `libioP.h`, stdarg, stdio, wchar.
- **Integration role:** Public API entrypoint for wide formatted output to `stdout`.
- **Risks:** Minimal local risk; depends on internal formatter correctness.
- **Study notes:** Thin wrapper design mirrors many glibc stdio frontends.

## FILE: `sources/base-system/glibc/libio/vwscanf.c`
- **Purpose:** Deprecated `vwscanf` frontend.
- **Important symbols/configuration:** Enables deprecated scanf mode and delegates to `__vfwscanf_internal(stdin,...)`; strong alias `vwscanf`.
- **Dependencies:** `libioP.h`, `<wchar.h>`.
- **Integration role:** ABI compatibility for legacy wide scanf variant.
- **Risks:** Preserves old scanf behaviors intentionally.
- **Study notes:** Logic is almost entirely in shared internal scanner.

## FILE: `sources/base-system/glibc/libio/wfiledoalloc.c`
- **Purpose:** Allocates wide-character buffer for FILE objects.
- **Important symbols/configuration:** `_IO_wfile_doallocate`, `_IO_file_doallocate`, `_IO_USER_BUF` sizing rule, `_IO_wsetb`.
- **Dependencies:** libio internals + `malloc`.
- **Integration role:** Bridges narrow FILE buffer allocation with wide stream state.
- **Risks:** Correct size translation is subtle (`bytes` vs `wchar_t` units), especially with user-provided buffers.
- **Study notes:** Returns `EOF` on allocation failure; central to wide buffered I/O readiness.

