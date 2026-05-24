# Research: sources/base-system/glibc/libio/bug-wgenops-bz33998.c

Source group: `group-002355-b3fa3d463257`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/libio/Depend`
- Purpose: Declares subdir-level build dependency.
- Important symbols/configuration: Single token `localedata`.
- Dependencies: glibc locale generation/build artifacts.
- Integration role: Ensures `libio` targets wait for locale data where required.
- Risks: If dependency is dropped, locale-sensitive tests can run with missing locales.
- Study notes: Cross-check with `Makefile` locale-gated test rules.

### `sources/base-system/glibc/libio/Makefile`
- Purpose: Build/test manifest for `libio` (stdio core).
- Important symbols/configuration: `routines`, `tests`, `tests-static`, `shared-only-routines`, `_FORTIFY_SOURCE` exclusions, per-file `-fexceptions`, conditional `build-shared`/`libc-reentrant`/`run-built-tests`.
- Dependencies: `../Makeconfig`, `../Rules`, `../gen-locales.mk`, shared thread library, malloc debug preload, Perl for mtrace checks.
- Integration role: Central wiring of exported code, compat code paths, locale-dependent tests, memory-trace postprocessing.
- Risks: High complexity in conditionals can silently skip coverage; symbol/test drift if routine lists and `Versions` diverge.
- Study notes: Track which tests are skipped in static/non-Perl/non-shared builds; validate `routines_no_fortify` rationale.

### `sources/base-system/glibc/libio/Versions`
- Purpose: ELF symbol version script for `libio`-related libc exports.
- Important symbols/configuration: Version blocks `GLIBC_2.0`..`GLIBC_2.22` plus `GLIBC_PRIVATE`; includes `_IO_*`, stdio API, wide I/O, `fmemopen` version bump.
- Dependencies: Linker versioning, compat sources (`old*` files), ABI history.
- Integration role: Preserves backward ABI while allowing internal implementation evolution.
- Risks: Wrong version assignment breaks old binaries; `GLIBC_PRIVATE` misuse can leak unsupported contracts.
- Study notes: Correlate each versioned symbol with `versioned_symbol/compat_symbol` use in C sources.

### `sources/base-system/glibc/libio/__fbufsize.c`
- Purpose: Implements `__fbufsize` (`stdio_ext`) buffer-size introspection.
- Important symbols/configuration: Uses `fp->_mode` to choose byte vs wide buffer fields.
- Dependencies: Internal `FILE` layout via `<stdio_ext.h>`.
- Integration role: GNU extension for tooling/debug/perf-aware apps.
- Risks: Direct struct access is glibc-internal ABI-sensitive; undefined for foreign libc `FILE`.
- Study notes: Compare behavior for unbuffered streams and pre-orientation state.

### `sources/base-system/glibc/libio/__flbf.c`
- Purpose: Implements `__flbf` to detect line-buffered streams.
- Important symbols/configuration: Checks `_IO_LINE_BUF` flag.
- Dependencies: `<stdio_ext.h>` and internal `_flags`.
- Integration role: GNU stdio extension used by diagnostics/tuning code.
- Risks: Flag semantics are glibc-specific; not portable.
- Study notes: Verify interaction with `setvbuf` and TTY auto-line-buffering (`filedoalloc.c`).

### `sources/base-system/glibc/libio/__fpending.c`
- Purpose: Returns pending output bytes/units in stream buffer.
- Important symbols/configuration: Wide vs byte branch based on `_mode`.
- Dependencies: `<stdio_ext.h>`, internal write pointers.
- Integration role: Supports instrumentation before flush.
- Risks: Value semantics differ for wide orientation (code units vs bytes).
- Study notes: Pair with `fflush` behavior in `iofflush.c`.

### `sources/base-system/glibc/libio/__fpurge.c`
- Purpose: Discards buffered input/output for a stream.
- Important symbols/configuration: Handles backup buffers (`_IO_in_backup`, `_IO_free_*backup_area`) and resets read/write pointers.
- Dependencies: `<stdio_ext.h>`, `libioP.h`.
- Integration role: GNU extension for force-resetting buffered state.
- Risks: Can surprise callers expecting pending output persistence; stream orientation paths differ.
- Study notes: Trace with ungetc/ungetwc regression tests.

### `sources/base-system/glibc/libio/__freadable.c`
- Purpose: Reports whether stream allows reads.
- Important symbols/configuration: `_IO_NO_READS` flag test.
- Dependencies: `<stdio_ext.h>`.
- Integration role: Lightweight capability query API.
- Risks: Capability flags may not reflect transient state errors.
- Study notes: Contrast with `__freading` (mode/stateful reading).

### `sources/base-system/glibc/libio/__freading.c`
- Purpose: Reports whether stream is in/compatible with reading state.
- Important symbols/configuration: Checks `_IO_NO_WRITES`, `_IO_CURRENTLY_PUTTING`, `_IO_NO_READS`, and `_IO_read_base`.
- Dependencies: `<stdio_ext.h>`.
- Integration role: More stateful than `__freadable`; useful in mixed I/O logic.
- Risks: Internal state interpretation is non-portable and subtle.
- Study notes: Map to `_IO_switch_to_get_mode` logic in `genops.c`.

### `sources/base-system/glibc/libio/__fsetlocking.c`
- Purpose: Controls/query per-stream locking discipline (`stdio_ext`).
- Important symbols/configuration: `FSETLOCKING_QUERY/BYCALLER/INTERNAL`, `_IO_USER_LOCK`.
- Dependencies: `<stdio_ext.h>`, internal flags.
- Integration role: Lets callers opt into external synchronization for performance/control.
- Risks: Misuse can create data races and UB in multithreaded code.
- Study notes: Read alongside `_IO_need_lock` call sites in wrappers.

### `sources/base-system/glibc/libio/__fwritable.c`
- Purpose: Reports whether stream allows writes.
- Important symbols/configuration: `_IO_NO_WRITES` flag test.
- Dependencies: `<stdio_ext.h>`.
- Integration role: GNU capability query.
- Risks: Does not guarantee successful write (state/error may still fail).
- Study notes: Contrast with `__fwriting`.

### `sources/base-system/glibc/libio/__fwriting.c`
- Purpose: Reports whether stream is in/compatible with writing state.
- Important symbols/configuration: `_IO_NO_READS | _IO_CURRENTLY_PUTTING`.
- Dependencies: `<stdio_ext.h>`.
- Integration role: Stream-state introspection helper.
- Risks: Ambiguous interpretation for update streams.
- Study notes: Pair with mode-switch paths in `fileops.c` and `genops.c`.

### `sources/base-system/glibc/libio/bug-fmemopen.c`
- Purpose: Regression test for BZ 34006 (`fmemopen` append/seek/write behavior).
- Important symbols/configuration: `xfmemopen`, `setbuf(NULL)`, seek to offset 3 then write.
- Dependencies: glibc support harness (`support/xstdio.h`, `support/check.h`).
- Integration role: Protects POSIX-like `fmemopen` semantics.
- Risks: Depends on exact NUL/append semantics; fragile if spec interpretation changes.
- Study notes: Compare expected buffer `"1XXX"` with `fmemopen_write` implementation.

### `sources/base-system/glibc/libio/bug-fopena+.c`
- Purpose: Regression for reading immediately after `"a+"` open/fdopen.
- Important symbols/configuration: `fopen(...,"a+")`, `fdopen(...,"a+")`, checks first line.
- Dependencies: test-skeleton temp-file helpers, POSIX fd APIs.
- Integration role: Guards append-update positioning semantics.
- Risks: Uses `"rw"` elsewhere in suite style; portability to strict libc implementations differs.
- Study notes: Connect with `_IO_file_fopen` append handling and `_IO_IS_APPENDING`.

### `sources/base-system/glibc/libio/bug-fseek.c`
- Purpose: Verifies `fseek` before file start fails with `EINVAL`.
- Important symbols/configuration: negative `SEEK_CUR` after reads in `"r"` and `"r+"`.
- Dependencies: `support/xstdio.h`, `test-skeleton`.
- Integration role: Regression for seek bounds/error reporting.
- Risks: Device/filesystem-specific oddities may affect errno in non-regular files (not here).
- Study notes: Compare with `_IO_new_file_seekoff` negative-offset checks.

### `sources/base-system/glibc/libio/bug-ftell.c`
- Purpose: Checks wide-character `ftello` position progression under UTF-8 locale.
- Important symbols/configuration: locale `de_DE.UTF-8`, `fputws/fgetwc/ftello`.
- Dependencies: locale data generation, wide I/O.
- Integration role: Ensures logical character-position accounting for wide streams.
- Risks: Locale availability required; test gated by locale generation.
- Study notes: Link to `do_ftell` and backup adjustments in `fileops.c`.

### `sources/base-system/glibc/libio/bug-memstream1.c`
- Purpose: Regression for sparse seek/write behavior in `open_memstream`.
- Important symbols/configuration: seek to 32768, zero-fill expectations, two write-order scenarios.
- Dependencies: `open_memstream`, `ftello64`, stdio.
- Integration role: Validates hole-filling and logical size handling.
- Risks: Large-offset assumptions can hide allocator-specific behavior.
- Study notes: Compare to parallel wide test `bug-wmemstream1.c`.

### `sources/base-system/glibc/libio/bug-mmap-fflush.c`
- Purpose: Regression for `fflush` synchronization when file content changes externally.
- Important symbols/configuration: `xsystem` appends, seek/ftell/fflush/read sequence.
- Dependencies: shell `echo`, temp-file setup.
- Integration role: Guards consistency between stream buffer and underlying file after external writes.
- Risks: Shell command dependence and environment differences.
- Study notes: Map to `_IO_new_file_sync` and mmap underflow paths.

### `sources/base-system/glibc/libio/bug-rewind.c`
- Purpose: Tests `rewind` correctness for wide formatted scanning sequences.
- Important symbols/configuration: `fwprintf`, two `fwscanf` calls with `%n`.
- Dependencies: test-skeleton, wide stdio.
- Integration role: Regression for state reset between wide reads.
- Risks: Uses narrow `char` vars with wide scans (`%c`) but compares ASCII-compatible data.
- Study notes: Relevant to `_IO_switch_to_get_mode` and state cleanup on rewind.

### `sources/base-system/glibc/libio/bug-rewind2.c`
- Purpose: Another `rewind`/`ftell` wide-stream state test.
- Important symbols/configuration: writes `L"abcd"`, checks positions 4→1→0 around scans/rewinds.
- Dependencies: wide stdio, test-skeleton.
- Integration role: Confirms offset tracking across wide read/write transitions.
- Risks: Relies on single-byte-like wchar encoding behavior for test data.
- Study notes: Cross-check `ftell` and `_IO_seekoff_unlocked` behavior.

### `sources/base-system/glibc/libio/bug-ungetc.c`
- Purpose: Regression for `ungetc` + `ftell` interaction.
- Important symbols/configuration: read 3 bytes, push back `'4'`, fread 4 bytes, expect position delta 3.
- Dependencies: temp file helpers, stdio.
- Integration role: Protects backup-buffer offset accounting.
- Risks: Opens with `"rw"` (nonstandard mode string) but glibc test context may tolerate; portability low.
- Study notes: Inspect backup adjustment in `ftell/ftello` implementations.

### `sources/base-system/glibc/libio/bug-ungetc2.c`
- Purpose: Tests read/ungetc/write/rewind transitions without stale EOF/error flags.
- Important symbols/configuration: helper `check()` verifies `feof/ferror/ftello`.
- Dependencies: tmpfile API.
- Integration role: Ensures consistent status flags and offset updates in update streams.
- Risks: Behavior at transition edges can differ across libc; regression-sensitive.
- Study notes: Relate to `_IO_default_pbackfail` and mode switching.

### `sources/base-system/glibc/libio/bug-ungetc3.c`
- Purpose: Multi-mode regression for `ungetc` + `ftell` with/without prior `ftell` calls.
- Important symbols/configuration: modes 0..2 alter when `ftell` is invoked.
- Dependencies: temp file helpers.
- Integration role: Detects sequencing-dependent bugs in cached-offset logic.
- Risks: Caching interactions are subtle and may regress with optimization changes.
- Study notes: Compare with `_offset` validity rules in `fileops.c`.

### `sources/base-system/glibc/libio/bug-ungetc4.c`
- Purpose: Tests `ungetc` interaction with `fgetpos/fsetpos`.
- Important symbols/configuration: 5 modes vary seek/ungetc/getc sequences around saved position.
- Dependencies: temp file helpers, `fpos_t`.
- Integration role: Validates position restoration despite pushback activity.
- Risks: Complex scenario matrix can hide path-specific edge failures.
- Study notes: Tie to `_IO_unsave_markers`, backup area switching.

### `sources/base-system/glibc/libio/bug-ungetwc1.c`
- Purpose: Verifies `ungetwc` clears EOF flag after end-of-file.
- Important symbols/configuration: reads to EOF, calls `ungetwc(L'A')`, checks `feof` cleared.
- Dependencies: locale setup, temp files.
- Integration role: Wide-char equivalent of ungetc EOF semantics.
- Risks: Locale-dependent wide conversion path.
- Study notes: Compare with `_IO_sputbackwc`/wide backup paths in wide ops files.

### `sources/base-system/glibc/libio/bug-ungetwc2.c`
- Purpose: Regression for `ungetwc`/`getwc` behavior in UTF-8 locale with non-ASCII.
- Important symbols/configuration: locale `de_DE.UTF-8`, includes `Ä` (`0x00C4`) in file data.
- Dependencies: locale data and wide I/O conversion.
- Integration role: Guards multibyte/wide state correctness on pushback and re-read.
- Risks: Fails when locale missing; output-only checks (not strict assertions) weaker.
- Study notes: Read with codecvt state save/restore code in `iofgetpos*`/`iofsetpos*`.

### `sources/base-system/glibc/libio/bug-wfflush.c`
- Purpose: Wide-stream regression for `fflush` after wide read/write transitions.
- Important symbols/configuration: `fwscanf`, `rewind`, `fputws`, `fflush`.
- Dependencies: temp file helper.
- Integration role: Ensures sync path handles wide orientation cleanly.
- Risks: Assumes simple ASCII-wide mappings.
- Study notes: Cross-reference `_IO_new_file_sync` and wide vtable usage.

### `sources/base-system/glibc/libio/bug-wgenops-bz33998.c`
- Purpose: Regression for BZ33998 (`ungetwc` must not mutate byte-stream read pointer improperly).
- Important symbols/configuration: captures `fp->_IO_read_ptr` before/after `ungetwc(L'\0')`.
- Dependencies: support helpers, direct `FILE` internals.
- Integration role: Protects byte/wide stream boundary logic.
- Risks: Highly internal-structure-dependent test.
- Study notes: Investigate `wgenops`/pbackfail branching mentioned in comments.

### `sources/base-system/glibc/libio/bug-wmemstream1.c`
- Purpose: Wide `open_wmemstream` counterpart to sparse seek/write regression.
- Important symbols/configuration: `fseek` to 32768, zero-fill and `wmemcmp` checks, two scenarios.
- Dependencies: wide stdio memory streams.
- Integration role: Validates wide memstream positioning/content semantics.
- Risks: Large allocation and wchar-width assumptions.
- Study notes: Compare with `bug-memstream1.c` for symmetry.

### `sources/base-system/glibc/libio/bug-wsetpos.c`
- Purpose: Tests `fsetpos` correctness on wide stream.
- Important symbols/configuration: `fgetwc`, save pos after `'2'`, rewind/read, restore pos, expect `'3'`.
- Dependencies: temp file helpers, wide stdio.
- Integration role: Guards wide position state restoration.
- Risks: Uses `assert` for early checks; abrupt abort on mismatch.
- Study notes: Inspect `iofsetpos*` handling of codecvt state.

### `sources/base-system/glibc/libio/clearerr.c`
- Purpose: Thread-safe `clearerr` wrapper.
- Important symbols/configuration: `CHECK_FILE`, `_IO_flockfile/_IO_funlockfile`, `_IO_clearerr`.
- Dependencies: `libioP.h`, stdio internals.
- Integration role: Public API veneer over core macro/primitive.
- Risks: Locking overhead; unlocked alias behavior depends on `_IO_MTSAFE_IO`.
- Study notes: Compare with `clearerr_u.c`.

### `sources/base-system/glibc/libio/clearerr_u.c`
- Purpose: Unlocked `clearerr_unlocked`.
- Important symbols/configuration: direct `_IO_clearerr` without lock.
- Dependencies: `libioP.h`.
- Integration role: low-overhead API when caller synchronizes.
- Risks: Data races if used concurrently.
- Study notes: Examine how `__fsetlocking(BYCALLER)` interacts.

### `sources/base-system/glibc/libio/fcloseall.c`
- Purpose: Implements GNU `fcloseall`.
- Important symbols/configuration: `__fcloseall` calls `_IO_cleanup`.
- Dependencies: global file list machinery from `genops.c`.
- Integration role: Bulk stream close/flush endpoint.
- Risks: Global side effects on all streams; ordering with other cleanup hooks matters.
- Study notes: `_IO_cleanup` also unbuffers streams, not just close semantics.

### `sources/base-system/glibc/libio/feof.c`
- Purpose: Thread-aware `feof` frontend.
- Important symbols/configuration: `_IO_feof`, `_IO_need_lock`, weak aliases.
- Dependencies: `libioP.h`.
- Integration role: Public EOF-flag query API.
- Risks: Flag-based query only; does not trigger reads.
- Study notes: Check unlocked counterpart symbol export in `feof_u.c`.

### `sources/base-system/glibc/libio/feof_u.c`
- Purpose: Defines `__feof_unlocked`/`feof_unlocked`.
- Important symbols/configuration: `static_weak_alias`, `libc_hidden_weak`.
- Dependencies: `libioP.h`.
- Integration role: unlocked EOF query symbol plumbing.
- Risks: Internal/hidden alias complexity can affect link visibility.
- Study notes: Compare alias style with `ferror_u.c` and `getc_u.c`.

### `sources/base-system/glibc/libio/ferror.c`
- Purpose: Thread-aware `ferror`.
- Important symbols/configuration: `_IO_ferror`, lock path, weak aliases.
- Dependencies: `libioP.h`.
- Integration role: Public stream error-flag query.
- Risks: Same flag-only semantics caveat as `feof`.
- Study notes: Pair with error-flag manipulations in read/write wrappers.

### `sources/base-system/glibc/libio/ferror_u.c`
- Purpose: Unlocked `ferror_unlocked` implementation.
- Important symbols/configuration: `__ferror_unlocked` aliasing.
- Dependencies: `libioP.h`.
- Integration role: low-overhead error flag query.
- Risks: Caller synchronization required.
- Study notes: Consistency with hidden symbol setup in other `_u` files.

### `sources/base-system/glibc/libio/filedoalloc.c`
- Purpose: Default buffer allocator for file streams.
- Important symbols/configuration: chooses `BUFSIZ` or `st_blksize`; sets `_IO_LINE_BUF` for tty.
- Dependencies: stat/isatty, `device-nrs.h`, `_IO_setb`.
- Integration role: Core buffering policy entrypoint used by `_IO_doallocbuf`.
- Risks: tty detection and block-size heuristics can impact performance/latency.
- Study notes: Compare line-buffer defaulting with flush-all-linebuffered behavior.

### `sources/base-system/glibc/libio/fileno.c`
- Purpose: Implements `fileno`/`fileno_unlocked`.
- Important symbols/configuration: validates `_IO_IS_FILEBUF` and fd >= 0, sets `EBADF`.
- Dependencies: `libioP.h`.
- Integration role: exposes underlying fd for file-backed streams.
- Risks: Not valid for cookie/memory streams (`_fileno` negative sentinel).
- Study notes: See `_IO_cookie_init` setting `_fileno = -2`.

### `sources/base-system/glibc/libio/fileops.c`
- Purpose: Main file-backed stream engine (open/close/read/write/seek/sync/mmap paths).
- Important symbols/configuration: `_IO_new_file_*` family, mode parsing incl `m/c/e/x/+`, append semantics, offset cache (`_offset`), mmap jump-table switching, `do_ftell`.
- Dependencies: `libioP.h`, syscalls, mmap, gconv/wcsmbs for `,ccs=`, shlib compat/versioning.
- Integration role: Core implementation behind most stdio file operations and compatibility symbols.
- Risks: Extremely stateful pointer/offset invariants; race-sensitive active-handle logic; mmap fallback complexity.
- Study notes: Focus on `_IO_new_file_seekoff`, `_IO_file_close_maybe_unlink`, and `decide_maybe_mmap` for bug triage.

### `sources/base-system/glibc/libio/fmemopen.c`
- Purpose: POSIX-conforming `fmemopen` (new behavior symbol at `GLIBC_2.22`).
- Important symbols/configuration: cookie struct (`buffer/size/pos/maxpos/append`), read/write/seek/close callbacks, null-termination handling.
- Dependencies: `_IO_fopencookie`, libc memory allocation, `libioP.h`.
- Integration role: in-memory FILE stream implementation with versioned ABI.
- Risks: Edge cases around append, zero-length writes, and ENOSPC/null-byte rules are subtle.
- Study notes: Compare with old behavior in `oldfmemopen.c` (referenced in header comment).

### `sources/base-system/glibc/libio/fputc.c`
- Purpose: Locked `fputc`.
- Important symbols/configuration: `_IO_need_lock`, `_IO_putc_unlocked`.
- Dependencies: `libioP.h`.
- Integration role: single-byte output API wrapper.
- Risks: Lock elision correctness depends on `_IO_FLAGS2_NEED_LOCK`.
- Study notes: Compare to unlocked variant and wide variant.

### `sources/base-system/glibc/libio/fputc_u.c`
- Purpose: `fputc_unlocked`.
- Important symbols/configuration: direct `_IO_putc_unlocked`.
- Dependencies: `libioP.h`.
- Integration role: non-locking fast path for byte output.
- Risks: concurrent use races.
- Study notes: check hidden definition/export behavior.

### `sources/base-system/glibc/libio/fputwc.c`
- Purpose: Locked `fputwc` for wide output.
- Important symbols/configuration: enforces wide orientation via `_IO_fwide(fp,1)`.
- Dependencies: `libioP.h`, `<wchar.h>`.
- Integration role: wide-character output API wrapper.
- Risks: fails with `WEOF` on byte-oriented stream.
- Study notes: Pair with `iofwide.c` orientation logic.

### `sources/base-system/glibc/libio/fputwc_u.c`
- Purpose: Unlocked `fputwc_unlocked`.
- Important symbols/configuration: orientation check + `_IO_putwc_unlocked`.
- Dependencies: `libioP.h`.
- Integration role: wide output fast path.
- Risks: race + orientation transitions if mixed-threaded.
- Study notes: compare with `fputws_unlocked` bulk behavior.

### `sources/base-system/glibc/libio/freopen.c`
- Purpose: Reopens an existing stream with possible fd preservation/dup.
- Important symbols/configuration: `_IO_FLAGS2_NOCLOSE`, old/new libio compat branch, `__dup3` restoration to original fd.
- Dependencies: `libioP.h`, `fd_to_filename`, shlib compat.
- Integration role: critical stream retargeting path for stdio.
- Risks: lock ordering and partially closed stream safety are tricky; failure path must prevent later flush races.
- Study notes: Compare 32-bit open behavior against `freopen64.c`.

### `sources/base-system/glibc/libio/freopen64.c`
- Purpose: LFS `freopen64` variant.
- Important symbols/configuration: same flow as `freopen` but passes `is32not64=0` to `_IO_file_fopen`.
- Dependencies: `libioP.h`, `fd_to_filename`.
- Integration role: large-file-aware stream reopen entrypoint.
- Risks: same concurrency/failure hazards as `freopen`.
- Study notes: ensure symbol/version parity with `freopen`.

### `sources/base-system/glibc/libio/fseek.c`
- Purpose: Locked `fseek` wrapper.
- Important symbols/configuration: calls `_IO_fseek`.
- Dependencies: `libioP.h`.
- Integration role: standard API bridge into seek engine.
- Risks: relies on deep state machine correctness in `fileops.c`.
- Study notes: link failures to `bug-fseek.c`.

### `sources/base-system/glibc/libio/fseeko.c`
- Purpose: `fseeko` (`off_t`) wrapper plus alias plumbing.
- Important symbols/configuration: `__fseeko`, weak aliases for `fseeko/fseeko64` when off_t==off64_t.
- Dependencies: `libioP.h`.
- Integration role: POSIX large-offset API with ABI alias handling.
- Risks: type-size alias path must stay consistent across architectures.
- Study notes: compare with standalone `fseeko64.c` branch.

### `sources/base-system/glibc/libio/fseeko64.c`
- Purpose: `__fseeko64` when off_t != off64_t.
- Important symbols/configuration: guarded by `#ifndef __OFF_T_MATCHES_OFF64_T`.
- Dependencies: `libioP.h`.
- Integration role: explicit 64-bit seek API.
- Risks: dual-path maintenance with `fseeko.c`.
- Study notes: verify tests exercise both compile-time branches in CI matrix.

