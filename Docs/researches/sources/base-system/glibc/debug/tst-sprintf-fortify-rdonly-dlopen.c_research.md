# Research: sources/base-system/glibc/debug/tst-sprintf-fortify-rdonly-dlopen.c

Source group: `group-002270-19987a27d293`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/debug/Depend`
- **Purpose/scope:** Declares subdir build dependency on `localedata`.
- **Integration:** Ensures debug tests (notably locale-sensitive fortify cases) can rely on locale assets.
- **Risk/study note:** Missing `localedata` in partial builds can silently invalidate locale-dependent test coverage.

### `sources/base-system/glibc/debug/Makefile`
- **Purpose/scope:** Central build/test manifest for glibc `debug` subdir: `_chk` fortified entry points, backtrace support, stack-check handlers, profiling utilities, and tests.
- **Key symbols/config:** `routines`, `static-only-routines`, `tests*`, generated fortify matrix (`gen-chk-test`), special CFLAGS/LDFLAGS (`PRINTF_FORTIFY`, unwind, `-rdynamic`, no stack protector for `stack_chk_fail.c`), SFrame-vs-DWARF dual-unwind test rules, locale gating (`gen-locales.mk`), conditional tests (`have-ssp`, `have-thread-library`, `CXX`).
- **Integration/risk/study note:** This file is the policy layer tying ABI symbols, test generation, and runtime feature toggles together; high regression risk comes from subtle flag changes (exceptions/unwind/fortify level) and conditional matrix pruning.

### `sources/base-system/glibc/debug/Versions`
- **Purpose/scope:** Version script exporting debug/fortify/backtrace symbols into `libc` with strict GLIBC version tags.
- **Key symbols/config:** Public exports from `GLIBC_2.1` through `GLIBC_2.43` (`backtrace*`, `__*_chk`, `__stack_chk_fail`, newer `__inet_*_chk`, `__memset_explicit_chk`), plus `GLIBC_PRIVATE` `__fortify_fail`.
- **Integration/risk/study note:** ABI contract anchor; changing symbol versions/visibility is high-risk and affects toolchain/runtime compatibility.

### `sources/base-system/glibc/debug/asprintf_chk.c`
- **Purpose/scope:** Fortified `asprintf` wrapper.
- **Key symbols/config:** `___asprintf_chk`, flag→`PRINTF_FORTIFY` mode, `__vasprintf_internal`, long-double alias variants (`ldbl_*` vs `strong_alias` fallback).
- **Integration/risk/study note:** Alias handling is ABI-sensitive (comment mentions prior breakage on s390x); study together with stdio long-double redirect headers.

### `sources/base-system/glibc/debug/backtrace-tst.c`
- **Purpose/scope:** Exercise `backtrace`/`backtrace_symbols` during `qsort` comparator calls.
- **Key symbols/config:** `compare`, stack capture+symbol print, then value compare for sorting.
- **Integration/risk/study note:** Diagnostic-style test; useful for unwind stability under library callback frames.

### `sources/base-system/glibc/debug/backtrace.c`
- **Purpose/scope:** Core `__backtrace` implementation.
- **Key symbols/config:** `struct trace_arg`, `backtrace_helper`, optional SFrame fast path (`ENABLE_SFRAME`), fallback to DWARF unwinder via `unwind_link`, progress check using IP+CFA, symbol aliases (`weak_alias`).
- **Integration/risk/study note:** Central unwind integration between libc, libgcc unwinder, and optional SFrame metadata; edge-case risk in mixed SFrame/non-SFrame stacks.

### `sources/base-system/glibc/debug/backtracesyms.c`
- **Purpose/scope:** Heap-allocating formatter for backtrace addresses (`backtrace_symbols`).
- **Key symbols/config:** `_dl_addr` lookup per frame, load-bias adjustment (`map->l_addr`), one-shot `malloc` for pointer table + strings.
- **Integration/risk/study note:** Depends on dynamic linker internals (`ldsodefs.h`); formatting correctness and allocation sizing are key review points.

### `sources/base-system/glibc/debug/backtracesymsfd.c`
- **Purpose/scope:** FD-writing formatter (`backtrace_symbols_fd`) without heap allocation.
- **Key symbols/config:** per-frame `iovec` assembly, `_dl_addr`, `_itoa_word`, `__writev`.
- **Integration/risk/study note:** Better for low-memory/async-ish diagnostics than malloc path, but still not guaranteed async-signal-safe due to resolver interactions.

### `sources/base-system/glibc/debug/chk_fail.c`
- **Purpose/scope:** Common fortify trap entry point.
- **Key symbols/config:** `__chk_fail` is `noreturn`, dispatches to `__fortify_fail("buffer overflow detected")`.
- **Integration/risk/study note:** Called by most `_chk` wrappers; ABI-visible and must remain minimal/reliable.

### `sources/base-system/glibc/debug/confstr_chk.c`
- **Purpose/scope:** Fortified `confstr`.
- **Key symbols/config:** `__confstr_chk(name, buf, len, buflen)` validates `buflen >= len` then calls `confstr`.
- **Integration/risk/study note:** Typical object-size guard pattern; overflow policy is abort via `__chk_fail`.

### `sources/base-system/glibc/debug/dprintf_chk.c`
- **Purpose/scope:** Fortified `dprintf`.
- **Key symbols/config:** `__dprintf_chk`, `%n` policy via `PRINTF_FORTIFY`, delegates to `__vdprintf_internal`.
- **Integration/risk/study note:** Uses libio internals; consistency with other `*printf_chk` wrappers is critical.

### `sources/base-system/glibc/debug/execinfo.h`
- **Purpose/scope:** Public API declarations for `backtrace`, `backtrace_symbols`, `backtrace_symbols_fd`.
- **Key symbols/config:** nullability/throw attributes and C linkage guards.
- **Integration/risk/study note:** User-facing header contract tied to implementations in this subdir.

### `sources/base-system/glibc/debug/explicit_bzero_chk.c`
- **Purpose/scope:** Generic fortified `explicit_bzero` backend.
- **Key symbols/config:** `__explicit_bzero_chk(dst,len,dstlen)` inline bounds check + `memset(0)` + compiler barrier; internal alias `__explicit_bzero_chk_internal`.
- **Integration/risk/study note:** Barrier is essential to prevent dead-store elimination; IFUNC/hidden-ref caveat documented.

### `sources/base-system/glibc/debug/fdelt_chk.c`
- **Purpose/scope:** Fortified `FD_*` index checker.
- **Key symbols/config:** `__fdelt_chk` validates `[0,FD_SETSIZE)` then returns `d/__NFDBITS`; alias `__fdelt_warn`.
- **Integration/risk/study note:** Converts out-of-range bit operations into hard fail (`__fortify_fail`).

### `sources/base-system/glibc/debug/fgets_chk.c`
- **Purpose/scope:** Locked fortified `fgets`.
- **Key symbols/config:** `_IO_getline`, `MIN(n-1,size)`, temporary error-flag manipulation for nonblocking semantics, overflow->`__chk_fail`.
- **Integration/risk/study note:** Subtle `EAGAIN`/error-flag behavior; this is one of the more nuanced fortify wrappers.

### `sources/base-system/glibc/debug/fgets_u_chk.c`
- **Purpose/scope:** Unlocked fortified `fgets_unlocked`.
- **Key symbols/config:** Same logic as locked variant minus stream lock; hidden builtin def.
- **Integration/risk/study note:** Thread-safety differs from locked variant; same overflow/error semantics.

### `sources/base-system/glibc/debug/fgetws_chk.c`
- **Purpose/scope:** Locked wide-char fortified `fgetws`.
- **Key symbols/config:** `_IO_getwline`, wchar terminator insertion, nonblocking/error-flag handling.
- **Integration/risk/study note:** Wide I/O path mirrors `fgets_chk`; locale/wide stream state can complicate debugging.

### `sources/base-system/glibc/debug/fgetws_u_chk.c`
- **Purpose/scope:** Unlocked wide-char fortified `fgetws_unlocked`.
- **Key symbols/config:** Same bound checks and error strategy without stream lock.
- **Integration/risk/study note:** Same safety model as unlocked byte version.

### `sources/base-system/glibc/debug/fortify_fail.c`
- **Purpose/scope:** Terminal fortify failure reporter.
- **Key symbols/config:** `__fortify_fail(msg)` calls `__libc_message("*** %s ***: terminated\n", msg)`, `noreturn`.
- **Integration/risk/study note:** Shared sink for stack and buffer protection failures; message format is externally observable in diagnostics.

### `sources/base-system/glibc/debug/fprintf_chk.c`
- **Purpose/scope:** Fortified `fprintf`.
- **Key symbols/config:** `___fprintf_chk`, `PRINTF_FORTIFY` mode, `__vfprintf_internal`, long-double alias exports.
- **Integration/risk/study note:** ABI aliasing + format hardening behavior must stay aligned with other stdio fortified variants.

### `sources/base-system/glibc/debug/fread_chk.c`
- **Purpose/scope:** Locked fortified `fread`.
- **Key symbols/config:** overflow-safe `size*n` computation check, `bytes_requested <= ptrlen`, `_IO_sgetn` under lock.
- **Integration/risk/study note:** Integer-overflow precheck is important; cancellation/exception behavior tested elsewhere.

### `sources/base-system/glibc/debug/fread_u_chk.c`
- **Purpose/scope:** Unlocked fortified `fread_unlocked`.
- **Key symbols/config:** Same arithmetic/bounds checks, unlocked `_IO_sgetn`.
- **Integration/risk/study note:** Same overflow protections; caller handles synchronization.

### `sources/base-system/glibc/debug/fwprintf_chk.c`
- **Purpose/scope:** Fortified `fwprintf`.
- **Key symbols/config:** `__fwprintf_chk`, mode from `flag`, `__vfwprintf_internal`.
- **Integration/risk/study note:** Wide-format `%n` hardening parallels narrow path.

### `sources/base-system/glibc/debug/getcwd_chk.c`
- **Purpose/scope:** Fortified `getcwd`.
- **Key symbols/config:** checks `size <= buflen`, then calls `__getcwd`.
- **Integration/risk/study note:** Simple guard wrapper; abort on detected object-size mismatch.

### `sources/base-system/glibc/debug/getdomainname_chk.c`
- **Purpose/scope:** Fortified `getdomainname`.
- **Key symbols/config:** verifies user length `buflen <= nreal`, calls `getdomainname`.
- **Integration/risk/study note:** Hidden def for internal use; behavior mirrors other name getters.

### `sources/base-system/glibc/debug/getgroups_chk.c`
- **Purpose/scope:** Fortified `getgroups`.
- **Key symbols/config:** rejects negative `size` with `EINVAL`, checks `size*sizeof(gid_t) <= listlen`, then `__getgroups`.
- **Integration/risk/study note:** Mixes normal errno error for API misuse and hard abort for size-contract violation.

### `sources/base-system/glibc/debug/gethostname_chk.c`
- **Purpose/scope:** Fortified `gethostname`.
- **Key symbols/config:** checks `buflen <= nreal` then `__gethostname`.
- **Integration/risk/study note:** Straightforward object-size gate.

### `sources/base-system/glibc/debug/gets_chk.c`
- **Purpose/scope:** Fortified (deprecated) `gets`.
- **Key symbols/config:** manual stdin read path using `_IO_getc_unlocked`/`_IO_getline`, size=0 or overflow => `__chk_fail`; link warning marks `gets` dangerous.
- **Integration/risk/study note:** Maintained for compatibility/testing; high-risk API by design.

### `sources/base-system/glibc/debug/getwd_chk.c`
- **Purpose/scope:** Fortified `getwd` compatibility wrapper.
- **Key symbols/config:** delegates to `__getcwd`, converts `ERANGE` to `__chk_fail`; emits link warning.
- **Integration/risk/study note:** Deprecated API support while forcing hard-fail on undersized buffers.

### `sources/base-system/glibc/debug/inet_ntop_chk.c`
- **Purpose/scope:** Fortified `inet_ntop` (newer addition).
- **Key symbols/config:** checks requested `size <= dst_size`, then `__inet_ntop`; hidden def.
- **Integration/risk/study note:** ABI tagged in `GLIBC_2.42`; IPv4/IPv6 textual buffer-size misuse gets trapped.

### `sources/base-system/glibc/debug/inet_pton_chk.c`
- **Purpose/scope:** Fortified `inet_pton`.
- **Key symbols/config:** enforces minimum binary destination size (`AF_INET` 4, `AF_INET6` 16), then `__inet_pton`.
- **Integration/risk/study note:** Prevents binary output overflow for address conversion.

### `sources/base-system/glibc/debug/longjmp_chk.c`
- **Purpose/scope:** Fortified `longjmp` implementation reuse.
- **Key symbols/config:** macro remap (`__longjmp`→`____longjmp_chk`) and include of shared `setjmp/longjmp.c`; hidden def.
- **Integration/risk/study note:** Fortify policy injected via compilation indirection; closely tied to signal-stack tests.

### `sources/base-system/glibc/debug/mbsnrtowcs_chk.c`
- **Purpose/scope:** Fortified `mbsnrtowcs`.
- **Key symbols/config:** checks `dstlen >= len`, then `__mbsnrtowcs`.
- **Integration/risk/study note:** Locale/stateful conversion safety wrapper.

### `sources/base-system/glibc/debug/mbsrtowcs_chk.c`
- **Purpose/scope:** Fortified `mbsrtowcs`.
- **Key symbols/config:** checks `dstlen >= len`, forwards to `__mbsrtowcs`.
- **Integration/risk/study note:** Standard bounds gate around multibyte conversion.

### `sources/base-system/glibc/debug/mbstowcs_chk.c`
- **Purpose/scope:** Fortified `mbstowcs`.
- **Key symbols/config:** `dstlen >= len` check; zeroed `mbstate_t`; conversion via `__mbsrtowcs`.
- **Integration/risk/study note:** Uses restartable backend for consistent conversion semantics.

### `sources/base-system/glibc/debug/memcpy_chk.c`
- **Purpose/scope:** Fortified `memcpy`.
- **Key symbols/config:** `dstlen < len` -> `__chk_fail`, then `memcpy`.
- **Integration/risk/study note:** Core hot-path wrapper; hidden builtin def enables compiler/runtime integration.

### `sources/base-system/glibc/debug/memmove_chk.c`
- **Purpose/scope:** Fortified `memmove` (overlap-safe copy).
- **Key symbols/config:** macro-flexible symbol name `MEMMOVE_CHK`, bounds check then `memmove`.
- **Integration/risk/study note:** Template-like pattern reused for potential arch customization.

### `sources/base-system/glibc/debug/mempcpy_chk.c`
- **Purpose/scope:** Fortified `mempcpy`.
- **Key symbols/config:** bounds check then `__mempcpy`.
- **Integration/risk/study note:** Same pattern as memcpy; returns end-pointer.

### `sources/base-system/glibc/debug/memset_chk.c`
- **Purpose/scope:** Fortified `memset`.
- **Key symbols/config:** bounds check then `memset`; hidden builtin def.
- **Integration/risk/study note:** Widely used by fortified call lowering.

### `sources/base-system/glibc/debug/memset_explicit_chk.c`
- **Purpose/scope:** Fortified `memset_explicit` backend.
- **Key symbols/config:** inline bounds check, `memset`, compiler barrier, returns `dst`; internal alias for IFUNC-safe hidden use.
- **Integration/risk/study note:** Security-sensitive wipe primitive; barrier semantics are key.

### `sources/base-system/glibc/debug/noophooks.c`
- **Purpose/scope:** Stub instrumentation hooks when profiling is not active.
- **Key symbols/config:** empty `__cyg_profile_func_enter`, alias for exit hook.
- **Integration/risk/study note:** Satisfies GCC `-finstrument-functions` symbol needs without behavior.

### `sources/base-system/glibc/debug/obprintf_chk.c`
- **Purpose/scope:** Fortified `obstack_printf`.
- **Key symbols/config:** `__obstack_printf_chk`, flag-controlled `PRINTF_FORTIFY`, delegates to `__obstack_vprintf_internal`.
- **Integration/risk/study note:** Extends `%n` hardening into obstack formatting path.

### `sources/base-system/glibc/debug/pcprofile.c`
- **Purpose/scope:** Runtime function-call profiler sink (`libpcprofile`).
- **Key symbols/config:** constructor reads `PCPROFILE_OUTPUT`, opens output, writes magic word (`0xdeb00000|ptr_size`), instrumentation hooks write `[this_fn, call_site]`.
- **Integration/risk/study note:** Uses `__cyg_profile_func_*` ABI; minimal error handling and direct writes can drop data under failures.

### `sources/base-system/glibc/debug/pcprofiledump.c`
- **Purpose/scope:** Decoder/CLI for `pcprofile` data stream.
- **Key symbols/config:** `argp` parsing (`-u`), robust `read_exactly`, endianness detection via magic word, 32/64-bit pointer-pair printing, i18n/version hooks.
- **Integration/risk/study note:** Canonical consumer format; useful reference for external tooling compatibility.

### `sources/base-system/glibc/debug/poll_chk.c`
- **Purpose/scope:** Fortified `poll`.
- **Key symbols/config:** validates `fdslen/sizeof(*fds) >= nfds`, then `__poll`.
- **Integration/risk/study note:** Cancellation behavior is explicitly regression-tested in `tst-chk-cancel.c`.

### `sources/base-system/glibc/debug/ppoll_chk.c`
- **Purpose/scope:** Fortified `ppoll`.
- **Key symbols/config:** same array-length validation, then `ppoll`.
- **Integration/risk/study note:** Same cancellation-point concerns as `poll_chk`.

### `sources/base-system/glibc/debug/pread64_chk.c`
- **Purpose/scope:** Fortified `pread64`.
- **Key symbols/config:** checks `nbytes <= buflen`, calls `__libc_pread64`.
- **Integration/risk/study note:** Must preserve cancellation semantics of underlying syscall wrapper.

### `sources/base-system/glibc/debug/pread_chk.c`
- **Purpose/scope:** Fortified `pread`.
- **Key symbols/config:** `nbytes <= buflen` then `__pread`.
- **Integration/risk/study note:** Same as above for non-64 offset ABI.

### `sources/base-system/glibc/debug/printf_chk.c`
- **Purpose/scope:** Fortified `printf`.
- **Key symbols/config:** `___printf_chk(flag,format,...)` uses `__vfprintf_internal(stdout,...)` with `PRINTF_FORTIFY`.
- **Integration/risk/study note:** Main `%n` hardening entry used by `_FORTIFY_SOURCE`.

### `sources/base-system/glibc/debug/read_chk.c`
- **Purpose/scope:** Fortified `read`.
- **Key symbols/config:** `nbytes <= buflen` guard then `__read`; hidden def.
- **Integration/risk/study note:** Cancellation registration/regression tested by `tst-chk-cancel`.

### `sources/base-system/glibc/debug/readlink_chk.c`
- **Purpose/scope:** Fortified `readlink`.
- **Key symbols/config:** checks `len <= buflen`, then `__readlink`.
- **Integration/risk/study note:** Handles typical compile-time object-size forwarding path.

### `sources/base-system/glibc/debug/readlinkat_chk.c`
- **Purpose/scope:** Fortified `readlinkat`.
- **Key symbols/config:** checks `len <= buflen`, then `readlinkat`.
- **Integration/risk/study note:** Similar to `readlink_chk` for dirfd variant.

### `sources/base-system/glibc/debug/readonly-area.c`
- **Purpose/scope:** Determine whether a memory range is read-only for fortify `%n` checks.
- **Key symbols/config:** calls loader hook `GLRO(dl_readonly_area)` and falls back to `__readonly_area_fallback`.
- **Integration/risk/study note:** Critical in deciding if writable format strings with `%n` should abort.

### `sources/base-system/glibc/debug/realpath_chk.c`
- **Purpose/scope:** Fortified `realpath`.
- **Key symbols/config:** `PATH_MAX` fast check, otherwise `pathconf`/dynamic allocation fallback and copy with size validation.
- **Integration/risk/study note:** Non-`PATH_MAX` branch is more complex and error-prone; guarded by dedicated smoke test.

### `sources/base-system/glibc/debug/recv_chk.c`
- **Purpose/scope:** Fortified `recv`.
- **Key symbols/config:** checks `n <= buflen`, then `__recv`.
- **Integration/risk/study note:** Cancellation semantics tested in `tst-chk-cancel`.

### `sources/base-system/glibc/debug/recvfrom_chk.c`
- **Purpose/scope:** Fortified `recvfrom`.
- **Key symbols/config:** checks `n <= buflen`, then `__recvfrom`.
- **Integration/risk/study note:** Same cancellation-point expectations as `recv_chk`.

### `sources/base-system/glibc/debug/snprintf_chk.c`
- **Purpose/scope:** Fortified `snprintf`.
- **Key symbols/config:** precheck `slen >= maxlen`, mode from `flag`, delegates `__vsnprintf_internal`; ldbl alias.
- **Integration/risk/study note:** Prevents passing a maxlen larger than known object size.

### `sources/base-system/glibc/debug/sprintf_chk.c`
- **Purpose/scope:** Fortified `sprintf`.
- **Key symbols/config:** enforces `slen != 0`, sets `PRINTF_CHK` always plus optional `PRINTF_FORTIFY`, uses `__vsprintf_internal`; ldbl aliasing.
- **Integration/risk/study note:** Central for both overflow and `%n` policy when object size is known.

### `sources/base-system/glibc/debug/stack_chk_fail.c`
- **Purpose/scope:** SSP failure handler.
- **Key symbols/config:** `__stack_chk_fail` calls `__fortify_fail("stack smashing detected")`; alias to local variant.
- **Integration/risk/study note:** Must remain robust even in corrupted-stack contexts.

### `sources/base-system/glibc/debug/stack_chk_fail_local.c`
- **Purpose/scope:** Hidden local trampoline to `__stack_chk_fail`.
- **Key symbols/config:** `__stack_chk_fail_local` `attribute_hidden`, special linking exception text.
- **Integration/risk/study note:** Avoids unnecessary PIC setup on some targets; intentionally not separately archived per Makefile.

### `sources/base-system/glibc/debug/stpcpy_chk.c`
- **Purpose/scope:** Fortified `stpcpy`.
- **Key symbols/config:** computes `strlen(src)`, requires `< destlen`, copies `len+1`, returns end pointer.
- **Integration/risk/study note:** Tested extensively in companion microbench tests.

### `sources/base-system/glibc/debug/stpncpy_chk.c`
- **Purpose/scope:** Fortified `stpncpy`.
- **Key symbols/config:** requires `destlen >= n`, forwards to `__stpncpy`.
- **Integration/risk/study note:** Simple size gate around existing semantics.

### `sources/base-system/glibc/debug/strcat_chk.c`
- **Purpose/scope:** Fortified `strcat` with incremental remaining-length checks.
- **Key symbols/config:** scans destination with decrementing `destlen`, appends source while checking each write.
- **Integration/risk/study note:** Manual loop is performance-aware but bug-prone; good target for boundary-condition review.

### `sources/base-system/glibc/debug/strcpy_chk.c`
- **Purpose/scope:** Fortified `strcpy`.
- **Key symbols/config:** `strlen(src)` bound check then `memcpy(len+1)`; hidden builtin def.
- **Integration/risk/study note:** Straightforward, heavily used by compiler fortify lowering.

### `sources/base-system/glibc/debug/strlcat_chk.c`
- **Purpose/scope:** Fortified `strlcat` (newer API support).
- **Key symbols/config:** ensures user `n` does not exceed object size `s1len`, then `__strlcat`.
- **Integration/risk/study note:** Added with newer ABI tag (`GLIBC_2.38`).

### `sources/base-system/glibc/debug/strlcpy_chk.c`
- **Purpose/scope:** Fortified `strlcpy`.
- **Key symbols/config:** same `s1len < n` guard, then `__strlcpy`.
- **Integration/risk/study note:** Same integration pattern as `strlcat_chk`.

### `sources/base-system/glibc/debug/strncat_chk.c`
- **Purpose/scope:** Fortified `strncat` implementation with unrolled copy loop.
- **Key symbols/config:** destination-end scan + per-byte bound checks, 4-byte unrolling for throughput.
- **Integration/risk/study note:** Complex manual logic; high value for fuzz/boundary testing.

### `sources/base-system/glibc/debug/strncpy_chk.c`
- **Purpose/scope:** Fortified `strncpy`.
- **Key symbols/config:** checks `s1len >= n`, then `strncpy`; hidden builtin def.
- **Integration/risk/study note:** Minimal wrapper around non-null-terminating semantics of `strncpy`.

### `sources/base-system/glibc/debug/swprintf_chk.c`
- **Purpose/scope:** Fortified `swprintf`.
- **Key symbols/config:** `slen >= maxlen` guard, `PRINTF_FORTIFY` mode, calls `__vswprintf_internal`.
- **Integration/risk/study note:** Wide-char counterpart to `snprintf_chk`.

### `sources/base-system/glibc/debug/test-stpcpy_chk.c`
- **Purpose/scope:** Perf/correctness harness for `stpcpy_chk`.
- **Key symbols/config:** implementations: simple reference, normal `stpcpy`, `__stpcpy_chk`; reuses shared test body via `#include "test-strcpy_chk.c"`.
- **Integration/risk/study note:** Inclusion-based test reuse means behavior is tightly coupled to `test-strcpy_chk.c`.

