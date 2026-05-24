# Research: sources/base-system/glibc/libio/tst-cleanup-nostart-stop-gc-static.c

Source group: `group-002357-ccbd85ea33c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/libio/tst-bz24051.c`
- **Purpose:** Regression test for BZ#24051: reassigning `stdout` must redirect narrow and wide stdio APIs.
- **Important symbols/config:** `__NO_INLINE__`, `#pragma ... O0`, `do_test_narrow`, `do_test_wide`; explicit `#undef putchar/putwchar`.
- **Dependencies:** `stdio.h`, `wchar.h`, glibc test helpers (`create_temp_file`, `TEST_VERIFY*`, `test-driver`).
- **Integration role:** Verifies `stdout` global stream replacement is honored across `printf/puts/putchar` and wide variants.
- **Risks/study notes:** Heavily relies on disabling inlining to avoid macro/inline bypass; catches regressions where APIs bind old stream internals.

### `sources/base-system/glibc/libio/tst-bz24153.c`
- **Purpose:** Regression test for BZ#24153: assigning `stdin` must redirect all input entry points.
- **Important symbols/config:** `call_vscanf`, `call_vwscanf`, `narrow`, `wide`, `gets` legacy path; `__NO_INLINE__` + O0.
- **Dependencies:** temp file helpers, xstdio/xunistd wrappers, `stdio/wchar/stdarg`.
- **Integration role:** Validates redirection across locked/unlocked, variadic scan, and legacy `gets`.
- **Risks/study notes:** Uses obsolete `gets` intentionally for compatibility behavior; stdio state restoration (`old_stdin`) is key.