### `sources/base-system/glibc/libio/ftello.c`
- Purpose: `ftello` (`off_t`) implementation.
- Important symbols/configuration: `_IO_seekoff_unlocked(...,mode=0)` and backup adjustment; overflow check to `off_t`.
- Dependencies: `libioP.h`, errno handling.
- Integration role: position query with robust error translation (`EIO`, `EOVERFLOW`).
- Risks: backup-buffer adjustments easy to regress.
- Study notes: compare with `ioftell.c` and `do_ftell` comments in `fileops.c`.

### `sources/base-system/glibc/libio/ftello64.c`
- Purpose: `ftello64` when needed.
- Important symbols/configuration: same as `ftello` minus narrowing overflow check.
- Dependencies: `libioP.h`.
- Integration role: explicit 64-bit file position query.
- Risks: branch parity with `ftello.c`.
- Study notes: tie to `bug-ftell.c`.

### `sources/base-system/glibc/libio/fwide.c`
- Purpose: Public `fwide` wrapper.
- Important symbols/configuration: normalizes mode to -1/0/1; only locks when orientation change needed.
- Dependencies: `libioP.h`.
- Integration role: stream orientation control API.
- Risks: race if callers inspect orientation without external sync in unusual patterns.
- Study notes: deeper conversion setup is in `iofwide.c`.

