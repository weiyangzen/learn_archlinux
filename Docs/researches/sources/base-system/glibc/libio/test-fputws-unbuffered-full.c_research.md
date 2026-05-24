# Research: sources/base-system/glibc/libio/test-fputws-unbuffered-full.c

Source group: `group-002356-e0d0421c750c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/libio/iogetdelim.c`
- **Purpose:** Implements `__getdelim`/`getdelim`: reads up to delimiter (inclusive), reallocates `*lineptr`, NUL-terminates.
- **Key symbols/config:** `CHECK_FILE`, `_IO_acquire_lock`, `__underflow`, `fseterr_unlocked`, `EOVERFLOW` guard against `SSIZE_MAX` overflow.
- **Dependencies:** `libioP.h`, stdlib `malloc/realloc`, `memchr/memcpy`, `errno`.
- **Integration role:** Core line-input primitive used by `getline`-style APIs.
- **Risks/study notes:** Error/EOF both return `-1` (caller must inspect stream state); careful empty-file behavior via initial `'\0'` write.

### FILE: `sources/base-system/glibc/libio/iogetline.c`
- **Purpose:** `_IO_getline` and `_IO_getline_info` read into caller buffer until delimiter, without auto NUL.
- **Key symbols/config:** `extract_delim` policy (`<0` unread, `0` drop, `>0` include), `_IO_fwide` orientation setup.
- **Dependencies:** direct `_IO_read_ptr/_IO_read_end` buffer access, `__uflow`, `_IO_sputbackc`, `memchr/memcpy`.
- **Integration role:** Internal buffered scanner used by higher-level functions (`gets`, etc.).
- **Risks/study notes:** Caller must handle termination/size; EOF signal can be via optional `eof` out-parameter.

### FILE: `sources/base-system/glibc/libio/iogets.c`
- **Purpose:** Implements legacy `gets` via `_IO_gets`.
- **Key symbols/config:** Uses `stdin`, `_IO_getline(..., INT_MAX, '\n', 0)`, warns via `link_warning`.
- **Dependencies:** `libioP.h`, lock/error flag handling (`_IO_ERR_SEEN`).
- **Integration role:** Deprecated compatibility entrypoint.
- **Risks/study notes:** Inherently unsafe (unbounded into caller buffer); special handling for nonblocking/error-flag semantics.

### FILE: `sources/base-system/glibc/libio/iogetwline.c`
- **Purpose:** Wide-char equivalent of `_IO_getline` (`_IO_getwline[_info]`).
- **Key symbols/config:** `wmemchr`, `__wmemcpy`, `__wuflow`, wide orientation via `_IO_fwide(fp, 1)`.
- **Dependencies:** `libioP.h`, `wchar.h`.
- **Integration role:** Internal wide buffered delimiter reader.
- **Risks/study notes:** Same delimiter-extraction semantics as narrow variant; no automatic NUL terminator.

### FILE: `sources/base-system/glibc/libio/iolibio.h`
- **Purpose:** Internal/compat declarations and macros for `_IO_*` stdio aliases.
- **Key symbols/config:** Prototypes for old/new symbol variants, macros (`_IO_fseek`, `_IO_rewind`, `_IO_setbuf`).
- **Dependencies:** `<stdio.h>`, `<libio/libio.h>`, hidden-proto machinery.
- **Integration role:** Bridge header for internal calls and ABI compatibility naming.
- **Risks/study notes:** Macro wrappers bypass normal function layering; behavior tied to internal FILE layout/macros.

### FILE: `sources/base-system/glibc/libio/iopadn.c`
- **Purpose:** `_IO_padn` writes repeated padding chars efficiently.
- **Key symbols/config:** `PADSIZE=16`, static `blanks`/`zeroes`, fallback local `padbuf`.
- **Dependencies:** `_IO_sputn`.
- **Integration role:** Formatting backend helper (e.g., printf padding).
- **Risks/study notes:** Partial writes return short count; caller must handle non-complete padding.

