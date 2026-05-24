# Research: sources/base-system/glibc/stdio-common/tst-printf-format-as-ldouble.c

Source group: `group-002592-707a02928c5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/stdio-common/tst-fdopen2.c`
- **Purpose/role:** Validates `fdopen` mode compatibility and read/write semantics across `w`, `r`, `a`, `r+`, `w+`, `a+`.
- **Key points:** Uses temp helpers (`support_create_temp_directory`, `xopen`, `xunlink`), checks `EINVAL` on mode mismatch, verifies `ferror/feof` behavior after invalid ops; risk is subtle state handling (reuse of same fd after failed `fdopen`) and mode-transition assumptions.

### `sources/base-system/glibc/stdio-common/tst-ferror.c`
- **Purpose/role:** Basic regression for `ferror`/`clearerr` on `stdin`.
- **Key points:** Uses scripted input and illegal `fputc` to `stdin` to force error bit; verifies startup-clean, post-read clean, post-error set, post-`clearerr` clear.

### `sources/base-system/glibc/stdio-common/tst-ferror.input`
- **Purpose/role:** Provides deterministic stdin content for `tst-ferror.c`.
- **Key points:** Single line ensures initial `fgets` succeeds before intentional error injection.

### `sources/base-system/glibc/stdio-common/tst-fflush-all-input.c`
- **Purpose/role:** Reproduces/fixes bug 32369: `fflush(NULL)` must flush input-file state too.
- **Key points:** Tests byte and wide streams plus implicit flush-at-exit in child processes (`xfork`/`xwaitpid`); critical invariant is file offset staying consistent after flush paths.

### `sources/base-system/glibc/stdio-common/tst-fflush-mmap.c`
- **Purpose/role:** Regression for bug 32535 (`fflush` after `ungetc` with mmap-backed stream `"rm"`).
- **Key points:** Sequence `fgetc`→`ungetc`→`fflush` must preserve correct next-read position; depends on temp file helpers and mmap mode support.

### `sources/base-system/glibc/stdio-common/tst-fgets.c`
- **Purpose/role:** Minimal regression (bug 713-derived) for `fgets` and `fgets_unlocked` on memstream.
- **Key points:** Uses `xfmemopen` over `"hello"` and checks returned pointer equality (`bp == buf`) for both APIs.

### `sources/base-system/glibc/stdio-common/tst-fgets2.c`
- **Purpose/role:** Deep `fgets` error-path test suite using custom `fopencookie` backend.
- **Key points:** Important symbols: `Cookie`, `io_read/io_write/io_seek/io_clean`, `bytes_read`, `check_flags`; covers zero-length buffer, embedded NUL, wrong mode, closed-fd stream, and (optional) debug-only invalid descriptor tests; study focus is stream flags (`feof`/`ferror`) and post-close callback safety.

### `sources/base-system/glibc/stdio-common/tst-fileno.c`
- **Purpose/role:** Confirms `fileno(stdin/stdout/stderr)` matches `STDIN_FILENO/STDOUT_FILENO/STDERR_FILENO`.
- **Key points:** Simple identity test with diagnostic print; low risk but catches descriptor table regressions.

### `sources/base-system/glibc/stdio-common/tst-fmemopen.c`
- **Purpose/role:** Basic `fmemopen` functional check on mapped file data.
- **Key points:** Writes real file, mmaps read-only, then re-reads via `fmemopen`; validates byte sequence, EOF/error flags; integration with legacy `test-skeleton` and custom `PREPARE`.

### `sources/base-system/glibc/stdio-common/tst-fmemopen2.c`
- **Purpose/role:** Broader `fmemopen` semantics (`w`, no-user-buffer, zero-length buffer).
- **Key points:** Verifies `ftello/fseeko` position rules, overwrite/null-termination effects, `fflush` error `ENOSPC` on length-0 write, and distinction between `"w"` vs `"w+"` truncation.