### `sources/base-system/glibc/libio/fwprintf.c`
- Purpose: Variadic `fwprintf` frontend.
- Important symbols/configuration: delegates to `__vfwprintf_internal`; `ldbl_weak_alias`.
- Dependencies: stdarg, libio internals.
- Integration role: wide formatted output API entrypoint.
- Risks: formatting engine behavior lives elsewhere; aliasing affects long-double ABI variants.
- Study notes: follow into `vfwprintf` internals for parsing/locale behavior.

### `sources/base-system/glibc/libio/fwscanf.c`
- Purpose: Variadic `fwscanf` frontend (deprecated scanf variant mode enabled).
- Important symbols/configuration: sets `__GLIBC_USE_DEPRECATED_SCANF=1`; calls `__vfwscanf`.
- Dependencies: stdarg, feature toggles.
- Integration role: preserves legacy scanf behavior ABI.
- Risks: deprecated scanf semantics can differ from modern expectations.
- Study notes: track deprecation path and compatibility rationale.

### `sources/base-system/glibc/libio/genops.c`
- Purpose: Generic stream operations and global stream-list management.
- Important symbols/configuration: `_IO_link_in/_IO_un_link`, mode switching, backup buffers, default read/write/seek stubs, `_IO_flush_all`, `_IO_cleanup`, lock enabling.
- Dependencies: `libioP.h`, malloc/free, threading lock primitives.
- Integration role: shared infrastructure underpinning all concrete vtables (file, cookie, string, wide).
- Risks: global list locking and cleanup ordering are high-risk for deadlocks/races; backup buffer logic is pointer-sensitive.
- Study notes: key for understanding flush/close semantics and why many wrappers set `_IO_FLAGS2_NOCLOSE`.