### FILE: `sources/base-system/glibc/libio/iopopen.c`
- **Purpose:** Modern `popen`/`proc_open`/`proc_close` implementation using `posix_spawn`.
- **Key symbols/config:** `_IO_proc_file` chain, `proc_file_chain_lock`, `pipe2(O_CLOEXEC)`, `'e'` mode, versioned symbols.
- **Dependencies:** spawn/file-actions APIs, fd ops (`fcntl/close`), wait/cancel-state control.
- **Integration role:** Process-backed `FILE*` streams with POSIX close-in-child semantics across existing popen streams.
- **Risks/study notes:** Concurrency-sensitive chain management; fd leak/race prevention is central design concern.

### FILE: `sources/base-system/glibc/libio/ioputs.c`
- **Purpose:** `_IO_puts` (`puts`) writes string + newline to `stdout`.
- **Key symbols/config:** stream orientation check, `_IO_sputn`, `_IO_putc_unlocked`, result capped via `MIN(INT_MAX,len+1)`.
- **Dependencies:** `strlen`, stdio locking.
- **Integration role:** Canonical `puts` implementation path.
- **Risks/study notes:** Returns `EOF` on failure; newline always appended on success.

### FILE: `sources/base-system/glibc/libio/ioseekoff.c`
- **Purpose:** `_IO_seekoff_unlocked` and locked wrapper `_IO_seekoff`.
- **Key symbols/config:** validates `dir`; clears backup/wbackup state before delegating to vtable `__seekoff`.
- **Dependencies:** `_IO_fwide`, backup-area helpers, `_IO_SEEKOFF`.
- **Integration role:** Core seek-by-offset primitive used by `fseek` family internals.
- **Risks/study notes:** Backup-buffer state must be synchronized to avoid stale read views.

### FILE: `sources/base-system/glibc/libio/ioseekpos.c`
- **Purpose:** `_IO_seekpos_unlocked` and `_IO_seekpos` for absolute-position seek.
- **Key symbols/config:** frees backup/wbackup then delegates `_IO_SEEKOFF(fp,pos,0,mode)`.
- **Dependencies:** same backup/orientation helpers as `ioseekoff`.
- **Integration role:** `fsetpos`-style internal primitive.
- **Risks/study notes:** Same state-reset sensitivity as offset seek.

### FILE: `sources/base-system/glibc/libio/iosetbuffer.c`
- **Purpose:** Implements `_IO_setbuffer`/`setbuffer`.
- **Key symbols/config:** clears `_IO_LINE_BUF`; `buf==NULL` => size `0`; applies narrow and wide setbuf hooks.
- **Dependencies:** `_IO_SETBUF`, `_IO_WSETBUF`, lock macros.
- **Integration role:** Buffer policy setter wrapper.
- **Risks/study notes:** Behavior depends on stream vtable/orientation and hook implementations.

### FILE: `sources/base-system/glibc/libio/iosetvbuf.c`
- **Purpose:** Implements `_IO_setvbuf`/`setvbuf`.
- **Key symbols/config:** `_IOFBF/_IOLBF/_IONBF` handling, explicit allocate-on-full-buffered-NULL workaround.
- **Dependencies:** `_IO_DOALLOCATE`, `_IO_SETBUF`.
- **Integration role:** Main stdio buffering-mode control.
- **Risks/study notes:** Subtle tty/default-line-buffer interaction handled via forced allocation; wrong mode returns `EOF`.

### FILE: `sources/base-system/glibc/libio/ioungetc.c`
- **Purpose:** `ungetc` and alias `_IO_ungetc`.
- **Key symbols/config:** rejects `EOF`; lock elision via `_IO_need_lock`; uses `_IO_sputbackc`.
- **Dependencies:** `libioP.h` pushback internals.
- **Integration role:** Standard narrow pushback API.
- **Risks/study notes:** Pushback capacity/behavior delegated to lower-level pback logic.

### FILE: `sources/base-system/glibc/libio/ioungetwc.c`
- **Purpose:** `ungetwc` wide pushback.
- **Key symbols/config:** forces wide orientation `_IO_fwide(fp,1)`; calls `_IO_sputbackwc`.
- **Dependencies:** `wchar.h`, libio wide internals.
- **Integration role:** Standard wide pushback API.
- **Risks/study notes:** Always takes lock; `WEOF` treated as no-op failure return.