### `sources/base-system/glibc/stdio-common/tst-fmemopen3.c`
- **Purpose/role:** Append/read mode conformance and historical bugs (BZ#6544, #13151, #14292).
- **Key points:** Checks initial position in `a/a+`, behavior with no `'\0'` in backing buffer, `SEEK_END` negative offsets, EOF-position stability, and append-write forcing end-of-data semantics.

### `sources/base-system/glibc/stdio-common/tst-fmemopen4.c`
- **Purpose/role:** Regression for BZ#1930/#20005: `fflush` must not reset `fmemopen` position.
- **Key points:** Writes `"test"` in `"r+"`, compares `ftell` pre/post `fflush`.

### `sources/base-system/glibc/stdio-common/tst-fopen.c`
- **Purpose/role:** Comprehensive mode-matrix test for `fopen` (r/r+/w/w+/a/a+ plus mode flags).
- **Key points:** Exercises read/write legality, `errno` (`ENOENT`, `EBADF`, `EINVAL`), initial positions, append behavior, valid extra flags (`c/e/m/x/b` combos), invalid modes not creating files; high-value integration test for mode parser and open flags mapping.

### `sources/base-system/glibc/stdio-common/tst-fphex-wide.c`
- **Purpose/role:** Wide-char variant wrapper for `%a`/`%A` hex-float format tests.
- **Key points:** Defines `WIDE 1` then includes shared `tst-fphex.c`.

### `sources/base-system/glibc/stdio-common/tst-fphex.c`
- **Purpose/role:** Validates exact formatting of `%a`/`%e` variants under width/flags.
- **Key points:** Macro-parameterized narrow/wide implementation; compares full expected strings and lengths; risk area is exact padding/prefix behavior and compiler warning handling via `libc-diag`.

### `sources/base-system/glibc/stdio-common/tst-fread.c`
- **Purpose/role:** Coverage for `fread` success, EOF, partial element, read error, zero-size/items.
- **Key points:** Uses temp file `"file1"`; checks `ret`, buffer contents, `feof/ferror/ftell`; includes forced EBADF by closing underlying fd.

### `sources/base-system/glibc/stdio-common/tst-freopen2-main.c`
- **Purpose/role:** Large positive test matrix for `freopen`/`freopen64` semantics and flags.
- **Key points:** Tests mode transitions, repeated `freopen`, `b/+/e/m/x`, `,ccs=` conversions, error-state reset, close-error ignoring (`/dev/full`), `freopen(NULL, ...)` including renamed/deleted files, descriptor leak checks (`support_descriptors_*`); core integration test for stream rebind lifecycle.

### `sources/base-system/glibc/stdio-common/tst-freopen2.c`
- **Purpose/role:** Instantiates `tst-freopen2-main.c` for `freopen` with `freopen64` as alternate path.
- **Key points:** `#define FREOPEN freopen`, `OTHER_FREOPEN freopen64`.

### `sources/base-system/glibc/stdio-common/tst-freopen3-main.c`
- **Purpose/role:** Negative-path `freopen` tests (open failure handling).
- **Key points:** Verifies `wx` failure on existing file and that old stream fd is closed even when new open fails; includes descriptor leak checks.

### `sources/base-system/glibc/stdio-common/tst-freopen3.c`
- **Purpose/role:** `freopen` instantiation wrapper for `tst-freopen3-main.c`.
- **Key points:** Sets `FREOPEN` macro to `freopen`.

### `sources/base-system/glibc/stdio-common/tst-freopen4-main.c`
- **Purpose/role:** `freopen(NULL, ...)` behavior in chroot/no-proc-like constraints.
- **Key points:** Requires root/chroot capability; renamed/deleted file reopen may succeed or fail, but must not crash/leak; emphasizes robustness over strict success.

### `sources/base-system/glibc/stdio-common/tst-freopen4.c`
- **Purpose/role:** Wrapper using `freopen` for `tst-freopen4-main.c`.
- **Key points:** Macro-only indirection.

### `sources/base-system/glibc/stdio-common/tst-freopen5.c`
- **Purpose/role:** Large-offset behavior across `freopen` vs `freopen64`.
- **Key points:** Seeks to `1<<32`, writes byte; expects `EFBIG` on 32-bit `off_t` when using plain `freopen`; includes fd leak checks and cleanup of huge files.

### `sources/base-system/glibc/stdio-common/tst-freopen6-main.c`
- **Purpose/role:** Reopening standard streams (`stdin`, `stderr`, `stdout`).
- **Key points:** Confirms returned pointer identity (`== stdin/stderr/stdout`), content correctness (`perror`, redirected `printf`), and temporary restoration of old stdout via `dup`/`fdopen`.

### `sources/base-system/glibc/stdio-common/tst-freopen6.c`
- **Purpose/role:** `freopen` instantiation wrapper for std-stream test.
- **Key points:** Macro selects `freopen`.

### `sources/base-system/glibc/stdio-common/tst-freopen64-2.c`
- **Purpose/role:** Runs `tst-freopen2-main.c` with primary `freopen64`.
- **Key points:** `FREOPEN=freopen64`, `OTHER_FREOPEN=freopen`.

### `sources/base-system/glibc/stdio-common/tst-freopen64-3.c`
- **Purpose/role:** Failure-path variant using `freopen64`.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-freopen64-4.c`
- **Purpose/role:** Chroot robustness variant using `freopen64`.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-freopen64-6.c`
- **Purpose/role:** Standard-stream reopening variant using `freopen64`.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-freopen64-7.c`
- **Purpose/role:** Cancellation-handling variant using `freopen64`.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-freopen7-main.c`
- **Purpose/role:** Thread cancellation behavior when toggling `c` mode (`rc`/`r`) via `freopen`.
- **Key points:** Two-thread semaphore-coordinated tests with fifo: `rc->r` should allow cancellation around `freopen`; `r->rc` should defer cancellation during cancellability-disabled I/O; risks are race-sensitive synchronization assumptions.

### `sources/base-system/glibc/stdio-common/tst-freopen7.c`
- **Purpose/role:** `freopen` instantiation wrapper for cancellation tests.
- **Key points:** Macro selects `freopen`.

### `sources/base-system/glibc/stdio-common/tst-fseek-mmap.c`
- **Purpose/role:** Regression for mmap stream seek issues (bug 32529).
- **Key points:** Validates `fseek(SEEK_CUR)` correctness after `ungetc` and after input-side `fflush`; uses `"rm"` mode.

### `sources/base-system/glibc/stdio-common/tst-fseek.c`
- **Purpose/role:** Extensive `fseek/fseeko` semantics validation.
- **Key points:** Covers EOF-flag reset, absolute/relative/end seeks, consistency with `lseek`, timestamp changes after writes/seeks, `ungetc` interaction, `SEEK_END`/`ftello` correctness; broad integration of stdio buffering and kernel file offset updates.

### `sources/base-system/glibc/stdio-common/tst-fwrite-bz29459.c`
- **Purpose/role:** Reproducer for bug 29459 (`fwrite` on closed redirected stdout must propagate `EPIPE`).
- **Key points:** Standalone `main` (not test-driver) with high-iteration loop, line-buffered stdout, ignored `SIGPIPE`, success condition is partial write + `ferror(stdout)` + `errno==EPIPE`.

### `sources/base-system/glibc/stdio-common/tst-fwrite-bz29459.sh`
- **Purpose/role:** Harness script to create pipe-close scenario for `tst-fwrite-bz29459`.
- **Key points:** Runs program with stdout piped to `head -n1`, checks stderr output contains `Success`; integration glue for non-test-driver test.

### `sources/base-system/glibc/stdio-common/tst-fwrite-memstrm.c`
- **Purpose/role:** `fwrite` behavior on memory streams in read-only and writable modes.
- **Key points:** `test_ro` checks zero-size/no-op writes and error on real write to `"r"` stream; `test_rw` cross-product of `size`/`nmemb` verifies returned element counts and boundary integrity with sentinel bytes.

### `sources/base-system/glibc/stdio-common/tst-fwrite-overflow.c`
- **Purpose/role:** Tests internal stdio write-buffer overflow path.
- **Key points:** Forces requests `> BUFSIZ`, writes in blocks or single huge item, flushes/rewinds/verifies exact byte equality; key risk addressed is buffer-overflow-path data corruption.

### `sources/base-system/glibc/stdio-common/tst-fwrite-pipe.c`
- **Purpose/role:** Confirms `fwrite` surfaces `EPIPE` when writing to pipe whose reader closed.
- **Key points:** Parent/child pipe choreography ensures `_IO_CURRENTLY_PUTTING` path is exercised; expects transition from successful writes to partial write with `ferror==1` and `errno==EPIPE`.

### `sources/base-system/glibc/stdio-common/tst-fwrite-pos.c`
- **Purpose/role:** Verifies `ftell` consistency under partial kernel writes.
- **Key points:** Uses FUSE test FS to inject partial `FUSE_WRITE` replies while app writes via `fwrite`; invariant: logical stream position advances by requested bytes, not backend partial write chunks; integration-heavy with `support/fuse.h`.

### `sources/base-system/glibc/stdio-common/tst-fwrite-ro.c`
- **Purpose/role:** Simple `fwrite` on read-only file stream.
- **Key points:** Zero-size ops return 0/no error; real write returns 0 and sets error; checks file size unchanged (`st_size==0`).

### `sources/base-system/glibc/stdio-common/tst-fwrite.c`
- **Purpose/role:** Legacy regression (bug 1078-derived) for repeated byte writes after mixed I/O.
- **Key points:** Uses `create_temp_file`, `fdopen("w+")`, initial write/flush/read then 10k single-byte writes; monitors for loop write failures.

### `sources/base-system/glibc/stdio-common/tst-getline-enomem.c`
- **Purpose/role:** Forces `getline` allocation failure and validates `ENOMEM`.
- **Key points:** Infinite-data `fopencookie` reader + reduced `RLIMIT_AS`; checks `ret==-1`, `errno==ENOMEM`, stream error flag set, no EOF.

### `sources/base-system/glibc/stdio-common/tst-getline.c`
- **Purpose/role:** Comprehensive `getline` conformance and error-behavior matrix.
- **Key points:** Custom cookie stream with programmable errors; validates EINVAL parameter checks, embedded NUL handling, realloc behavior, EOF/error transitions, sticky `ferror`, EBADF/EAGAIN propagation, and contract that `*lineptr`/`*n` stay usable after calls.

### `sources/base-system/glibc/stdio-common/tst-gets.c`
- **Purpose/role:** Deprecated `gets` behavior test (explicitly re-enabled prototype).
- **Key points:** Ensures newline stripping and exact line content (`foo`, `bar`) from input fixture.

### `sources/base-system/glibc/stdio-common/tst-gets.input`
- **Purpose/role:** Input fixture for `tst-gets.c`.
- **Key points:** Two lines (`foo`, `bar`) to validate sequential `gets` behavior.

### `sources/base-system/glibc/stdio-common/tst-grouping.c`
- **Purpose/role:** Regression for numeric grouping around rounding boundaries (BZ 12394).
- **Key points:** In `de_DE.UTF-8`, compares neighboring values expected to format identically post-rounding across `%f`/`%g` widths.

### `sources/base-system/glibc/stdio-common/tst-grouping2.c`
- **Purpose/role:** Bug 29530 regression: grouping with very large field width.
- **Key points:** `sprintf("%'*d", 1000, 1000)` should not crash and should place `" 1.000"` at tail.

### `sources/base-system/glibc/stdio-common/tst-grouping3.c`
- **Purpose/role:** Bug 30068 regression: grouping separators must be counted in width.
- **Key points:** Checks `%+-'13.9d` output length/content in `de_DE.UTF-8` (`"+001.234.567 "`).

### `sources/base-system/glibc/stdio-common/tst-grouping_iterator.c`
- **Purpose/role:** Unit tests internal `grouping_iterator` implementation.
- **Key points:** Rebuilds with internal source include (`grouping_iterator.c`), tests many grouping strings and locale-derived metadata (`outdigit_bytes`, `non_repeating_groups`, separator count); high value for internal algorithm correctness and locale edge cases.

### `sources/base-system/glibc/stdio-common/tst-long-dbl-fphex.c`
- **Purpose/role:** Checks `%La/%LA` long-double hex formatting accepts implementation-variant normalized forms.
- **Key points:** Accepts four valid outputs for value `24.5`; skips when `NO_LONG_DOUBLE`.

### `sources/base-system/glibc/stdio-common/tst-memstream-string.c`
- **Purpose/role:** Stress-test `open_memstream` growth when appending many variable-size string chunks.
- **Key points:** Uses `xmemstream` wrappers; verifies total length, NUL-termination, and deterministic character pattern over 25k bytes for chunk sizes 1..30.

### `sources/base-system/glibc/stdio-common/tst-obprintf.c`
- **Purpose/role:** Memory-safety stress for `obstack_printf`.
- **Key points:** Heavy loops with periodic `obstack_finish` and pedantic `mcheck_check_all`; exercises many chunk positions.

### `sources/base-system/glibc/stdio-common/tst-perror.c`
- **Purpose/role:** Validates `perror` output and stream orientation behavior (narrow/wide).
- **Key points:** Redirects `stderr` to temp file, checks expected messages in mode-0, narrow, and wide cases; ensures `perror` itself does not force orientation unexpectedly.

### `sources/base-system/glibc/stdio-common/tst-popen.c`
- **Purpose/role:** Basic `popen`/`pclose` functional test.
- **Key points:** Confirms pipe stream is byte-oriented (`fwide<0`), reads expected `"test\n"`, EOF on second `getline`, and `pclose` status 0.

### `sources/base-system/glibc/stdio-common/tst-popen2.c`
- **Purpose/role:** Multiple `popen` streams after closing `stdout`.
- **Key points:** Saves fd for diagnostics, closes `stdout`, opens two read pipes, validates each output and close status; regression for stdio-global robustness.

### `sources/base-system/glibc/stdio-common/tst-popen3.c`
- **Purpose/role:** Bug 29016 regression: `popen` error code when default shell missing.
- **Key points:** Removes `_PATH_BSHELL`, expects `popen` returns `NULL` and `errno==ENOENT`.

### `sources/base-system/glibc/stdio-common/tst-printf-binary-main.c`
- **Purpose/role:** Exhaustive test of `%b/%B` binary conversions, flags, widths, precisions, length modifiers, positional args, and `PRIb*` macros.
- **Key points:** Uses macro-based narrow/wide abstraction; includes compiler-warning guards for older GCC; key risk zone is parser/formatter interactions with alternate form and zero/precision flags.

### `sources/base-system/glibc/stdio-common/tst-printf-binary.c`
- **Purpose/role:** Narrow-string instantiation of binary printf tests.
- **Key points:** Binds macros (`SNPRINTF`, `TEST_COMPARE_STRING`, `char`) then includes shared main file.

### `sources/base-system/glibc/stdio-common/tst-printf-bz18872.sh`
- **Purpose/role:** Code generator for a huge-argument `printf` test source (10k args).
- **Key points:** Emits C with optimization suppression for compile-time practicality; used to test positional-arg scalability/robustness.

### `sources/base-system/glibc/stdio-common/tst-printf-bz25691.c`
- **Purpose/role:** Memory leak regression for large-width string conversions (BZ#25691).
- **Key points:** Stresses `%ls` and `%s`/`swprintf` conversion paths with very large inputs and invalid multibyte sequence handling; checks return values and output blobs.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as-c.c`
- **Purpose/role:** Runs shared printf-format skeleton for `asprintf` and `%c`.
- **Key points:** Integration by including `tst-printf-format-as.h` and type-specific skeleton.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as-char.c`
- **Purpose/role:** `asprintf` signed-char conversion verification.
- **Key points:** Wrapper over shared skeleton.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as-double.c`
- **Purpose/role:** `asprintf` double conversion verification.
- **Key points:** Increases timeout (`DEFAULT_TIMEOUT * 32`) due expensive space.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as-int.c`
- **Purpose/role:** `asprintf` int conversion verification.
- **Key points:** Skeleton wrapper.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as-ldouble.c`
- **Purpose/role:** `asprintf` long-double conversion verification.
- **Key points:** Large timeout multiplier (`*128`) for high-cost cases.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as-llong.c`
- **Purpose/role:** `asprintf` long-long conversion verification.
- **Key points:** Skeleton wrapper.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as-long.c`
- **Purpose/role:** `asprintf` long conversion verification.
- **Key points:** Skeleton wrapper.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as-s.c`
- **Purpose/role:** `asprintf` `%s` conversion verification.
- **Key points:** Skeleton wrapper.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as-short.c`
- **Purpose/role:** `asprintf` short conversion verification.
- **Key points:** Skeleton wrapper.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as-uchar.c`
- **Purpose/role:** `asprintf` unsigned-char conversion verification.
- **Key points:** Skeleton wrapper.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as-uint.c`
- **Purpose/role:** `asprintf` unsigned-int conversion verification.
- **Key points:** Skeleton wrapper.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as-ullong.c`
- **Purpose/role:** `asprintf` unsigned-long-long conversion verification.
- **Key points:** Skeleton wrapper.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as-ulong.c`
- **Purpose/role:** `asprintf` unsigned-long conversion verification.
- **Key points:** Skeleton wrapper.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as-ushort.c`
- **Purpose/role:** `asprintf` unsigned-short conversion verification.
- **Key points:** Skeleton wrapper.

### `sources/base-system/glibc/stdio-common/tst-printf-format-as.h`
- **Purpose/role:** Backend adapter for format skeletons using `asprintf`.
- **Key points:** `printf_under_test(...)` allocates formatted string, writes via `fwrite`, frees buffer, returns count/error; defines default timeout multiplier. Risk focus: allocation/write failure paths.

### `sources/base-system/glibc/stdio-common/tst-printf-format-c.sh`
- **Purpose/role:** Shell harness to verify `%c` conversion outputs against AWK oracle.
- **Key points:** Runs selected `tst-printf-format-<xprintf>-c`, pipes to `tst-printf-format.awk`, reports first mismatch line.

### `sources/base-system/glibc/stdio-common/tst-printf-format-char.sh`
- **Purpose/role:** Harness for signed-char `%d/%i` conversion verification.
- **Key points:** Iterates formats, AWK-validated output, accumulates failure status.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d-c.c`
- **Purpose/role:** `dprintf` backend + `%c` skeleton.
- **Key points:** Includes `tst-printf-format-d.h` adapter.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d-char.c`
- **Purpose/role:** `dprintf` backend + signed-char skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d-double.c`
- **Purpose/role:** `dprintf` backend + double skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d-int.c`
- **Purpose/role:** `dprintf` backend + int skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d-ldouble.c`
- **Purpose/role:** `dprintf` backend + long-double skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d-llong.c`
- **Purpose/role:** `dprintf` backend + long-long skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d-long.c`
- **Purpose/role:** `dprintf` backend + long skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d-s.c`
- **Purpose/role:** `dprintf` backend + `%s` skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d-short.c`
- **Purpose/role:** `dprintf` backend + short skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d-uchar.c`
- **Purpose/role:** `dprintf` backend + unsigned-char skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d-uint.c`
- **Purpose/role:** `dprintf` backend + unsigned-int skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d-ullong.c`
- **Purpose/role:** `dprintf` backend + unsigned-long-long skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d-ulong.c`
- **Purpose/role:** `dprintf` backend + unsigned-long skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d-ushort.c`
- **Purpose/role:** `dprintf` backend + unsigned-short skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-d.h`
- **Purpose/role:** Backend adapter for format skeletons using `dprintf`.
- **Key points:** `printf_under_test` performs POSIX handle-switch dance (`fflush`/`lseek`/`dprintf`/`fseek`) to keep `stdout` stream state coherent; special-cases `ESPIPE`.

### `sources/base-system/glibc/stdio-common/tst-printf-format-double.sh`
- **Purpose/role:** Harness for double format verification with independent high-precision AWK oracle.
- **Key points:** Requires working `awk -M` (MPFR/GMP), dynamically disables unsupported conversions, compares test output via `tst-printf-format.awk`.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f-c.c`
- **Purpose/role:** `fprintf` backend + `%c` skeleton.
- **Key points:** Wrapper include pair.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f-char.c`
- **Purpose/role:** `fprintf` backend + signed-char skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f-double.c`
- **Purpose/role:** `fprintf` backend + double skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f-int.c`
- **Purpose/role:** `fprintf` backend + int skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f-ldouble.c`
- **Purpose/role:** `fprintf` backend + long-double skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f-llong.c`
- **Purpose/role:** `fprintf` backend + long-long skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f-long.c`
- **Purpose/role:** `fprintf` backend + long skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f-s.c`
- **Purpose/role:** `fprintf` backend + `%s` skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f-short.c`
- **Purpose/role:** `fprintf` backend + short skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f-uchar.c`
- **Purpose/role:** `fprintf` backend + unsigned-char skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f-uint.c`
- **Purpose/role:** `fprintf` backend + unsigned-int skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f-ullong.c`
- **Purpose/role:** `fprintf` backend + unsigned-long-long skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f-ulong.c`
- **Purpose/role:** `fprintf` backend + unsigned-long skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f-ushort.c`
- **Purpose/role:** `fprintf` backend + unsigned-short skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-f.h`
- **Purpose/role:** Backend adapter for format skeletons using `fprintf(stdout, ...)`.
- **Key points:** Minimal `printf_under_test` wrapper; centralizes error reporting behavior across skeleton tests.

### `sources/base-system/glibc/stdio-common/tst-printf-format-int.sh`
- **Purpose/role:** Harness for int `%d/%i` conversion validation.
- **Key points:** Probes AWK capability (with/without `-M`) for range support, then runs AWK oracle comparison.

### `sources/base-system/glibc/stdio-common/tst-printf-format-ldouble.sh`
- **Purpose/role:** Harness for long-double conversion validation against high-precision AWK.
- **Key points:** Requires MPFR-enabled AWK; pre-checks numeric range and conversion support before verifying outputs.

### `sources/base-system/glibc/stdio-common/tst-printf-format-llong.sh`
- **Purpose/role:** Harness for long-long `%d/%i` conversion tests.
- **Key points:** AWK range probe (`9223372036854775807`), then per-format verification pipeline.

### `sources/base-system/glibc/stdio-common/tst-printf-format-long.sh`
- **Purpose/role:** Harness for long `%d/%i` conversion tests.
- **Key points:** Same structure as llong harness with AWK capability checks and oracle comparison.

### `sources/base-system/glibc/stdio-common/tst-printf-format-p-c.c`
- **Purpose/role:** `printf` backend + `%c` skeleton.
- **Key points:** Wrapper over `tst-printf-format-p.h` and shared skeleton.

### `sources/base-system/glibc/stdio-common/tst-printf-format-p-char.c`
- **Purpose/role:** `printf` backend + signed-char skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-p-double.c`
- **Purpose/role:** `printf` backend + double skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-p-int.c`
- **Purpose/role:** `printf` backend + int skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-p-ldouble.c`
- **Purpose/role:** `printf` backend + long-double skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-p-llong.c`
- **Purpose/role:** `printf` backend + long-long skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-p-long.c`
- **Purpose/role:** `printf` backend + long skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-p-s.c`
- **Purpose/role:** `printf` backend + `%s` skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-p-short.c`
- **Purpose/role:** `printf` backend + short skeleton.
- **Key points:** Wrapper only.

### `sources/base-system/glibc/stdio-common/tst-printf-format-p-uchar.c`
- **Purpose/role:** `printf` backend + unsigned-char skeleton.
- **Key points:** Wrapper only.

---

### Cross-cut Study Notes (for this whole work item)
- The set is heavily regression-driven: many files directly map to bugs (`BZ` numbers in comments), so bug IDs are useful anchors when tracing intent.
- There is a common architecture pattern: thin per-backend wrappers (`as/d/f/p`) + shared conversion skeletons + AWK oracle scripts; understanding one skeleton/harness pair unlocks many files.
- Main risk clusters are stream-state transitions (`ferror/feof`, orientation, append positioning), error propagation (`errno` correctness), and synchronization/cancellation behavior under `freopen` and pipe/FUSE edge cases.