### `sources/base-system/glibc/libio/getc.c`
- Purpose: Locked `getc`/`fgetc` implementation.
- Important symbols/configuration: `_IO_getc`, aliases for `getc` and `fgetc`.
- Dependencies: `libioP.h`.
- Integration role: canonical byte-input API wrapper.
- Risks: lock strategy dependent on `_IO_need_lock`.
- Study notes: compare unlocked alias behavior in `getc_u.c`.

### `sources/base-system/glibc/libio/getc_u.c`
- Purpose: `getc_unlocked` / `fgetc_unlocked`.
- Important symbols/configuration: `__getc_unlocked` and weak aliases.
- Dependencies: `libioP.h`.
- Integration role: non-locking byte input.
- Risks: data races in multithread usage.
- Study notes: inspect hidden symbol consumption by internal callers.

### `sources/base-system/glibc/libio/getchar.c`
- Purpose: Locked `getchar`.
- Important symbols/configuration: reads from `stdin` via `_IO_getc_unlocked`.
- Dependencies: `libioP.h`.
- Integration role: convenience API over `stdin`.
- Risks: implicit global stream use can deadlock if user mismanages locks.
- Study notes: pair with `_IO_flush_all_linebuffered` stdin/stdout interactions.

### `sources/base-system/glibc/libio/getchar_u.c`
- Purpose: `getchar_unlocked`.
- Important symbols/configuration: direct `_IO_getc_unlocked(stdin)`.
- Dependencies: `libioP.h`.
- Integration role: fast stdin read helper.
- Risks: unsynchronized concurrent stdin access.
- Study notes: no `CHECK_FILE` since `stdin` assumed valid.