### `sources/base-system/glibc/libio/tst-bz24228.c`
- **Purpose:** Memory-corruption regression harness for legacy libio path (BZ#24228).
- **Important symbols/config:** `mtrace()` in `do_test`.
- **Dependencies:** `mcheck.h`, `support/test-driver.h`.
- **Integration role:** Enables heap tracing for an externally-arranged scenario (paired with map file).
- **Risks/study notes:** By itself does not assert; effective only with test harness leak/corruption checks.

### `sources/base-system/glibc/libio/tst-bz24228.map`
- **Purpose:** Linker map forcing old libio path by hiding `_IO_stdin_used`.
- **Important symbols/config:** `local: _IO_stdin_used;`.
- **Dependencies:** Linker version-script semantics.
- **Integration role:** Ensures test executes legacy `oldfileops` implementation when available.
- **Risks/study notes:** Architecture-dependent availability of old path can affect coverage.

### `sources/base-system/glibc/libio/tst-bz28828.c`
- **Purpose:** Regression test for crash in mixed stdin/stdout wide I/O flow (BZ#28828).
- **Important symbols/config:** `setvbuf(stdout, ..., _IOLBF, 0)`, `fgetwc(stdin)`, `fputwc(10, stdout)`.
- **Dependencies:** `support/check`, `xstdio`, `wchar`.
- **Integration role:** Minimal reproducer ensuring `fputwc` path stays safe after prior wide read.
- **Risks/study notes:** Input-driven; relies on companion `.input`.

### `sources/base-system/glibc/libio/tst-bz28828.input`
- **Purpose:** Runtime input fixture for `tst-bz28828.c`.
- **Important symbols/config:** Text `hello`.
- **Dependencies:** Test harness stdin redirection.
- **Integration role:** Ensures `fgetwc` consumes actual input before write step.
- **Risks/study notes:** Tiny but required for deterministic path.

### `sources/base-system/glibc/libio/tst-cleanup-default-static.c`
- **Purpose:** Variant build wrapper for cleanup test (static/default flags).
- **Important symbols/config:** `#include "tst-cleanup.c"`.
- **Dependencies:** Shared test body.
- **Integration role:** Expands matrix coverage for link mode.
- **Risks/study notes:** Behavior defined entirely in included file.

### `sources/base-system/glibc/libio/tst-cleanup-default.c`
- **Purpose:** Default dynamic variant wrapper for cleanup behavior.
- **Important symbols/config:** Includes `tst-cleanup.c`.
- **Dependencies:** Shared body.
- **Integration role:** Baseline matrix member.
- **Risks/study notes:** Thin harness only.

### `sources/base-system/glibc/libio/tst-cleanup-nostart-stop-gc-static.c`
- **Purpose:** Static + specific GC/start-stop linker option variant.
- **Important symbols/config:** Includes `tst-cleanup.c`.
- **Dependencies:** Build system linker flags.
- **Integration role:** Probes destructor/cleanup behavior under section GC variant.
- **Risks/study notes:** Variant semantics come from build flags, not source.

### `sources/base-system/glibc/libio/tst-cleanup-nostart-stop-gc.c`
- **Purpose:** Dynamic variant for same start/stop GC scenario.
- **Important symbols/config:** Includes shared cleanup test.
- **Dependencies:** Build config.
- **Integration role:** Adds non-static coverage point.
- **Risks/study notes:** Wrapper only.

### `sources/base-system/glibc/libio/tst-cleanup-start-stop-gc-static.c`
- **Purpose:** Static wrapper for start-stop-gc cleanup scenario.
- **Important symbols/config:** Includes `tst-cleanup.c`.
- **Dependencies:** Linker/test matrix.
- **Integration role:** Complements other cleanup variants.
- **Risks/study notes:** No standalone logic.

### `sources/base-system/glibc/libio/tst-cleanup-start-stop-gc.c`
- **Purpose:** Dynamic wrapper for start-stop-gc cleanup scenario.
- **Important symbols/config:** Includes `tst-cleanup.c`.
- **Dependencies:** Shared body.
- **Integration role:** Matrix completeness.
- **Risks/study notes:** Wrapper only.

### `sources/base-system/glibc/libio/tst-cleanup.c`
- **Purpose:** Verifies `stdout` flush still occurs after `atexit` callback, including `--gc-sections`-linked binaries.
- **Important symbols/config:** `hook()` writes `"hello"`; `main` registers via `atexit`.
- **Dependencies:** `stdio`, `stdlib`; external harness compares output.
- **Integration role:** Checks process-exit cleanup ordering in stdio finalization.
- **Risks/study notes:** Relies on process termination semantics, not explicit assertions.

### `sources/base-system/glibc/libio/tst-cleanup.exp`
- **Purpose:** Expected output fixture for cleanup test.
- **Important symbols/config:** Single line `hello`.
- **Dependencies:** Test driver output comparison.
- **Integration role:** Pass/fail oracle for all cleanup wrappers.
- **Risks/study notes:** Mismatch indicates flush ordering regression.

### `sources/base-system/glibc/libio/tst-closeall.c`
- **Purpose:** Regression for BZ#31963: opening file after closing all std streams must not crash.
- **Important symbols/config:** `xfclose(stdin/stdout/stderr)`, then `xfopen("/dev/null","w")`.
- **Dependencies:** support check/xstdio.
- **Integration role:** Exercises stdio global list/initialization after full teardown.
- **Risks/study notes:** Depends on special handling of standard streams.

### `sources/base-system/glibc/libio/tst-eof.c`
- **Purpose:** Validates EOF indicator behavior after `fdopen` and full read.
- **Important symbols/config:** `feof` checks before/after `fread`; uses `test-skeleton` prepare/test hooks.
- **Dependencies:** temp file creation, POSIX I/O.
- **Integration role:** Guards fundamental EOF state transitions.
- **Risks/study notes:** Legacy skeleton-style test; direct error prints.

### `sources/base-system/glibc/libio/tst-ext.c`
- **Purpose:** Functional test for GNU `stdio_ext.h` introspection/control APIs.
- **Important symbols/config:** `__fbufsize`, `__freading`, `__fwriting`, `__freadable`, `__fwritable`, `__fpending`, `__fpurge`, `__flbf`.
- **Dependencies:** GNU extension API, tmpfile, stdio.
- **Integration role:** Confirms internal-state query APIs match actual stream state transitions.
- **Risks/study notes:** GNU-specific behavior; not portable C semantics.

### `sources/base-system/glibc/libio/tst-ext2.c`
- **Purpose:** Checks initial `__freading/__fwriting` state by open mode.
- **Important symbols/config:** tests `w`, `r`, `r+`, `w+`; prepares temp filename.
- **Dependencies:** `stdio_ext.h`, `test-skeleton`.
- **Integration role:** Complements `tst-ext.c` by focusing on initial flags.
- **Risks/study notes:** Uses printed diagnostics and bit comparisons.

### `sources/base-system/glibc/libio/tst-fclose-unopened.c`
- **Purpose:** Regression/contract-adjacent behavior: second `fclose(stdin)` returns `EOF`.
- **Important symbols/config:** closes standard stream twice; `TEST_COMPARE`.
- **Dependencies:** `support/check`.
- **Integration role:** Protects compatibility expectations relied on by some code.
- **Risks/study notes:** Explicitly not standard-mandated for general streams; special-case standard streams.

### `sources/base-system/glibc/libio/tst-fclose-unopened2.c`
- **Purpose:** Same as above, but with allocated internal buffer path.
- **Important symbols/config:** `mtrace()`, pre-read from stdin fixture then double `fclose`.
- **Dependencies:** `mcheck`, support check.
- **Integration role:** Ensures no UAF/leak differences when buffer already allocated.
- **Risks/study notes:** Requires `.input` fixture to force buffering path.

### `sources/base-system/glibc/libio/tst-fclose-unopened2.input`
- **Purpose:** Input fixture (`"fclose\n"`) for buffer-allocation test.
- **Important symbols/config:** 6 bytes + newline noted in source.
- **Dependencies:** harness stdin redirection.
- **Integration role:** Guarantees `fread` allocates stdin buffer.
- **Risks/study notes:** Short deterministic payload.

### `sources/base-system/glibc/libio/tst-fdopen-seek-failure.c`
- **Purpose:** Regression for BZ#31840: `fdopen` append mode failure must not leak on non-`SEEK_END`-capable fd.
- **Important symbols/config:** opens `/proc/self/mem`, expects `fdopen(fd,"a")==NULL` and `errno==EINVAL`, `mtrace`.
- **Dependencies:** Linux `/proc`, mcheck, support wrappers.
- **Integration role:** Verifies cleanup on constructor-time seek failure.
- **Risks/study notes:** Platform-specific; guarded with `FAIL_UNSUPPORTED` when path missing.

### `sources/base-system/glibc/libio/tst-fflush-NULL.c`
- **Purpose:** Parameterized variant of fflush equivalence test for `fflush(NULL)`.
- **Important symbols/config:** `FILE_FLUSH_TYPE 0`, `S_FLUSH_TYPE "NULL"`, includes skeleton.
- **Dependencies:** `tst-fflush-skeleton.c`.
- **Integration role:** One half of semantic-equivalence pair.
- **Risks/study notes:** Behavior assessed comparatively.

### `sources/base-system/glibc/libio/tst-fflush-skeleton.c`
- **Purpose:** Shared core proving `fflush(NULL)` and per-stream `fflush(FILE*)` produce same observable effects.
- **Important symbols/config:** `file_tracking`, mmap-based file visibility, `file_flush`, `file_changed`.
- **Dependencies:** mmap/stat/temp/support helpers, xstdio/xunistd.
- **Integration role:** Stresses flushing across 10 files, write and read-write modes.
- **Risks/study notes:** Uses mmap snapshot and fd offsets; failures can indicate flush or file-position sync bugs.

### `sources/base-system/glibc/libio/tst-fflush.c`
- **Purpose:** Parameterized variant for `fflush(FILE*)`.
- **Important symbols/config:** `FILE_FLUSH_TYPE 1`, includes same skeleton.
- **Dependencies:** shared skeleton.
- **Integration role:** Counterpart to `tst-fflush-NULL.c`.
- **Risks/study notes:** Comparison pair expected to stay behaviorally aligned.

### `sources/base-system/glibc/libio/tst-fgetc-after-eof.c`
- **Purpose:** Regression for sticky EOF semantics (C99 requirement).
- **Important symbols/config:** pseudo-tty setup (`support_openpty`), `clearerr` gate, custom `XWRITE`.
- **Dependencies:** tty helper, support check, POSIX I/O.
- **Integration role:** Ensures `fgetc` keeps returning EOF until `clearerr`, even if kernel buffer receives new data.
- **Risks/study notes:** Historically diverged behavior (SysV vs BSD/C99); test anchors modern requirement.

### `sources/base-system/glibc/libio/tst-fgetwc.c`
- **Purpose:** Validates `fgetwc` on UTF-8 input with unbuffered stdin.
- **Important symbols/config:** `setlocale("de_DE.UTF-8")`, `_IONBF`, expected wchar codepoint array.
- **Dependencies:** locale, wide I/O, test-skeleton.
- **Integration role:** Checks conversion correctness and EOF/error handling.
- **Risks/study notes:** Locale availability is a prerequisite.

### `sources/base-system/glibc/libio/tst-fgetwc.input`
- **Purpose:** UTF-8 fixture for `tst-fgetwc.c` (Cyrillic + ASCII lines).
- **Important symbols/config:** `йцукен\nqwerty\n`.
- **Dependencies:** harness input injection.
- **Integration role:** Drives deterministic conversion assertions.
- **Risks/study notes:** Encoding-sensitive.

### `sources/base-system/glibc/libio/tst-fgetws.c`
- **Purpose:** Li18nux-derived test for `fgetws` behavior on invalid multibyte sequences.
- **Important symbols/config:** constructs two temp files with invalid UTF-8 fragments; checks `errno==EILSEQ` and partial-line behavior.
- **Dependencies:** locale, temp files, wide I/O.
- **Integration role:** Exercises error/partial-read semantics of line-oriented wide input.
- **Risks/study notes:** Mixes strict failure and partial success expectations; useful for edge-case regressions.

### `sources/base-system/glibc/libio/tst-file-init-race.c`
- **Purpose:** Concurrency race test around FILE initialization and `fflush(NULL)`.
- **Important symbols/config:** two threads (`fopen/fclose` loop and `fflush(NULL)` loop), `atomic_bool stop`.
- **Dependencies:** pthreads, atomics, support xthread/check.
- **Integration role:** Detects races in `_IO_new_file_init_internal`-adjacent paths.
- **Risks/study notes:** Time-based stress (3s); intermittent bugs targeted.

### `sources/base-system/glibc/libio/tst-fopen-compat.c`
- **Purpose:** Compatibility test: `fopen` with GLIBC_2.0-era `_IO_stderr_` copy relocation.
- **Important symbols/config:** `TEST_COMPAT`, `_IO_USE_OLD_IO_FILE`, `compat_symbol_reference`, path buffer integrity check.
- **Dependencies:** shlib compatibility framework, old symbol versions.
- **Integration role:** Guards ABI compatibility for old binaries.
- **Risks/study notes:** Conditionally unsupported where compat range absent.

### `sources/base-system/glibc/libio/tst-fopenloc.c`
- **Purpose:** Tests `fopen` mode extension `,ccs=` and regressions BZ#17916/BZ#18906.
- **Important symbols/config:** huge invalid `ccs` string stack-limit scenario; `r,ccs=+ISO-8859-1` flag parsing check.
- **Dependencies:** locale, mtrace, rlimit, fcntl, support wrappers.
- **Integration role:** Covers encoding-mode parser robustness and fd flag correctness.
- **Risks/study notes:** Includes resource-limit manipulation; parser edge cases critical.

### `sources/base-system/glibc/libio/tst-fopenloc2.c`
- **Purpose:** Validates `,ccs=` decoding for UCS-4LE/BE input.
- **Important symbols/config:** table-driven encoding cases; dynamic mode string via `asprintf`.
- **Dependencies:** test-skeleton, temp file, wide I/O.
- **Integration role:** Confirms endian-specific wide conversion in fopen locale mode.
- **Risks/study notes:** Checks both string content and exact wchar length.

### `sources/base-system/glibc/libio/tst-fputws.c`
- **Purpose:** Ensures multibyte wide output works on unbuffered stream.
- **Important symbols/config:** locale `en_US.UTF-8`, `_IONBF`, writes `L"\xbe\n"`.
- **Dependencies:** locale, wide stdio, test-skeleton.
- **Integration role:** Regression guard for unbuffered wide conversion/output path.
- **Risks/study notes:** Locale requirement.

### `sources/base-system/glibc/libio/tst-freopen.c`
- **Purpose:** Comprehensive `freopen` regression suite (basic behavior, BZ#21398, return-stream identity).
- **Important symbols/config:** `do_test_basic`, `do_test_bz21398`, `do_test_return_stream`; GCC `-Wmismatched-dealloc` guard.
- **Dependencies:** support check/temp_file, libc-diag, stdio.
- **Integration role:** Protects semantics across reopen, closed-fd stdin case, and compiler-attribute correctness.
- **Risks/study notes:** Mixes runtime and compile-time contract validation.

### `sources/base-system/glibc/libio/tst-fseek.c`
- **Purpose:** Validates `fseek/ftell` correctness with wide writes (`SEEK_SET` and `SEEK_END`).
- **Important symbols/config:** locale `ja_JP.UTF-8`, writes Japanese chars, compares saved offsets.
- **Dependencies:** locale, temp file helper, wide stdio.
- **Integration role:** Guards position accounting in multibyte/wide conversion mode.
- **Risks/study notes:** Locale-sensitive; offset bugs can be subtle.

### `sources/base-system/glibc/libio/tst-ftell-active-handler.c`
- **Purpose:** Large matrix test for `ftell` consistency when underlying fd and stream active-handle state diverge.
- **Important symbols/config:** helper macros for `fopen/fdopen`; tests: `do_ftell_test`, `do_write_test`, `do_append_test`, `do_rewind_test`, `do_ftruncate_test`; supports narrow/wide function pointers.
- **Dependencies:** locale, fd operations, wide/narrow stdio, test-skeleton.
- **Integration role:** Deep coverage of active-handle synchronization rules and append semantics.
- **Risks/study notes:** Complex expected offsets; high value for regression study of stream/fd coordination.

### `sources/base-system/glibc/libio/tst-ftell-append.c`
- **Purpose:** Regression: `ftell` in `a+` after read then write should report end-of-file position.
- **Important symbols/config:** `init_file`, `do_one_test`; runs regular and wide modes.
- **Dependencies:** locale, temp file, test-skeleton.
- **Integration role:** Focused subset of append-mode position semantics.
- **Risks/study notes:** Uses small read buffer to force mixed read/write state transitions.

### `sources/base-system/glibc/libio/tst-ftell-partial-wide.c`
- **Purpose:** Prevent `ftell` infinite loop after partial wide conversion due to buffer constraints.
- **Important symbols/config:** large repeated `L'ご'` strings, writes to temp stream while reporting offsets.
- **Dependencies:** locale, wide I/O, test-skeleton.
- **Integration role:** Stresses conversion state machine under large multibyte expansion.
- **Risks/study notes:** Primarily liveness/crash regression rather than exact-content check.

### `sources/base-system/glibc/libio/tst-fwrite-error.c`
- **Purpose:** Ensures `fwrite` on closed underlying fd returns 0, sets `errno=EBADF`, and stream error flag.
- **Important symbols/config:** unbuffered stream via `_IONBF`, close/unlink before write.
- **Dependencies:** POSIX fd ops, stdio, test-skeleton.
- **Integration role:** Validates write-error propagation contract.
- **Risks/study notes:** Depends on direct fd invalidation path.

### `sources/base-system/glibc/libio/tst-getdelim.c`
- **Purpose:** POSIX-conformance and regression tests for `getdelim` (BZ#29917, BZ#28038, EOF-last-line handling).
- **Important symbols/config:** invalid argument check (`EINVAL` + `ferror`), NUL delimiter memstream tests, post-EOF buffer preservation tests.
- **Dependencies:** support check/xstdio/temp_file.
- **Integration role:** Broad behavioral guard for line-buffer allocation and EOF semantics.
- **Risks/study notes:** Good reference for nuanced `getdelim` expectations.

### `sources/base-system/glibc/libio/tst-memstream-setbuf.c`
- **Purpose:** BZ#34019 regression: `setbuf` must not replace `open_memstream` growable result buffer.
- **Important symbols/config:** macroized via `tst-memstream.h`; writes one char and verifies NUL-terminated output.
- **Dependencies:** memstream helper header, test-driver.
- **Integration role:** Protects stream hook behavior in memstream implementation.
- **Risks/study notes:** Applies to narrow/wide variants via header macros.

### `sources/base-system/glibc/libio/tst-memstream-setvbuf-doallocate.c`
- **Purpose:** BZ#34019 regression for `setvbuf(...,_IOFBF,0)` doallocate path on memstream/wmemstream.
- **Important symbols/config:** explicit flush/close checkpoints after writing `A`, then `B`.
- **Dependencies:** `tst-memstream.h`.
- **Integration role:** Ensures generic allocation hook does not clobber user-visible grow buffer.
- **Risks/study notes:** Targets subtle internal hook ordering.

### `sources/base-system/glibc/libio/tst-memstream.h`
- **Purpose:** Shared macros/utilities for memstream tests, including wchar parametrization.
- **Important symbols/config:** `TEST_WCHAR` branch, `fwwrite`, `OPEN_MEMSTREAM`, `FPUTC/FWRITE` aliases.
- **Dependencies:** mcheck, support/check, stdio/wchar.
- **Integration role:** Enables one test source pattern to cover narrow and wide memstream APIs.
- **Risks/study notes:** Macro indirection can hide actual called function; read alongside concrete test compile flags.

### `sources/base-system/glibc/libio/tst-memstream1.c`
- **Purpose:** Basic memstream correctness: empty flush/close must produce empty allocated buffer.
- **Important symbols/config:** sentinel pointer/len initialization, `mcheck_pedantic`.
- **Dependencies:** mcheck, test-skeleton.
- **Integration role:** Validates output pointer update contract even without writes.
- **Risks/study notes:** Good baseline for buffer lifecycle expectations.

### `sources/base-system/glibc/libio/tst-memstream2.c`
- **Purpose:** Stress test for memstream growth and content integrity over many writes/flushes.
- **Important symbols/config:** 800x100 write loops, length/content verification each round, timeout 100.
- **Dependencies:** mcheck, test-skeleton.
- **Integration role:** Detects reallocation/data-corruption issues under heavy incremental growth.
- **Risks/study notes:** Long-running; catches cumulative memory issues.

### `sources/base-system/glibc/libio/tst-memstream3.c`
- **Purpose:** Regression tests for BZ#18241 and BZ#20181 in memstream seeking/overwrite behavior.
- **Important symbols/config:** `do_test_bz18241` (invalid seek should set `EINVAL` without poisoning stream), `do_test_bz20181` (overwrite at start and preserve size/content).
- **Dependencies:** mcheck, stdio, varargs helpers, test-skeleton.
- **Integration role:** Covers nuanced seek/error semantics and non-truncating overwrite.
- **Risks/study notes:** Uses custom error printer; good bug-history anchor.

### `sources/base-system/glibc/libio/tst-memstream4.c`
- **Purpose:** BZ#21037 regression: `freopen` should flush old memstream state even when reopen fails.
- **Important symbols/config:** initializes `buf` with `"old"`, writes `"new"`, calls failing `freopen("invalid-file",...)`, checks buffer updated.
- **Dependencies:** `tst-memstream.h`, support checks.
- **Integration role:** Ensures flush side effects occur before stream replacement failure path.
- **Risks/study notes:** Tests failure-path correctness, often undercovered.

### `sources/base-system/glibc/libio/tst-mmap-eofsync.c`
- **Purpose:** Tests mmap-stdio synchronization after hitting EOF and external file growth.
- **Important symbols/config:** open mode `"rm"` (mmap read), read first line, hit EOF, append via fd, then retry reads.
- **Dependencies:** `test-skeleton`, temp file helper, POSIX write.
- **Integration role:** Verifies stream state can resync with changed file after EOF/clearerr.
- **Risks/study notes:** Behavior around EOF stickiness vs file change is nuanced.

### `sources/base-system/glibc/libio/tst-mmap-fflushsync.c`
- **Purpose:** Similar to above but synchronization triggered by `fflush(f)` instead of EOF probe.
- **Important symbols/config:** calls `fflush` on read stream in mmap mode before external append.
- **Dependencies:** same class as `tst-mmap-eofsync`.
- **Integration role:** Ensures flush path refreshes/invalidates mmap state appropriately.
- **Risks/study notes:** `fflush` on input stream semantics are implementation-sensitive.

### `sources/base-system/glibc/libio/tst-mmap-offend.c`
- **Purpose:** Regression for mmap stdio reading past EOF / off-end seek behavior.
- **Important symbols/config:** read full file, seek far beyond EOF, verify `fread==0` with `feof`, rewind and read again.
- **Dependencies:** `test-skeleton`, temp file helper.
- **Integration role:** Guards correctness after off-end seek on mmap-backed stream.
- **Risks/study notes:** Ensures EOF/error flags and subsequent rewind path remain sane.

### `sources/base-system/glibc/libio/tst-mmap-setvbuf.c`
- **Purpose:** Validates `setvbuf` works on mmap-readonly `fopen(...,"rm")` streams.
- **Important symbols/config:** user-provided 4KB buffer, read/compare fixed text.
- **Dependencies:** stdio, mkstemp, libc-diag.
- **Integration role:** Tests interplay of custom buffering with mmap stdio path.
- **Risks/study notes:** Old but useful for mmap+setvbuf compatibility.

### `sources/base-system/glibc/libio/tst-mmap2-eofsync.c`
- **Purpose:** Page-sized EOF sync test on mmap stream, including truncate-after-read case.
- **Important symbols/config:** two pages (`'a'` then `'b'`), EOF after page1, append page2 then read, later truncate and verify EOF after `fflush`.
- **Dependencies:** `xmalloc`, page size APIs, test-skeleton.
- **Integration role:** Higher-volume analog of eofsync tests with page-boundary conditions.
- **Risks/study notes:** Combines growth and shrink scenarios; good for stale-mapping bugs.

### `sources/base-system/glibc/libio/tst-popen-fork.c`
- **Purpose:** Concurrency test for `popen/pclose` interacting with concurrent `fork`.
- **Important symbols/config:** background thread loops `popen("true","r")`; main loops 100 forks where child also does popen.
- **Dependencies:** pthread/atomics, support xthread/xunistd/check.
- **Integration role:** Detects inherited lock/intermediate state deadlocks/corruption.
- **Risks/study notes:** Race-focused; may only catch intermittent issues under stress.

### `sources/base-system/glibc/libio/tst-popen1.c`
- **Purpose:** Checks `'e'` mode handling in `popen` for `FD_CLOEXEC`.
- **Important symbols/config:** compare `popen("...","r")` vs `popen("...","re")` with `fcntl(F_GETFD)`.
- **Dependencies:** fcntl, stdio, test-skeleton.
- **Integration role:** Ensures CLOEXEC extension semantics are implemented.
- **Risks/study notes:** Verifies file descriptor flag contract, not command output.

### `sources/base-system/glibc/libio/tst-setvbuf1.c`
- **Purpose:** BZ#2337-derived test for buffer lifetime/safety with wide output after `setvbuf`.
- **Important symbols/config:** aligned static buffer, `fdopen(dup(STDOUT_FILENO),"a")`, `fwprintf`, post-`fclose` buffer touch.
- **Dependencies:** locale, wide stdio, test-skeleton.
- **Integration role:** Guards against invalid freeing/use of user-supplied setvbuf buffer.
- **Risks/study notes:** Alignment suggests historical page/buffer edge case relevance.

### `sources/base-system/glibc/libio/tst-sprintf-chk-ub.c`
- **Purpose:** Fortified build variant of overlapping-buffer sprintf UB test.
- **Important symbols/config:** `_FORTIFY_SOURCE 2`, includes `tst-sprintf-ub.c`.
- **Dependencies:** fortified libc headers/build flags.
- **Integration role:** Confirms fortified and non-fortified observable differences remain expected.
- **Risks/study notes:** Behavior intentionally differs by fortify level.

### `sources/base-system/glibc/libio/tst-sprintf-ub.c`
- **Purpose:** Tests overlapping src/dst behavior across `sprintf/snprintf/v*` family.
- **Important symbols/config:** enum-driven function selector; expected differs for fortified `sprintf`.
- **Dependencies:** stdio, stdarg, support checks.
- **Integration role:** Captures historical behavior contracts (including UB-ish overlap cases).
- **Risks/study notes:** Includes typo `FUNCTION_SNPRINF` but functionally used consistently.

### `sources/base-system/glibc/libio/tst-sscanf.c`
- **Purpose:** Validates `%l[...]` scanset into `wchar_t` buffer.
- **Important symbols/config:** format `"%l[abc]"`, input `"abbcXab"`, expects `L"abbc"`.
- **Dependencies:** stdio/wchar, test-skeleton.
- **Integration role:** Simple regression for wide scanset conversion.
- **Risks/study notes:** Minimal coverage but good sanity test.

### `sources/base-system/glibc/libio/tst-stderr-compat.c`
- **Purpose:** ABI compatibility test: `fclose` on GLIBC_2.0 `_IO_stderr_`.
- **Important symbols/config:** `TEST_COMPAT`, old `_IO_FILE` mode, weak `do_fclose` wrapper.
- **Dependencies:** shlib compatibility machinery, support checks.
- **Integration role:** Ensures old exported stderr object remains closeable.
- **Risks/study notes:** Conditional; no-op success path when compat range unavailable.

### `sources/base-system/glibc/libio/tst-stdio-static.c`
- **Purpose:** Static-link regression trigger for BZ#33300 (`stdio.o` after `strip --strip-unneeded`).
- **Important symbols/config:** direct `main` with `printf("OK\n")`.
- **Dependencies:** static toolchain scenario.
- **Integration role:** Minimal executable to expose static-link symbol/section issue.
- **Risks/study notes:** Effect depends on build/strip pipeline, not runtime logic complexity.

### `sources/base-system/glibc/libio/tst-swscanf.c`
- **Purpose:** Locale-sensitive `swscanf` scanset behavior tests for narrow/wide destination forms.
- **Important symbols/config:** table with `%[...]`, `%[^...]`, range cases and `only_C_locale` gating.
- **Dependencies:** locale, wide stdio/string.
- **Integration role:** Exercises parsing differences across locales/char classes.
- **Risks/study notes:** Locale availability can gate coverage; C-locale-only range expectations are explicit.

### `sources/base-system/glibc/libio/tst-ungetwc1.c`
- **Purpose:** Basic `ungetwc` correctness: pushed-back wchar should be read back.
- **Important symbols/config:** locale `de_DE.UTF-8`, push `0x00E4`, compare with `getwc`.
- **Dependencies:** temp file, wide I/O, test-skeleton.
- **Integration role:** Validates pushback buffer behavior in wide streams.
- **Risks/study notes:** Straightforward but locale-dependent.

### `sources/base-system/glibc/libio/tst-ungetwc2.c`
- **Purpose:** Verifies `ftell` position transitions around `getwc`/`ungetwc`.
- **Important symbols/config:** expects offsets 1 -> 0 -> 1.
- **Dependencies:** locale, temp file, wide I/O.
- **Integration role:** Guards position accounting for wide pushback.
- **Risks/study notes:** Useful for offset bugs in multibyte state tracking.

### `sources/base-system/glibc/libio/tst-vtables-common.c`
- **Purpose:** Shared core for libio custom-vtable validation tests (security/compat behavior).
- **Important symbols/config:** `shared` counters, custom `_IO_jump_t jumps`, `my_file_create`, subprocess crash checks, `_IO_init` compatibility enable path, `run_tests`.
- **Dependencies:** internal `libioP.h`, support subprocess/shared-memory helpers, namespace/check utilities.
- **Integration role:** Verifies invalid custom vtables abort when disabled and method dispatch works when compatibility enabled.
- **Risks/study notes:** Uses deprecated internal libio interfaces; test itself warns not to treat as API guidance.

### `sources/base-system/glibc/libio/tst-vtables-interposed.c`
- **Purpose:** Runs vtable tests with compatibility enabled via stdfile interposition.
- **Important symbols/config:** redefines `_IO_file_jumps`, includes `stdfiles.c`, sets `TEST_NO_SETVBUF`.
- **Dependencies:** `tst-vtables-common.c`, `libioP.h`, test-driver.
- **Integration role:** Covers interposed-standard-stream deployment mode.
- **Risks/study notes:** Intentionally breaks normal std handles for test process; driver adjustments required.

### `sources/base-system/glibc/libio/tst-vtables.c`
- **Purpose:** Runs common vtable tests in “initially disabled” mode.
- **Important symbols/config:** `do_test -> run_tests(true)`.
- **Dependencies:** `tst-vtables-common.c`, test-driver.
- **Integration role:** Baseline security posture test (invalid handles should abort).
- **Risks/study notes:** Relies on fatal stderr text matching.

### `sources/base-system/glibc/libio/tst-wbackup-leak.c`
- **Purpose:** Regression for BZ#33999: wide backup buffer must be freed on stream finish.
- **Important symbols/config:** repeated `open_wmemstream` + `ungetwc` scenario; compares `mallinfo2().uordblks` before/after 1000 rounds.
- **Dependencies:** malloc introspection, wide stdio, support checks.
- **Integration role:** Detects leak in wide backup path linked to recent bug history.
- **Risks/study notes:** Heuristic threshold (`<4096`) allows allocator noise.

### `sources/base-system/glibc/libio/tst-wfile-sync.c`
- **Purpose:** BZ#20568 regression: `_IO_wfile_sync` should not crash; offset must synchronize.
- **Important symbols/config:** read one wide char, switch to unbuffered via `setvbuf`, verify fd offset `==1`.
- **Dependencies:** locale, temp file, support xstdio/xunistd/check.
- **Integration role:** Tests wide-read buffer sync when changing buffering mode.
- **Risks/study notes:** Locale needed; focuses on crash + offset correctness.

### `sources/base-system/glibc/libio/tst-wfiledoallocate-static.c`
- **Purpose:** Static-link regression trigger for BZ#33935 involving `_IO_wfile_doallocate`.
- **Important symbols/config:** direct `main` calls `wprintf`.
- **Dependencies:** wide stdio in static build context.
- **Integration role:** Minimal reproducer in static-link matrix.
- **Risks/study notes:** Build/link configuration drives relevance.

### `sources/base-system/glibc/libio/tst-widetext.c`
- **Purpose:** Large-scale wide-text roundtrip test (character-wise and line-wise I/O).
- **Important symbols/config:** UTF-8 stdin -> `iconv` to `WCHAR_T`; writes/reads with `fputwc/fgetwc` then `fputws/fgetws`; validates against original multibyte bytes.
- **Dependencies:** iconv, locale, temp files, wide and narrow stdio.
- **Integration role:** End-to-end stress test for wide conversion and buffering correctness on large input.
- **Risks/study notes:** Complex, high-value integration test; failures can stem from conversion, positioning, or buffering layers.