### FILE: `sources/base-system/glibc/libio/iovdprintf.c`
- **Purpose:** Implements `__vdprintf_internal`/`vdprintf` via `printf_buffer` abstraction.
- **Key symbols/config:** buffer struct with fd + fixed local storage; flush loop uses `TEMP_FAILURE_RETRY(write)`.
- **Dependencies:** `printf_buffer.h`, `unistd.h`.
- **Integration role:** File-descriptor-targeted printf backend.
- **Risks/study notes:** Write errors mark buffer failed and return `-1`; partial-write loop correctness is critical.

### FILE: `sources/base-system/glibc/libio/iovsprintf.c`
- **Purpose:** Implements internal `vsprintf` backend with optional fortify checks.
- **Key symbols/config:** `__vsprintf_internal(string,maxlen,...,mode_flags)`, `PRINTF_CHK`, overflow-aware end pointer calc.
- **Dependencies:** `printf_buffer.h`, `uintptr_t` overflow checks, `__chk_fail`.
- **Integration role:** Shared engine for `vsprintf` and checked variants.
- **Risks/study notes:** Non-checked mode intentionally preserves historical undefined behavior expectations.

### FILE: `sources/base-system/glibc/libio/iovsscanf.c`
- **Purpose:** Deprecated `vsscanf` path via string-backed FILE.
- **Key symbols/config:** forces `__GLIBC_USE_DEPRECATED_SCANF=1`, `_IO_strfile_read`, `__vfscanf_internal`.
- **Dependencies:** `strfile.h`.
- **Integration role:** Compatibility scanf frontend.
- **Risks/study notes:** Depends on deprecated scanf semantics flags.

### FILE: `sources/base-system/glibc/libio/iovswscanf.c`
- **Purpose:** Wide deprecated `vswscanf`.
- **Key symbols/config:** `_IO_strfile_readw`, stack `_IO_wide_data`, `__vfwscanf_internal`, `_IO_wstrfile_fclose_stack`.
- **Dependencies:** `wchar.h`, `strfile.h`.
- **Integration role:** Wide-string compatibility scanning frontend.
- **Risks/study notes:** Correct stack-backed wide FILE teardown matters.

### FILE: `sources/base-system/glibc/libio/iowpadn.c`
- **Purpose:** `_IO_wpadn` wide padding helper.
- **Key symbols/config:** wide static blank/zero arrays, repeated `_IO_sputn` calls.
- **Dependencies:** libio internals.
- **Integration role:** Wide formatting padding path.
- **Risks/study notes:** Casts wide buffer to `char*` for generic write hook; semantics rely on vtable contract.

### FILE: `sources/base-system/glibc/libio/libc_fatal.c`
- **Purpose:** `__libc_fatal` placeholder that aborts.
- **Key symbols/config:** currently just `abort()`.
- **Dependencies:** `<stdio.h>` (though no I/O performed here).
- **Integration role:** last-resort failure path for severe internal errors.
- **Risks/study notes:** Message parameter unused in this stub.

### FILE: `sources/base-system/glibc/libio/libio-macros.sym`
- **Purpose:** Exports size/offset constants for assembler/link-time use.
- **Key symbols/config:** `IO_JUMP_T_SIZE`, `IO_FILE_JUMPS_OFFSET`, `IO_WFILE_JUMPS_OFFSET`.
- **Dependencies:** `libioP.h` type/layout definitions.
- **Integration role:** Keeps low-level code synchronized with C struct layout.
- **Risks/study notes:** ABI/layout-sensitive; mismatch would break vtable indexing.

### FILE: `sources/base-system/glibc/libio/libio.h`
- **Purpose:** Internal libio core public-to-glibc header: flags, structs, macros, prototypes.
- **Key symbols/config:** `_IO_MAGIC`, `_flags/_flags2` bits, `_IO_wide_data`, optimized `_IO_fwide` macro, lock macros.
- **Dependencies:** glibc internals (`gconv`, shlib compat, stdio lock types).
- **Integration role:** Defines core FILE/libio invariants and helper interfaces.
- **Risks/study notes:** Heavy macro indirection and ABI-preserving legacy constraints make changes high-risk.