### `sources/base-system/glibc/libio/getwc.c`
- Purpose: Locked wide-character `getwc`/`fgetwc`.
- Important symbols/configuration: `_IO_getwc` wrapper and aliases.
- Dependencies: `libioP.h`.
- Integration role: wide input frontend.
- Risks: orientation and conversion failures propagate as `WEOF`.
- Study notes: compare to byte `getc` path differences.

### `sources/base-system/glibc/libio/getwc_u.c`
- Purpose: Unlocked wide `getwc_unlocked`/`fgetwc_unlocked`.
- Important symbols/configuration: `__getwc_unlocked`.
- Dependencies: `libioP.h`.
- Integration role: non-locking wide input path.
- Risks: races + conversion state corruption if concurrent.
- Study notes: relevant to locale-dependent codec state in stream.

### `sources/base-system/glibc/libio/getwchar.c`
- Purpose: Locked `getwchar` from `stdin`.
- Important symbols/configuration: `_IO_getwc_unlocked(stdin)` inside lock.
- Dependencies: `libioP.h`.
- Integration role: convenience wide input API.
- Risks: same stdin-global caveats as `getchar`.
- Study notes: check with locale orientation defaults.

### `sources/base-system/glibc/libio/getwchar_u.c`
- Purpose: `getwchar_unlocked`.
- Important symbols/configuration: direct wide read from `stdin`.
- Dependencies: `libioP.h`.
- Integration role: fast wide stdin read.
- Risks: no synchronization.
- Study notes: interacts with stream orientation initialization.