### `sources/base-system/glibc/debug/test-strcpy_chk.c`
- **Purpose/scope:** Comprehensive randomized/edge tests for `__strcpy_chk` family; also validates public availability of `__chk_fail`.
- **Key symbols/config:** signal+jmp based expected-fail capture, aligned/random buffer stress, `FOR_EACH_IMPL` benchmarking harness.
- **Integration/risk/study note:** Important regression safety net for both correctness and fortify trap behavior.

### `sources/base-system/glibc/debug/tst-backtrace.h`
- **Purpose/scope:** Shared helpers/macros for backtrace tests.
- **Key symbols/config:** global `ret`, `x`, `FAIL()`, `NO_INLINE` optimization barrier, `match()` on symbol strings.
- **Integration/risk/study note:** Ensures test frames are preserved and symbol checks are consistent across suites.

### `sources/base-system/glibc/debug/tst-backtrace1.c`
- **Purpose/scope:** Threaded backtrace smoke test.
- **Key symbols/config:** worker thread records trace via nested calls, main joins and prints `backtrace_symbols`.
- **Integration/risk/study note:** Verifies basic MT use and symbolization path.

### `sources/base-system/glibc/debug/tst-backtrace2.c`
- **Purpose/scope:** Validate expected function presence/order in simple call chain; checks bug behavior for size=0 call.
- **Key symbols/config:** `fn1/fn2/fn3`, `NUM_FUNCTIONS=4`, symbol matching with `match()`.
- **Integration/risk/study note:** Depends on non-inlining and symbol visibility nuances.