### FILE: `sources/base-system/glibc/libio/libioP.h`
- **Purpose:** Private implementation header: vtable dispatch, internal helpers, compatibility plumbing.
- **Key symbols/config:** jump-table machinery (`_IO_JUMPS_FUNC`), vtable validation, all core hooks/prototypes, PRINTF/SCANF internal flags.
- **Dependencies:** `libio.h`, `iolibio.h`, locks, pointer guard, shlib compatibility.
- **Integration role:** Central contract for all libio source files.
- **Risks/study notes:** Security-critical vtable validation and legacy offset support; broad change impact.

### FILE: `sources/base-system/glibc/libio/memstream.c`
- **Purpose:** `open_memstream` implementation and memstream hooks.
- **Key symbols/config:** `_IO_FILE_memstream` stores `bufloc/sizeloc`; custom `_IO_mem_sync`, `_IO_mem_finish`, `_IO_mem_setbuf`, `_IO_mem_doallocate`.
- **Dependencies:** `strfile` machinery, allocation APIs, `_IO_mem_jumps`.
- **Integration role:** Growable in-memory write stream that publishes buffer on flush/close.
- **Risks/study notes:** Synchronization between write pointer and exported size/buffer is critical; handles realloc on close.

### FILE: `sources/base-system/glibc/libio/obprintf.c`
- **Purpose:** `obstack_printf`/`obstack_vprintf` via `printf_buffer`.
- **Key symbols/config:** custom flush alternates between obstack room and one-char compatibility buffer.
- **Dependencies:** `obstack.h`, `printf_buffer.h`, varargs.
- **Integration role:** Formatted output directly into obstacks.
- **Risks/study notes:** Buffer accounting/shrink logic must match obstack chunk semantics.

### FILE: `sources/base-system/glibc/libio/oldfileops.c`
- **Purpose:** GLIBC_2.0/2.1 compatibility file stream operations (`_IO_old_*`).
- **Key symbols/config:** compiled only under `SHLIB_COMPAT`; uses `_IO_USE_OLD_IO_FILE`, old `_vtable_offset` model, numerous compat symbols.
- **Dependencies:** low-level sysread/syswrite/sysseek hooks, marker/backup helpers, legacy ABI structs.
- **Integration role:** Supports binaries linked against old libio ABI.
- **Risks/study notes:** Large, stateful, and subtle mode transitions; high regression risk despite compatibility-only scope.

### FILE: `sources/base-system/glibc/libio/oldfmemopen.c`
- **Purpose:** Compatibility `fmemopen` implementation for old symbol versions.
- **Key symbols/config:** cookie-based read/write/seek/close functions with `binmode`, `maxpos`, `pos`.
- **Dependencies:** `_IO_fopencookie`, memory/string utilities, `SHLIB_COMPAT(GLIBC_2_2..2.22)`.
- **Integration role:** Preserves legacy `fmemopen` behavior for old binaries.
- **Risks/study notes:** Behavior intentionally differs from modern semantics per historical design constraints.

### FILE: `sources/base-system/glibc/libio/oldiofclose.c`
- **Purpose:** Old `fclose` symbol implementation.
- **Key symbols/config:** detects new streams (`_vtable_offset==0`) and forwards; otherwise old close path.
- **Dependencies:** old file close helpers, backup cleanup, deallocator.
- **Integration role:** ABI bridge for mixed old/new stream usage.
- **Risks/study notes:** Cross-generation stream handling is fragile and defensive.

### FILE: `sources/base-system/glibc/libio/oldiofdopen.c`
- **Purpose:** Old `fdopen` compatibility entry.
- **Key symbols/config:** mode parse, fd access-mode validation, optional `O_APPEND` setting, old FILE allocation/init.
- **Dependencies:** `fcntl`, old init/attach routines.
- **Integration role:** Legacy symbol for stream-from-fd creation.
- **Risks/study notes:** Must preserve historical append behavior and ABI struct layout.