### `sources/base-system/glibc/libio/iofclose.c`
- Purpose: Main `fclose` implementation (`_IO_new_fclose`) with compat handling.
- Important symbols/configuration: closes filebuf, unlinks after unlock, frees codecvt steps for wide streams, versioned symbols.
- Dependencies: `libioP.h`, gconv internals, shlib compat.
- Integration role: authoritative stream finalization path.
- Risks: lock ordering/list unlink correctness critical; conversion-step release must match orientation.
- Study notes: compare with `freopen`/`_IO_FLAGS2_NOCLOSE` interactions.

### `sources/base-system/glibc/libio/iofdopen.c`
- Purpose: Implements `fdopen` for existing file descriptors.
- Important symbols/configuration: mode parser (`r/w/a/+m`), validates access mode via `fcntl(F_GETFL)`, may set `O_APPEND`, initializes locked_FILE.
- Dependencies: `libioP.h`, fcntl, malloc, shlib compat.
- Integration role: bridges raw fd into libio stream object.
- Risks: append-mode offset and O_APPEND synchronization subtle; mmap option only for read paths.
- Study notes: correlate with append tests (`bug-fopena+`).

### `sources/base-system/glibc/libio/iofflush.c`
- Purpose: `fflush` implementation.
- Important symbols/configuration: `fp==NULL` triggers `_IO_flush_all`; otherwise `_IO_SYNC(fp)` under lock.
- Dependencies: `libioP.h`.
- Integration role: flush API and global flush semantics.
- Risks: global flush touches all linked streams; skip logic relies on `_IO_FLAGS2_NOCLOSE`.
- Study notes: see `_IO_flush_all` in `genops.c`.