### `sources/base-system/glibc/debug/tst-backtrace3.c`
- **Purpose/scope:** Recursive-call backtrace validation.
- **Key symbols/config:** recursive `fn(c)`, expects multiple `fn` frames in symbols.
- **Integration/risk/study note:** Useful for unwinder frame repetition behavior.

### `sources/base-system/glibc/debug/tst-backtrace4.c`
- **Purpose/scope:** Signal-handler backtrace validation (async frame presence).
- **Key symbols/config:** `handle_signal`, `fork` child sends `SIGUSR1`, parent busy-waits for handling.
- **Integration/risk/study note:** Sensitive to signal trampoline naming/platform unwind details.

### `sources/base-system/glibc/debug/tst-backtrace5.c`
- **Purpose/scope:** Signal-interrupted syscall backtrace validation.
- **Key symbols/config:** `sigaction`, blocked `read` on pipe, search for `read` frame, also verifies `backtrace` never exceeds requested array size.
- **Integration/risk/study note:** Exercises cancellation/syscall wrapper frames in unwind output.

### `sources/base-system/glibc/debug/tst-backtrace6.c`
- **Purpose/scope:** Variant of backtrace5 with `SA_SIGINFO` when available.
- **Key symbols/config:** defines `SIGACTION_FLAGS SA_SIGINFO`, includes `tst-backtrace5.c`; fallback skeleton if unsupported.
- **Integration/risk/study note:** Compile-time feature-gated reuse.