### FILE: `sources/base-system/glibc/libio/oldiofgetpos.c`
- **Purpose:** Old `fgetpos` compatibility.
- **Key symbols/config:** uses `_IO_seekoff_unlocked(...,cur,0)`, adjusts if in backup area, enforces errno on failure.
- **Dependencies:** libio seek internals.
- **Integration role:** Legacy position-query API.
- **Risks/study notes:** Backup buffer adjustment is easy to get wrong; returns `EIO` if errno unset.

### FILE: `sources/base-system/glibc/libio/oldiofgetpos64.c`
- **Purpose:** Old `fgetpos64` compatibility variant.
- **Key symbols/config:** same pattern as `oldiofgetpos.c` with `off64_t`.
- **Dependencies:** seek internals.
- **Integration role:** Large-file legacy ABI support.
- **Risks/study notes:** Same backup-state/errno caveats.

### FILE: `sources/base-system/glibc/libio/oldiofopen.c`
- **Purpose:** Old `fopen` compatibility entry.
- **Key symbols/config:** allocates old FILE wrapper, old init/jumps, delegates `_IO_old_file_fopen`.
- **Dependencies:** old fileops setup.
- **Integration role:** Provides GLIBC_2.0 `fopen` symbol behavior.
- **Risks/study notes:** Must cleanly unlink/free on open failure to avoid leaks.

### FILE: `sources/base-system/glibc/libio/oldiofsetpos.c`
- **Purpose:** Old `fsetpos` compatibility.
- **Key symbols/config:** `_IO_seekpos_unlocked(pos, _IOS_INPUT|_IOS_OUTPUT)` with errno normalization.
- **Dependencies:** seekpos internals.
- **Integration role:** Legacy position-set API.
- **Risks/study notes:** `EIO` fallback when failure without errno.

### FILE: `sources/base-system/glibc/libio/oldiofsetpos64.c`
- **Purpose:** Old `fsetpos64` variant.
- **Key symbols/config:** same logic as `oldiofsetpos` on 64-bit position type.
- **Dependencies:** seekpos internals.
- **Integration role:** Large-file legacy ABI compatibility.
- **Risks/study notes:** Same failure/errno behavior.

### FILE: `sources/base-system/glibc/libio/oldiopopen.c`
- **Purpose:** Old `popen`/`proc_open`/`proc_close` compatibility implementation using `fork`/`execl`.
- **Key symbols/config:** old proc-file chain + lock, closes inherited popen fds in child.
- **Dependencies:** `pipe`, `fork`, `dup2`, `waitpid`.
- **Integration role:** Legacy process-stream ABI.
- **Risks/study notes:** Fork-based path has classic race/resource complexity compared with modern spawn path.

### FILE: `sources/base-system/glibc/libio/oldpclose.c`
- **Purpose:** Old `pclose` symbol.
- **Key symbols/config:** simply calls `_IO_old_fclose`.
- **Dependencies:** old fclose path.
- **Integration role:** ABI compatibility wrapper.
- **Risks/study notes:** Relies on stream vtable close hook dispatch correctness.

### FILE: `sources/base-system/glibc/libio/oldstdfiles.c`
- **Purpose:** Defines legacy `_IO_stdin_/_IO_stdout_/_IO_stderr_` and runtime selection logic.
- **Key symbols/config:** constructor `_IO_check_libio` chooses old stdfiles when linked against old libc usage marker.
- **Dependencies:** `SHLIB_COMPAT`, global stdio pointers, `_IO_list_all`.
- **Integration role:** Supports old binary startup/stdio globals.
- **Risks/study notes:** Constructor-time global pointer/vtable setup is ABI-critical.

### FILE: `sources/base-system/glibc/libio/oldtmpfile.c`
- **Purpose:** Old `tmpfile` symbol implementation.
- **Key symbols/config:** builds temp path, creates temp file, unlinks immediately, wraps with `_IO_old_fdopen("w+b")`.
- **Dependencies:** tempname helpers, unlink/close.
- **Integration role:** Legacy temp-stream API.
- **Risks/study notes:** Depends on Unix unlink-on-open-file semantics.