### `sources/base-system/glibc/libio/iofflush_u.c`
- Purpose: `__fflush_unlocked`/`fflush_unlocked`.
- Important symbols/configuration: same semantics without per-stream lock.
- Dependencies: `libioP.h`.
- Integration role: unlocked flush API.
- Risks: concurrent misuse risks.
- Study notes: special-case `fp==NULL` still global and lock-managed internally.

### `sources/base-system/glibc/libio/iofgetpos.c`
- Purpose: `fgetpos` (`__fpos_t`) implementation with ABI aliasing.
- Important symbols/configuration: saves logical offset and possibly multibyte conversion state.
- Dependencies: `libioP.h`, `__libio_codecvt_encoding`.
- Integration role: stateful position snapshots for byte/wide streams.
- Risks: overflow when narrowing to `__fpos_t.__pos`; codec state only for stateful encodings.
- Study notes: pair with restore path in `iofsetpos.c`.

### `sources/base-system/glibc/libio/iofgetpos64.c`
- Purpose: `fgetpos64` variant when needed.
- Important symbols/configuration: same logic, 64-bit position storage.
- Dependencies: `libioP.h`.
- Integration role: large-file position snapshot API.
- Risks: branch parity maintenance with non-64 variant.
- Study notes: check version tags `GLIBC_2.2`.

### `sources/base-system/glibc/libio/iofgets.c`
- Purpose: Locked `fgets`.
- Important symbols/configuration: handles `n<=0`, `n==1`, temporary clearing of `_IO_ERR_SEEN`, `_IO_getline`.
- Dependencies: `libioP.h`.
- Integration role: line input API with EAGAIN nuance handling.
- Risks: nonblocking semantics are subtle; restores old error flag may mask timing-specific states.
- Study notes: compare unlocked twin for exact parity.

### `sources/base-system/glibc/libio/iofgets_u.c`
- Purpose: `__fgets_unlocked`/`fgets_unlocked`.
- Important symbols/configuration: same logic without lock.
- Dependencies: `libioP.h`.
- Integration role: unlocked line input.
- Risks: race conditions; still mutates error flags.
- Study notes: test with nonblocking fds for edge behavior.

### `sources/base-system/glibc/libio/iofgetws.c`
- Purpose: Locked wide `fgetws`.
- Important symbols/configuration: `n` edge handling, `_IO_getwline`, temporary error-flag handling.
- Dependencies: `libioP.h`, wchar.
- Integration role: wide line input API.
- Risks: conversion/state errors plus nonblocking behavior complexity.
- Study notes: compare return condition using `_IO_ferror_unlocked` vs raw flag in unlocked version.

### `sources/base-system/glibc/libio/iofgetws_u.c`
- Purpose: Unlocked `fgetws_unlocked`.
- Important symbols/configuration: wide getline with flag-save/restore.
- Dependencies: `libioP.h`.
- Integration role: fast wide line input.
- Risks: unsynchronized stream and locale state.
- Study notes: ensure behavior parity with locked function on EAGAIN.

### `sources/base-system/glibc/libio/iofopen.c`
- Purpose: `fopen` core (`__fopen_internal`, `_IO_new_fopen`) and optional mmap setup.
- Important symbols/configuration: allocates `locked_FILE`, initializes vtables, calls `_IO_file_fopen`, `__fopen_maybe_mmap`.
- Dependencies: `libioP.h`, malloc, shlib compat.
- Integration role: primary file-open entrypoint.
- Risks: allocation/init failure paths must unlink and free correctly.
- Study notes: mmap decision deferred to first read via maybe_mmap jump tables.

### `sources/base-system/glibc/libio/iofopen64.c`
- Purpose: `fopen64` when `O_LARGEFILE` is meaningful.
- Important symbols/configuration: forwards to `__fopen_internal(...,is32=0)`.
- Dependencies: `libioP.h`.
- Integration role: large-file open API.
- Risks: compile-time branch can hide test coverage gaps.
- Study notes: verify aliasing when `O_LARGEFILE==0` is handled in `iofopen.c`.

### `sources/base-system/glibc/libio/iofopncook.c`
- Purpose: Cookie stream backend (`fopencookie`) and callback adapters.
- Important symbols/configuration: mangled callback pointers (`PTR_MANGLE/DEMANGLE`), `_IO_cookie_*` ops, `_fileno=-2` marker.
- Dependencies: `libioP.h`, pointer_guard, shlib compat.
- Integration role: extensibility layer for user-defined stream behavior.
- Risks: callback ABI contracts are strict; short writes set error flags.
- Study notes: `fmemopen` builds on this path.