### `sources/base-system/glibc/debug/tst-chk-cancel.c`
- **Purpose/scope:** Regression test for cancellation-point behavior through fortified wrappers (BZ #29274).
- **Key symbols/config:** thread funcs for `read/pread/pread64/poll/ppoll/recv/recvfrom`, cleanup handler counter, early/late cancel scenarios with barriers.
- **Integration/risk/study note:** Critical correctness test: fortified wrappers must preserve pthread cancellation semantics and cleanup execution.

### `sources/base-system/glibc/debug/tst-fortify-syslog.c`
- **Purpose/scope:** `%n` fortify behavior tests for `syslog`/`vsyslog`.
- **Key symbols/config:** custom fortify handler with `setjmp`, subprocess wrappers to avoid lock state corruption after abort, writable vs read-only format checks.
- **Integration/risk/study note:** Validates hardening in logging path where lock behavior can complicate same-process testing.

### `sources/base-system/glibc/debug/tst-fortify-wide.c`
- **Purpose/scope:** Fortify tests for wide `wprintf` and `%n` protections.
- **Key symbols/config:** wide format/read-only vs writable cases, orientation check (`fwide`), missing `N$` format failure checks.
- **Integration/risk/study note:** Mirrors narrow tests for wide I/O; useful for parity regressions.

### `sources/base-system/glibc/debug/tst-fortify.c`
- **Purpose/scope:** Master fortify test matrix across string/memory/stdio/syscall/network/locale conversions and `%n` checks.
- **Key symbols/config:** `CHK_FAIL` macros via fortify signal handler; thousands of pass/fail cases gated by `__USE_FORTIFY_LEVEL`, `_GNU_SOURCE`, locale, PATH_MAX, runtime object-size variants.
- **Integration/risk/study note:** Primary integration test for `_FORTIFY_SOURCE`; broad coverage but complex and environment-sensitive (locale, file descriptors, signals, temp files).

### `sources/base-system/glibc/debug/tst-longjmp_chk.c`
- **Purpose/scope:** Ensure invalid-SP `longjmp` is trapped by fortify.
- **Key symbols/config:** double-jump scenario using shared `jmp_buf`, expected fail handler via `set_fortify_handler`.
- **Integration/risk/study note:** Baseline validation for longjmp stack integrity checks.

### `sources/base-system/glibc/debug/tst-longjmp_chk2.c`
- **Purpose/scope:** Ensure longjmp fortify accepts valid alternate signal stack unwinds.
- **Key symbols/config:** installs `sigaltstack`, handles repeated stack overflows with `siglongjmp`.
- **Integration/risk/study note:** Distinguishes valid altstack unwinds from invalid stack pointer attacks.

### `sources/base-system/glibc/debug/tst-longjmp_chk3.c`
- **Purpose/scope:** Ensure longjmp fortify rejects stale/invalid signal-stack jmpbuf.
- **Key symbols/config:** create jmpbuf on large altstack, shrink altstack to invalidate, then `longjmp` expected abort (`SIGABRT` handler exits 0).
- **Integration/risk/study note:** Complements chk2 by testing negative case.

### `sources/base-system/glibc/debug/tst-realpath-chk.c`
- **Purpose/scope:** Smoke test for `realpath` fortify plumbing and warning behavior.
- **Key symbols/config:** simple `PATH_MAX+1` stack buffer `realpath(".", buf)` assertion.
- **Integration/risk/study note:** Minimal test; mainly compile/runtime sanity.

### `sources/base-system/glibc/debug/tst-sprintf-fortify-rdonly-dlopen.c`
- **Purpose/scope:** DSO build variant for BZ 30932 tests.
- **Key symbols/config:** simply includes module source.
- **Integration/risk/study note:** Used to validate behavior through `dlopen` boundaries.

### `sources/base-system/glibc/debug/tst-sprintf-fortify-rdonly-mod.c`
- **Purpose/scope:** Helper module exposing writable vs RELRO format string `sprintf` calls.
- **Key symbols/config:** `writeable_format` in writable data, `relro_format` in `.data.rel.ro`, exported test functions.
- **Integration/risk/study note:** Isolates readonly-area detection behavior central to `%n` fortify policy.

### `sources/base-system/glibc/debug/tst-sprintf-fortify-rdonly-static.c`
- **Purpose/scope:** Static-link variant wrapper of the main rdonly test.
- **Key symbols/config:** includes `tst-sprintf-fortify-rdonly.c`.
- **Integration/risk/study note:** Ensures behavior consistency in static context.

### `sources/base-system/glibc/debug/tst-sprintf-fortify-rdonly.c`
- **Purpose/scope:** BZ 30932 regression test for writable/readonly format detection under FD exhaustion and across DSOs.
- **Key symbols/config:** fortify handler+jmp macros, `xdlopen/xdlsym`, RLIMIT_NOFILE exhaustion, direct/DSO/malloc format test cases.
- **Integration/risk/study note:** High-value for `%n` policy robustness when `/proc` fallback may be required.

### `sources/base-system/glibc/debug/tst-sprintf-fortify-unchecked.c`
- **Purpose/scope:** Tests fortified `sprintf` behavior when destination size is unknown (`slen = -1`) across fortify modes (bug 30039).
- **Key symbols/config:** direct `__vsprintf_chk` invocation, callback-based printf extension path (`register_printf_specifier`) to exercise fallback invocation flow.
- **Integration/risk/study note:** Guards against over-conservative failures in unchecked-size mode.

### `sources/base-system/glibc/debug/tst-ssp-1.c`
- **Purpose/scope:** SSP smoke test verifying stack smash triggers abort, not segfault.
- **Key symbols/config:** intentional overwrite in `test`, `EXPECTED_SIGNAL SIGABRT`.
- **Integration/risk/study note:** Validates fail-path stability of stack protector runtime.

### `sources/base-system/glibc/debug/ttyname_r_chk.c`
- **Purpose/scope:** Fortified `ttyname_r`.
- **Key symbols/config:** checks `buflen <= nreal` then `__ttyname_r`.
- **Integration/risk/study note:** Standard object-size gate wrapper.

### `sources/base-system/glibc/debug/vasprintf_chk.c`
- **Purpose/scope:** Fortified `vasprintf`.
- **Key symbols/config:** `__vasprintf_chk`, mode from `flag`, call `__vasprintf_internal`.
- **Integration/risk/study note:** Hidden def for internal references; `%n` policy parity with other printf variants.

### `sources/base-system/glibc/debug/vdprintf_chk.c`
- **Purpose/scope:** Fortified `vdprintf`.
- **Key symbols/config:** `__vdprintf_chk` delegates to `__vdprintf_internal` with fortify mode.
- **Integration/risk/study note:** Varargs backend used by `dprintf_chk`.

### `sources/base-system/glibc/debug/vfprintf_chk.c`
- **Purpose/scope:** Fortified `vfprintf`.
- **Key symbols/config:** `___vfprintf_chk`, `__vfprintf_internal`, long-double aliases/hidden defs.
- **Integration/risk/study note:** ABI alias correctness is key.

### `sources/base-system/glibc/debug/vfwprintf_chk.c`
- **Purpose/scope:** Fortified `vfwprintf`.
- **Key symbols/config:** `__vfwprintf_chk` uses `__vfwprintf_internal` and mode.
- **Integration/risk/study note:** Wide-format varargs counterpart.

### `sources/base-system/glibc/debug/vobprintf_chk.c`
- **Purpose/scope:** Fortified `obstack_vprintf`.
- **Key symbols/config:** `__obstack_vprintf_chk` + fortify mode dispatch.
- **Integration/risk/study note:** Needed for obstack `%n` hardening consistency.

### `sources/base-system/glibc/debug/vprintf_chk.c`
- **Purpose/scope:** Fortified `vprintf`.
- **Key symbols/config:** `___vprintf_chk` routes to `__vfprintf_internal(stdout,...)`; ldbl alias.
- **Integration/risk/study note:** Shared with `printf_chk` path semantics.

### `sources/base-system/glibc/debug/vsnprintf_chk.c`
- **Purpose/scope:** Fortified `vsnprintf`.
- **Key symbols/config:** `slen >= maxlen` guard, fortify mode, `__vsnprintf_internal`, ldbl alias.
- **Integration/risk/study note:** Prevents caller-provided maxlen exceeding known object.

### `sources/base-system/glibc/debug/vsprintf_chk.c`
- **Purpose/scope:** Fortified `vsprintf`.
- **Key symbols/config:** sets `PRINTF_CHK` always, optional `PRINTF_FORTIFY`, rejects `slen==0`, calls `__vsprintf_internal`, ldbl aliasing.
- **Integration/risk/study note:** Core unchecked-length formatting hardening endpoint.

### `sources/base-system/glibc/debug/vswprintf_chk.c`
- **Purpose/scope:** Fortified `vswprintf`.
- **Key symbols/config:** `slen >= maxlen` check, mode, `__vswprintf_internal`.
- **Integration/risk/study note:** Wide equivalent of `vsnprintf_chk`.

### `sources/base-system/glibc/debug/vwprintf_chk.c`
- **Purpose/scope:** Fortified `vwprintf`.
- **Key symbols/config:** `__vwprintf_chk` with mode, delegates to `__vfwprintf_internal(stdout,...)`.
- **Integration/risk/study note:** Wide stdout varargs front end.

### `sources/base-system/glibc/debug/wcpcpy_chk.c`
- **Purpose/scope:** Fortified `wcpcpy`.
- **Key symbols/config:** per-element copy with decrementing `destlen` and overflow trap.
- **Integration/risk/study note:** Manual loop analogous to `wcscpy_chk`.

### `sources/base-system/glibc/debug/wcpncpy_chk.c`
- **Purpose/scope:** Fortified `wcpncpy`.
- **Key symbols/config:** requires `destlen >= n`, then tail-calls `__wcpncpy`.
- **Integration/risk/study note:** Simple guard wrapper.

### `sources/base-system/glibc/debug/wcrtomb_chk.c`
- **Purpose/scope:** Fortified `wcrtomb` wrapper.
- **Key symbols/config:** forwards to `__wcrtomb_internal(s,wchar,ps,buflen)`; hidden def.
- **Integration/risk/study note:** Bounds logic delegated to internal converter (unlike many direct wrappers).

### `sources/base-system/glibc/debug/wcscat_chk.c`
- **Purpose/scope:** Fortified `wcscat`.
- **Key symbols/config:** destination scan + append loops with `destlen` decrement checks.
- **Integration/risk/study note:** Wide-string analog of `strcat_chk`; similar boundary-risk profile.

### `sources/base-system/glibc/debug/wcscpy_chk.c`
- **Purpose/scope:** Fortified `wcscpy`.
- **Key symbols/config:** per-char copy until `L'\0'`, requiring `n` remaining capacity.
- **Integration/risk/study note:** Manual implementation; simple but critical path.

### `sources/base-system/glibc/debug/wcslcat_chk.c`
- **Purpose/scope:** Fortified `wcslcat`.
- **Key symbols/config:** checks `s1len >= n`, then `__wcslcat`.
- **Integration/risk/study note:** Newer fortified wide API support.

### `sources/base-system/glibc/debug/wcslcpy_chk.c`
- **Purpose/scope:** Fortified `wcslcpy`.
- **Key symbols/config:** checks `s1len >= n`, then `__wcslcpy`.
- **Integration/risk/study note:** Mirrors `wcslcat_chk`.

### `sources/base-system/glibc/debug/wcsncat_chk.c`
- **Purpose/scope:** Fortified `wcsncat` with unrolled copy loop.
- **Key symbols/config:** destination-end scan, repeated bound checks, null-termination handling.
- **Integration/risk/study note:** Complex manual logic; strong candidate for boundary regression testing.

### `sources/base-system/glibc/debug/wcsncpy_chk.c`
- **Purpose/scope:** Fortified `wcsncpy`.
- **Key symbols/config:** validates `destlen >= n`, forwards to `__wcsncpy`.
- **Integration/risk/study note:** Straight wrapper.

### `sources/base-system/glibc/debug/wcsnrtombs_chk.c`
- **Purpose/scope:** Fortified `wcsnrtombs`.
- **Key symbols/config:** `dstlen >= len` then `__wcsnrtombs`.
- **Integration/risk/study note:** Stateful locale conversion with object-size guard.

### `sources/base-system/glibc/debug/wcsrtombs_chk.c`
- **Purpose/scope:** Fortified `wcsrtombs`.
- **Key symbols/config:** same bounds pattern, forwards to `__wcsrtombs`.
- **Integration/risk/study note:** Conversion safety wrapper.

### `sources/base-system/glibc/debug/wcstombs_chk.c`
- **Purpose/scope:** Fortified `wcstombs`.
- **Key symbols/config:** `dstlen >= len`, zeroed `mbstate_t`, then `__wcsrtombs`.
- **Integration/risk/study note:** Restartable backend reuse ensures consistent behavior.

### `sources/base-system/glibc/debug/wctomb_chk.c`
- **Purpose/scope:** Fortified `wctomb`.
- **Key symbols/config:** requires `buflen >= MB_CUR_MAX`, then `__wcrtomb` with hidden global state `__wctomb_state`.
- **Integration/risk/study note:** Preserves legacy API semantics while enforcing minimal output buffer capacity.

### `sources/base-system/glibc/debug/wmemcpy_chk.c`
- **Purpose/scope:** Fortified `wmemcpy`.
- **Key symbols/config:** checks `ns1 >= n`, copies `n*sizeof(wchar_t)` via `memcpy`.
- **Integration/risk/study note:** Byte-size multiplication is implicit; relies on size_t overflow not being reachable in practical object-size lowering.

### `sources/base-system/glibc/debug/wmemmove_chk.c`
- **Purpose/scope:** Fortified `wmemmove`.
- **Key symbols/config:** `ns1 >= n` check then `memmove` with widened byte count.
- **Integration/risk/study note:** Overlap-safe wide memory wrapper.

### `sources/base-system/glibc/debug/wmempcpy_chk.c`
- **Purpose/scope:** Fortified `wmempcpy`.
- **Key symbols/config:** `ns1 >= n` guard then `__mempcpy` on byte count.
- **Integration/risk/study note:** Returns advanced pointer in wide-element units via casted byte routine.

### `sources/base-system/glibc/debug/wmemset_chk.c`
- **Purpose/scope:** Fortified `wmemset`.
- **Key symbols/config:** `dstlen >= n` then `wmemset`; hidden builtin def.
- **Integration/risk/study note:** Wide-memory set guard path.

### `sources/base-system/glibc/debug/wprintf_chk.c`
- **Purpose/scope:** Fortified `wprintf`.
- **Key symbols/config:** `__wprintf_chk(flag,format,...)` with `PRINTF_FORTIFY` mode and `__vfwprintf_internal(stdout,...)`.
- **Integration/risk/study note:** Wide stdout `%n` hardening front end.

### `sources/base-system/glibc/debug/xtrace.sh`
- **Purpose/scope:** User-facing tracing script using `libpcprofile.so` + `pcprofiledump` + `addr2line` to show function/file/line execution trace.
- **Key symbols/config:** template substitutions (`@SLIBDIR@`, `@BINDIR@`, version strings), option parsing (`--data`, help/version), live mode via FIFO + `LD_PRELOAD`/`PCPROFILE_OUTPUT`, formatting helpers.
- **Integration/risk/study note:** Operational glue around profiling artifacts; relies on external tools (`xterm`, `addr2line`) and shell behaviors, so portability/runtime environment matter.