### FILE: `sources/base-system/glibc/libio/pclose.c`
- **Purpose:** Modern `pclose` symbol (`GLIBC_2_1`).
- **Key symbols/config:** `__new_pclose` delegates to `_IO_new_fclose`; versioned symbol export.
- **Dependencies:** new fclose path.
- **Integration role:** Standard pclose entrypoint for current ABI.
- **Risks/study notes:** Assumes FILE close hook resolves proc close when stream came from popen.

### FILE: `sources/base-system/glibc/libio/peekc.c`
- **Purpose:** Locked `_IO_peekc` implementation.
- **Key symbols/config:** `_IO_peekc_locked` wraps `_IO_peekc_unlocked` with lock/check.
- **Dependencies:** libio lock/check macros.
- **Integration role:** Thread-safe peek primitive when `_IO_MTSAFE_IO`.
- **Risks/study notes:** Minimal wrapper; correctness depends on unlocked macro behavior.

### FILE: `sources/base-system/glibc/libio/putc.c`
- **Purpose:** `_IO_putc` and public `putc` wrapper with optional lock elision.
- **Key symbols/config:** `_IO_need_lock` fast path to unlocked putc.
- **Dependencies:** lock macros, `_IO_putc_unlocked`.
- **Integration role:** Core narrow character output function.
- **Risks/study notes:** Lock policy tied to stream `_flags2` state.

### FILE: `sources/base-system/glibc/libio/putc_u.c`
- **Purpose:** `__putc_unlocked`/`putc_unlocked`.
- **Key symbols/config:** direct `_IO_putc_unlocked` after `CHECK_FILE`.
- **Dependencies:** libio macros.
- **Integration role:** unlocked output API binding.
- **Risks/study notes:** Caller is responsible for synchronization.

### FILE: `sources/base-system/glibc/libio/putchar.c`
- **Purpose:** `putchar` implementation via `stdout`.
- **Key symbols/config:** explicit lock/unlocked putc call.
- **Dependencies:** global `stdout`.
- **Integration role:** standard single-char stdout output.
- **Risks/study notes:** Non-MT builds alias `putchar_unlocked` to same function.

### FILE: `sources/base-system/glibc/libio/putchar_u.c`
- **Purpose:** `putchar_unlocked` implementation.
- **Key symbols/config:** `CHECK_FILE(stdout)` then `_IO_putc_unlocked`.
- **Dependencies:** global stdout and unlocked macro.
- **Integration role:** unlocked stdout char output.
- **Risks/study notes:** no locking guarantees.

### FILE: `sources/base-system/glibc/libio/putwc.c`
- **Purpose:** `putwc` locked wide-char output.
- **Key symbols/config:** wraps `_IO_putwc_unlocked`.
- **Dependencies:** wide libio internals.
- **Integration role:** standard wide-char stream output.
- **Risks/study notes:** Requires proper stream orientation management elsewhere.

### FILE: `sources/base-system/glibc/libio/putwc_u.c`
- **Purpose:** `putwc_unlocked`.
- **Key symbols/config:** direct unlocked wide put operation.
- **Dependencies:** wide libio internals.
- **Integration role:** unlocked wide output API.
- **Risks/study notes:** synchronization left to caller.

### FILE: `sources/base-system/glibc/libio/putwchar.c`
- **Purpose:** `putwchar` (wide char to `stdout`) with locking.
- **Key symbols/config:** uses `_IO_putwc_unlocked` under `stdout` lock.
- **Dependencies:** global stdout.
- **Integration role:** wide stdout convenience API.
- **Risks/study notes:** same orientation caveat as other wide output calls.

### FILE: `sources/base-system/glibc/libio/putwchar_u.c`
- **Purpose:** `putwchar_unlocked`.
- **Key symbols/config:** direct `_IO_putwc_unlocked` on `stdout`.
- **Dependencies:** libio macros.
- **Integration role:** unlocked wide stdout output.
- **Risks/study notes:** no locking.

### FILE: `sources/base-system/glibc/libio/rewind.c`
- **Purpose:** `rewind` implementation.
- **Key symbols/config:** `_IO_rewind` macro (seek to 0), then `_IO_clearerr`.
- **Dependencies:** libio seek macros.
- **Integration role:** standard stream reset API.
- **Risks/study notes:** no return value; errors are only reflected in stream state.