### `sources/base-system/glibc/libio/iofputs.c`
- Purpose: Locked `fputs`.
- Important symbols/configuration: computes `strlen`, enforces byte orientation (`_IO_fwide(...,-1)`), `_IO_sputn`.
- Dependencies: `libioP.h`.
- Integration role: bulk string output API.
- Risks: orientation mismatch returns `EOF`; no partial-count return granularity.
- Study notes: compare with `fwrite` partial accounting.

### `sources/base-system/glibc/libio/iofputs_u.c`
- Purpose: `__fputs_unlocked`/`fputs_unlocked`.
- Important symbols/configuration: same without lock, byte-orientation check.
- Dependencies: `libioP.h`.
- Integration role: unlocked string output.
- Risks: race risks and shared stream state mutation.
- Study notes: verify hidden alias exports.

### `sources/base-system/glibc/libio/iofputws.c`
- Purpose: Locked wide-string `fputws`.
- Important symbols/configuration: `__wcslen`, requires `_IO_fwide(fp,1)==1`, uses `_IO_sputn` over wide buffer.
- Dependencies: `libioP.h`, wchar.
- Integration role: bulk wide output API.
- Risks: depends on correct wide vtable orientation state.
- Study notes: compare with `fputwc` single-char path.

### `sources/base-system/glibc/libio/iofputws_u.c`
- Purpose: Unlocked `fputws_unlocked`.
- Important symbols/configuration: same behavior minus lock.
- Dependencies: `libioP.h`.
- Integration role: fast wide bulk output.
- Risks: unsynchronized wide state.
- Study notes: check parity with locked function return semantics.

### `sources/base-system/glibc/libio/iofread.c`
- Purpose: Locked `fread`.
- Important symbols/configuration: `bytes_requested = size*count`, uses `_IO_sgetn`, returns element count.
- Dependencies: `libioP.h`.
- Integration role: standard buffered bulk read API.
- Risks: multiplication overflow not explicitly checked.
- Study notes: inspect whether upstream callers rely on overflow-safe behavior.

### `sources/base-system/glibc/libio/iofread_u.c`
- Purpose: `__fread_unlocked`/`fread_unlocked`.
- Important symbols/configuration: same as locked variant without lock.
- Dependencies: `libioP.h`.
- Integration role: unlocked bulk read.
- Risks: races + same multiplication-overflow caveat.
- Study notes: compare with write-side stronger error accounting in `iofwrite.c`.

### `sources/base-system/glibc/libio/iofsetpos.c`
- Purpose: `fsetpos` restore for `__fpos_t`.
- Important symbols/configuration: `_IO_seekpos_unlocked`, restores codecvt state for stateful encodings.
- Dependencies: `libioP.h`, `__libio_codecvt_encoding`.
- Integration role: complements `fgetpos` for portable stream state restore.
- Risks: incorrect state restore can corrupt multibyte parsing.
- Study notes: verify against `bug-wsetpos.c` and ungetc/fsetpos tests.

### `sources/base-system/glibc/libio/iofsetpos64.c`
- Purpose: `fsetpos64` variant.
- Important symbols/configuration: same logic for `fpos64_t`.
- Dependencies: `libioP.h`.
- Integration role: large-file state restore API.
- Risks: branch parity with non-64 path.
- Study notes: ensure versioned symbols align with `Versions` file.

### `sources/base-system/glibc/libio/ioftell.c`
- Purpose: `ftell` (`long`) implementation.
- Important symbols/configuration: calls `_IO_seekoff_unlocked`, backup adjustment with legacy/vtable condition, overflow check.
- Dependencies: `libioP.h`, errno.
- Integration role: standard position query API.
- Risks: narrowing to `long` can overflow on large files.
- Study notes: compare condition differences vs `ftello`.

### `sources/base-system/glibc/libio/iofwide.c`
- Purpose: Internal wide-orientation and codec conversion machinery.
- Important symbols/configuration: `_IO_fwide`, codecvt setup (`__wcsmbs_clone_conv`), conversion helpers `__libio_codecvt_{in,out,encoding,length}`, stream-stack close helper.
- Dependencies: gconv internals, locale/wcsmbs, pointer guard, shlib compat.
- Integration role: enables wide I/O conversion and orientation switching across libio.
- Risks: stateful encodings, function-pointer demangling, and vtable switching are high-complexity areas.
- Study notes: crucial for debugging wide I/O locale regressions and fgetpos/fsetpos state behavior.

### `sources/base-system/glibc/libio/iofwrite.c`
- Purpose: Locked `fwrite` with improved partial/error accounting.
- Important symbols/configuration: tracks `original_total_written`, handles `_IO_sputn == EOF` with nuanced byte reconstruction.
- Dependencies: `libioP.h`.
- Integration role: robust bulk write API returning element counts per C spec expectations.
- Risks: relies on `_total_written` correctness; multiplication overflow not checked.
- Study notes: compare with simpler unlocked variant for semantic differences.

### `sources/base-system/glibc/libio/iofwrite_u.c`
- Purpose: `fwrite_unlocked`.
- Important symbols/configuration: writes via `_IO_sputn`; treats `EOF` as success when data buffered.
- Dependencies: `libioP.h`.
- Integration role: non-locking bulk write path.
- Risks: semantics differ from locked path in error edge cases; concurrency hazards.
- Study notes: validate against tests for buffered-write error behavior (`tst-fwrite-error`).