### FILE: `sources/base-system/glibc/libio/setbuf.c`
- **Purpose:** `setbuf` wrapper.
- **Key symbols/config:** delegates to `_IO_setbuffer(fp, buf, BUFSIZ)`.
- **Dependencies:** `_IO_setbuffer`.
- **Integration role:** legacy/simple buffering API.
- **Risks/study notes:** fixed size semantics by design.

### FILE: `sources/base-system/glibc/libio/setlinebuf.c`
- **Purpose:** `setlinebuf` wrapper.
- **Key symbols/config:** calls `_IO_setvbuf(stream, NULL, 1, 0)` (`_IOLBF`).
- **Dependencies:** `_IO_setvbuf`.
- **Integration role:** convenience line-buffering API.
- **Risks/study notes:** depends on mode constant value and `_IO_setvbuf` behavior.

### FILE: `sources/base-system/glibc/libio/stdfiles.c`
- **Purpose:** Defines current `_IO_2_1_stdin_/stdout/stderr` and `_IO_list_all`.
- **Key symbols/config:** `FILEBUF_LITERAL` init, per-stream `_IO_wide_data`, constructor fixes `_prevchain`.
- **Dependencies:** `libioP.h`, optional locks under `_IO_MTSAFE_IO`.
- **Integration role:** process-global default stdio objects.
- **Risks/study notes:** Static/constructor initialization order is critical.

### FILE: `sources/base-system/glibc/libio/stdio.c`
- **Purpose:** Binds public `stdin/stdout/stderr` pointers to `_IO_2_1_*` objects.
- **Key symbols/config:** `libio_static_fn_required` references to keep functions linked in static builds.
- **Dependencies:** `libioP.h`, `stdio.h`.
- **Integration role:** user-visible stdio globals for glibc.
- **Risks/study notes:** Global symbol definitions must stay ABI-stable.

### FILE: `sources/base-system/glibc/libio/stdio.h`
- **Purpose:** Full glibc `<stdio.h>` public API declarations/macros.
- **Key symbols/config:** feature-test-controlled declarations, type defs, redirections, fortify hooks, POSIX/GNU extensions.
- **Dependencies:** many bits headers (`types`, `stdio_lim`, redirects, fortify).
- **Integration role:** primary user-facing stdio contract atop libio.
- **Risks/study notes:** Extremely ABI/API sensitive; feature macro combinations alter symbol exposure/redirects.

### FILE: `sources/base-system/glibc/libio/strfile.h`
- **Purpose:** Internal helpers/types for string-backed FILE objects.
- **Key symbols/config:** `_IO_strfile`, `_IO_str_fields`, inline `_IO_strfile_read/_readw`.
- **Dependencies:** `libioP.h`.
- **Integration role:** Enables scanf/printf and other routines to treat strings as FILE streams.
- **Risks/study notes:** ABI-preserved unused alloc/free fields remain for compatibility.

### FILE: `sources/base-system/glibc/libio/strops.c`
- **Purpose:** Core string-stream operations: init, overflow/underflow, seekoff, finish.
- **Key symbols/config:** `_IO_str_init_static_internal`, `_IO_str_overflow`, `_IO_str_underflow`, `_IO_str_seekoff`, `_IO_str_finish`.
- **Dependencies:** `strfile.h`, memory/string ops, libio buffer pointer invariants.
- **Integration role:** Backend for string FILEs (`sscanf`, memstream-like paths, etc.).
- **Risks/study notes:** Buffer growth and pointer rebasing are delicate; `_IO_USER_BUF` limits reallocation paths.

### FILE: `sources/base-system/glibc/libio/swprintf.c`
- **Purpose:** `swprintf` wrapper over `__vswprintf_internal`.
- **Key symbols/config:** varargs handling; `ldbl_strong_alias`.
- **Dependencies:** wide printf internals.
- **Integration role:** wide formatted output public API.
- **Risks/study notes:** correctness delegated almost entirely to shared internal formatter.

### FILE: `sources/base-system/glibc/libio/swscanf.c`
- **Purpose:** Deprecated `swscanf` implementation using wide string FILE wrapper.
- **Key symbols/config:** forces deprecated scanf mode, uses `_IO_strfile_readw` + `__vfwscanf_internal`.
- **Dependencies:** `strfile.h`, varargs.
- **Integration role:** compatibility wide scanning frontend.
- **Risks/study notes:** depends on deprecated scanf semantics and proper temporary wide stream cleanup.

### FILE: `sources/base-system/glibc/libio/test-fmemopen.c`
- **Purpose:** Regression/behavior test for `fmemopen`.
- **Key symbols/config:** checks invalid mode handling (`EINVAL`), huge allocation failure (`ENOMEM`), ENOSPC on flush after overwrite.
- **Dependencies:** stdio, errno, `mtrace`, test skeleton.
- **Integration role:** guards `fmemopen` contract and bugfixes (e.g., BZ18820 path).
- **Risks/study notes:** mixes functional checks and memory-tracing expectations.

### FILE: `sources/base-system/glibc/libio/test-fputs-unbuffered-full.c`
- **Purpose:** Regression test (BZ 20632) for `fputs`/`fputws` on unbuffered `/dev/full`.
- **Key symbols/config:** template controlled by `WIDE`; expects `EOF` + `ENOSPC` repeatedly.
- **Dependencies:** support test framework, `/dev/full`, allocator sanity checks.
- **Integration role:** ensures output failure path does not corrupt internal state.
- **Risks/study notes:** relies on `/dev/full` availability/behavior.

### FILE: `sources/base-system/glibc/libio/test-fputws-unbuffered-full.c`
- **Purpose:** Wide-char instantiation of previous test.
- **Key symbols/config:** `#define WIDE 1` then include shared test body.
- **Dependencies:** same as shared test source.
- **Integration role:** coverage parity for wide output path.
- **Risks/study notes:** inherits shared test assumptions.

### FILE: `sources/base-system/glibc/libio/test-freopen.c`
- **Purpose:** Functional test for `freopen` with narrow then wide writes.
- **Key symbols/config:** writes MB then reopens append/read+write and writes WC text.
- **Dependencies:** stdio, `mtrace`, wchar.
- **Integration role:** validates stream reopening/orientation interactions.
- **Risks/study notes:** argv-dependent test file path; failure output uses `%m`.

### FILE: `sources/base-system/glibc/libio/test-freopen.sh`
- **Purpose:** Shell driver for `test-freopen`.
- **Key symbols/config:** runs test binary and `cmp`s expected 2-line output.
- **Dependencies:** POSIX shell tools.
- **Integration role:** harness glue for automated verification.
- **Risks/study notes:** strict `set -e`; assumes paths/arguments from build harness.

### FILE: `sources/base-system/glibc/libio/tst-asprintf-null.c`
- **Purpose:** Tests that `asprintf` sets output pointer to `NULL` on failure.
- **Key symbols/config:** overflow/huge width case and forced `ENOMEM` via `RLIMIT_AS`.
- **Dependencies:** support/check, rlimit APIs.
- **Integration role:** fortifies API failure contract correctness.
- **Risks/study notes:** platform/resource-limit behavior can affect determinism.

### FILE: `sources/base-system/glibc/libio/tst-atime.c`
- **Purpose:** Verifies read via stdio updates file atime.
- **Key symbols/config:** creates temp file, checks `st_atime` before/after `fgetc`, handles `ST_NOATIME`.
- **Dependencies:** fs/stat/statvfs, test skeleton helpers.
- **Integration role:** integration test for kernel/filesystem-visible stdio read effects.
- **Risks/study notes:** time granularity and mount options can influence outcomes.

### FILE: `sources/base-system/glibc/libio/tst-bz22415.c`
- **Purpose:** Regression test for backup-buffer handling with `setvbuf` static buffers (BZ22415).
- **Key symbols/config:** exercises `ungetc`/`ungetwc`, `fseek`, read/write mode transitions with user buffer.
- **Dependencies:** support/check, temp file helpers, mtrace.
- **Integration role:** protects against invalid free/use-after-free in backup-buffer transitions.
- **Risks/study notes:** specifically targets narrow and wide paths; static buffer ownership semantics are central.

