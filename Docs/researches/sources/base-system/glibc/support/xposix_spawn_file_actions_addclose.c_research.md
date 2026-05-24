# Research: sources/base-system/glibc/support/xposix_spawn_file_actions_addclose.c

Source group: `group-002615-4318a61da419`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/support/tst-support_format_nss.c`
- **Purpose:** Regression tests for `support_format_*` NSS formatting helpers across passwd/group/shadow/netdb/RPC/address-family/addrinfo structures.
- **Important symbols/config:** `test_format_*` functions, `support_check_nss`, expected exact multiline strings; includes edge cases (unknown AF, invalid `h_errno`, empty member lists, `EAI_NONAME`).
- **Dependencies/integration:** `support/format_nss.h`, `support/check_nss.h`, libc NSS structs from `<pwd.h>`, `<grp.h>`, `<netdb.h>`, etc.; integrated via `support/test-driver.c`.
- **Risks/study notes:** Very output-format sensitive (newline/order stability). Helps detect ABI/pretty-printer drift in test diagnostics.

### `sources/base-system/glibc/support/tst-support_fuse.c`
- **Purpose:** End-to-end test scaffold for FUSE-backed filesystem behavior used by glibc tests.
- **Important symbols/config:** `fuse_thread` request loop; explicit handling for `LOOKUP/OPEN/GETATTR/READ/WRITE/CREATE/MKDIR/READLINK`; node IDs (`NODE_FILE`, `NODE_NEW`, etc.); forget filtering.
- **Dependencies/integration:** `support/fuse.h`, many `x*` wrappers (`xopen`, `xstatx`, `xmkdir`, `xreadlink`), dirent wrappers; runs mount/unmount lifecycle in `do_test`.
- **Risks/study notes:** Linux/FUSE environment dependency; protocol-order assumptions can be brittle; useful reference for expected kernel<->FUSE opcode flows.

### `sources/base-system/glibc/support/tst-support_quote_blob.c`
- **Purpose:** Validates byte-blob escaping (`support_quote_blob`).
- **Important symbols/config:** Tests empty length, shell-sensitive chars, alnum pass-through, control/non-printable octal escapes, embedded NUL behavior.
- **Dependencies/integration:** `support/support.h`, `support/check.h`, string compare assertions.
- **Risks/study notes:** Encodes precise escaping contract for diagnostics/logging; typo in macro name (`DIGTS`) is harmless.

### `sources/base-system/glibc/support/tst-support_quote_blob_wide.c`
- **Purpose:** Wide-char variant tests for `support_quote_blob_wide`.
- **Important symbols/config:** Macro concat for wide alnum corpus; verifies `\x{...}` style escapes for non-ASCII wide code points and NUL handling.
- **Dependencies/integration:** Same pattern as narrow blob test, with wide string literals.
- **Risks/study notes:** Ensures wchar formatting is deterministic across locales/arch widths.

### `sources/base-system/glibc/support/tst-support_quote_string.c`
- **Purpose:** Tests string escaping helper `support_quote_string`.
- **Important symbols/config:** Empty/single-char behavior, shell quotes/backslashes escaping, printable pass-through, control-byte escaping.
- **Dependencies/integration:** `support/support.h` + `TEST_COMPARE/strcmp`.
- **Risks/study notes:** Contract differs from blob variant by implicit NUL-terminated semantics.

### `sources/base-system/glibc/support/tst-support_readdir.c`
- **Purpose:** Validates `support_readdir` abstraction across supported operation modes.
- **Important symbols/config:** Iterates `enum support_readdir_op`; checks inode/off/type/name against `readdir64` reference; tests `support_readdir_offset_width`.
- **Dependencies/integration:** `support/readdir.h`, `xopendir/xreaddir64/xdup2`.
- **Risks/study notes:** Error injection via replacing `dirfd` with `/dev/null` is strong negative-path coverage.

### `sources/base-system/glibc/support/tst-support_record_failure-2.sh`
- **Purpose:** Shell harness testing failure-recording behavior with/without `--direct`.
- **Important symbols/config:** `run_test`, `different_status`; asserts exact stdout and exit codes for `--status`, `--test-verify`, `--test-verify-exit`.
- **Dependencies/integration:** Executes compiled `tst-support_record_failure` via provided test runner prefixes/env.
- **Risks/study notes:** Exact output matching is fragile to message text/line changes.

### `sources/base-system/glibc/support/tst-support_record_failure.c`
- **Purpose:** Tests shared failure state API (`support_record_failure`, `support_report_failure`, reset/barrier semantics).
- **Important symbols/config:** CLI options (`--status`, `--test-verify`, `--test-verify-exit`), `check_failure_reporting`, subprocess propagation via `xfork/xwaitpid`.
- **Dependencies/integration:** `support/test-driver.h` command-line hooks (`CMDLINE_OPTIONS`, `CMDLINE_PROCESS`), `support/check.h`.
- **Risks/study notes:** Self-tests framework behavior; comments mention old script name (`tst-support_report_failure-2.sh`)—likely historical.

### `sources/base-system/glibc/support/tst-support_spawn_wrap.c`
- **Purpose:** Verifies `support_spawn_wrap` argument/env/ld.so wrapping behavior.
- **Important symbols/config:** `prepare` recursion gate (`recurse` env/flag), `test_subprocess` argument checks, `test_iconv` real subprocess I/O conversion test.
- **Dependencies/integration:** `support/spawn` + capture-subprocess helpers + `xspawn` wrappers; uses `/proc/self/exe` and `support_objdir_elf_ldso`.
- **Risks/study notes:** Linux/procfs and tool availability assumptions; typo in message `"default envvironment"` is cosmetic.

### `sources/base-system/glibc/support/tst-test_compare.c`
- **Purpose:** Golden-output test for `TEST_COMPARE` numeric diagnostics.
- **Important symbols/config:** Failing comparisons in subprocess at fixed lines; validates signed/unsigned width formatting and bitfield comparisons.
- **Dependencies/integration:** `support_capture_subprocess`, `support_record_failure_reset`.
- **Risks/study notes:** Extremely line-number/string sensitive; intentional failures must stay at annotated lines.

### `sources/base-system/glibc/support/tst-test_compare_blob.c`
- **Purpose:** Golden-output test for `TEST_COMPARE_BLOB`.
- **Important symbols/config:** Covers length mismatch, byte mismatch, NULL vs non-NULL cases; expected hexdump text asserted verbatim.
- **Dependencies/integration:** capture-subprocess framework and failure reset.
- **Risks/study notes:** Formatting changes in blob printer will break test even if semantics unchanged.

### `sources/base-system/glibc/support/tst-test_compare_string.c`
- **Purpose:** Golden-output test for `TEST_COMPARE_STRING`.
- **Important symbols/config:** Exercises NULL, length mismatch, differing content; verifies emitted byte dumps.
- **Dependencies/integration:** same subprocess capture pattern.
- **Risks/study notes:** Hard-codes exact output lines and file line numbers.

### `sources/base-system/glibc/support/tst-test_compare_string_wide.c`
- **Purpose:** Golden-output test for `TEST_COMPARE_STRING_WIDE`.
- **Important symbols/config:** Wide-char variants of NULL/mismatch tests; validates wide-character count and dump formatting.
- **Dependencies/integration:** subprocess capture + reset.
- **Risks/study notes:** Dependent on stable wide-string formatting implementation.

### `sources/base-system/glibc/support/tst-timespec.c`
- **Purpose:** Broad table-driven tests for `support_timespec_ns`, `support_timespec_normalize`, and `support_timespec_check_in_range`.
- **Important symbols/config:** Large case arrays (`ns_cases`, `norm_cases`, `check_cases`), saturation boundaries at `TIME_T_MIN/MAX`, precision-bound tests.
- **Dependencies/integration:** `support/timespec.h`, `intprops.h`, `TEST_COMPARE`.
- **Risks/study notes:** Good boundary oracle; some tests rely on floating-point precision edge behavior.

### `sources/base-system/glibc/support/tst-xdirent.c`
- **Purpose:** Compile/runtime smoke test for dirent wrappers in `xdirent.h`.
- **Important symbols/config:** `xopendir/xreaddir/xreaddir64/xreaddir_r/xreaddir64_r`; deprecation warnings suppressed via `libc-diag` macros.
- **Dependencies/integration:** `support/xdirent.h`, `support/check.h`.
- **Risks/study notes:** Assumes `"."` is first entry, which is typical but filesystem-dependent.

### `sources/base-system/glibc/support/tst-xreadlink.c`
- **Purpose:** Stress-test `xreadlink` over growing symlink target lengths.
- **Important symbols/config:** Loop until `ENAMETOOLONG`, random target generation, strict roundtrip compare, temp-file bookkeeping.
- **Dependencies/integration:** temp directory utilities, `xunlink`, `xopen/xclose`.
- **Risks/study notes:** Potentially slow; randomness not seeded but only content equality matters.

### `sources/base-system/glibc/support/tst-xsigstack.c`
- **Purpose:** Verifies alternate signal stack wrappers (`xalloc_sigstack` etc.) actually run handlers on alt stack.
- **Important symbols/config:** `SA_ONSTACK` handler captures local var address; checks address range within allocated stack.
- **Dependencies/integration:** `support/xsignal.h`, `sigaction`, `raise`.
- **Risks/study notes:** Signal/stack behavior can vary under sanitizers or unusual kernels.

### `sources/base-system/glibc/support/tty.h`
- **Purpose:** Declares `support_openpty` helper.
- **Important symbols/config:** Out-params for master/slave FDs and optional allocated slave path; optional termios/winsize initialization.
- **Dependencies/integration:** Used by pseudo-terminal related tests; failure is fatal by contract.
- **Risks/study notes:** Ownership rule (`a_name` malloc/free) is explicit and important.

### `sources/base-system/glibc/support/write_message.c`
- **Purpose:** Async-safe-ish utility to write message to stdout while preserving `errno`.
- **Important symbols/config:** Saves/restores `errno`, uses raw `write(STDOUT_FILENO, ...)`, ignores write result.
- **Dependencies/integration:** Used in low-level error paths (e.g., signal/pthread-sigmask wrappers).
- **Risks/study notes:** Partial writes ignored intentionally; only for short diagnostic messages.

### `sources/base-system/glibc/support/xaccept.c`
- **Purpose:** Fail-fast wrapper for `accept`.
- **Important symbols/config:** `xaccept(fd, sa, salen)` returns client fd or `FAIL_EXIT1`.
- **Dependencies/integration:** `xsocket.h`, `support/check.h`.
- **Risks/study notes:** No EINTR retry; caller gets immediate test failure.

### `sources/base-system/glibc/support/xaccept4.c`
- **Purpose:** Fail-fast wrapper for `accept4`.
- **Important symbols/config:** Preserves `flags` in error message.
- **Dependencies/integration:** socket wrapper suite.
- **Risks/study notes:** Same fail-fast/no-retry semantics as `xaccept`.

### `sources/base-system/glibc/support/xasprintf.c`
- **Purpose:** Checked variadic formatting allocator.
- **Important symbols/config:** `vasprintf` failure => `FAIL_EXIT1`.
- **Dependencies/integration:** central convenience in many tests.
- **Risks/study notes:** Guarantees non-NULL result or process exit.

### `sources/base-system/glibc/support/xbind.c`
- **Purpose:** Checked `bind`.
- **Important symbols/config:** Includes `sa_family` in failure text.
- **Dependencies/integration:** socket wrappers.
- **Risks/study notes:** Fatal on transient/system errors; no recovery path.

### `sources/base-system/glibc/support/xcalloc.c`
- **Purpose:** Checked `calloc` with OOM reporting.
- **Important symbols/config:** Calls `oom_error("calloc", n*s)`.
- **Dependencies/integration:** `support/support.h` memory helpers.
- **Risks/study notes:** `n*s` size report can overflow (diagnostic only).

### `sources/base-system/glibc/support/xchdir.c`
- **Purpose:** Checked `chdir`.
- **Important symbols/config:** Fails with path context.
- **Dependencies/integration:** xunistd wrapper set.
- **Risks/study notes:** Fatal behavior simplifies tests but prevents fallback.

### `sources/base-system/glibc/support/xchmod.c`
- **Purpose:** Checked `chmod`.
- **Important symbols/config:** prints mode as decimal (`%d`) in failure.
- **Dependencies/integration:** xunistd wrappers.
- **Risks/study notes:** Decimal mode formatting is less readable than octal.

### `sources/base-system/glibc/support/xchroot.c`
- **Purpose:** Checked `chroot`.
- **Important symbols/config:** Direct fatal wrapper.
- **Dependencies/integration:** privileged/containerized test scenarios.
- **Risks/study notes:** Requires privileges; typically used in controlled tests.

### `sources/base-system/glibc/support/xclock_gettime.c`
- **Purpose:** Checked `clock_gettime`.
- **Important symbols/config:** `xclock_gettime(clockid, ts)` exits on error.
- **Dependencies/integration:** `xtime.h` API, reused by `xclock_now`.
- **Risks/study notes:** Standard fail-fast utility.

### `sources/base-system/glibc/support/xclock_gettime_time64.c`
- **Purpose:** Time64 redirect wrapper for non-64-bit `time_t` builds.
- **Important symbols/config:** Macro remaps to `__clock_gettime64`, includes shared implementation file.
- **Dependencies/integration:** compile-time compatibility layer.
- **Risks/study notes:** Include-based code reuse requires macro hygiene.

### `sources/base-system/glibc/support/xclock_settime.c`
- **Purpose:** Checked `clock_settime` gated by explicit env opt-in.
- **Important symbols/config:** requires `GLIBC_TEST_ALLOW_TIME_SETTING`; otherwise `FAIL_UNSUPPORTED`.
- **Dependencies/integration:** `xtime.h` and test environment policy.
- **Risks/study notes:** Protects host clock from accidental test mutation.

### `sources/base-system/glibc/support/xclock_settime_time64.c`
- **Purpose:** Time64 redirect for `xclock_settime` on 32-bit `time_t` ABIs.
- **Important symbols/config:** remaps to `__clock_settime64`.
- **Dependencies/integration:** shared source inclusion.
- **Risks/study notes:** Same macro include caveats as gettime variant.

### `sources/base-system/glibc/support/xclone.c`
- **Purpose:** Linux-only helper for raw `clone` invocation with stack-growth handling.
- **Important symbols/config:** `_STACK_GROWS_DOWN/UP` branches; wrapper returns child PID or exits.
- **Dependencies/integration:** `xsched.h`, `stackinfo.h`.
- **Risks/study notes:** Arch-dependent stack semantics; only built on Linux.

### `sources/base-system/glibc/support/xclose.c`
- **Purpose:** Checked `close`, ignoring `EINTR`.
- **Important symbols/config:** fails on other close errors.
- **Dependencies/integration:** core fd-management helper.
- **Risks/study notes:** Deliberate POSIX close-on-EINTR policy choice.

### `sources/base-system/glibc/support/xclosedir.c`
- **Purpose:** Checked `closedir`.
- **Important symbols/config:** direct fatal wrapper.
- **Dependencies/integration:** paired with `xopendir`.
- **Risks/study notes:** none beyond fail-fast behavior.

### `sources/base-system/glibc/support/xconnect.c`
- **Purpose:** Checked `connect`.
- **Important symbols/config:** includes fd and address family on failure.
- **Dependencies/integration:** socket wrapper suite.
- **Risks/study notes:** no retry/backoff; intended for deterministic tests.

### `sources/base-system/glibc/support/xcopy_file_range.c`
- **Purpose:** Checked wrapper around `support_copy_file_range`.
- **Important symbols/config:** exits if returned `-1`, otherwise returns copied bytes.
- **Dependencies/integration:** `support_copy_file_range` portability helper.
- **Risks/study notes:** message has trailing newline; semantics delegated to support helper.

### `sources/base-system/glibc/support/xdirent.h`
- **Purpose:** Inline checked wrappers for dirent APIs.
- **Important symbols/config:** `xopendir/xfdopendir/xclosedir`; inline `xreaddir/xreaddir64`; deprecated `xreaddir_r/xreaddir64_r`; helper hooks `support_readdir_check` and `support_readdir_r_check`.
- **Dependencies/integration:** `errno` preservation and diagnostics via support helpers.
- **Risks/study notes:** Deprecated `readdir_r` support retained for legacy tests.

### `sources/base-system/glibc/support/xdlfcn.c`
- **Purpose:** Checked dynamic-linker helpers (`dlopen/dlsym/dlvsym/dlclose`).
- **Important symbols/config:** clears `dlerror()` before symbol lookups; allows legitimate NULL symbol values.
- **Dependencies/integration:** `xdlfcn.h`, test plugins/DSO tests.
- **Risks/study notes:** Correctly handles ambiguous NULL from `dlsym`.

### `sources/base-system/glibc/support/xdlfcn.h`
- **Purpose:** Public header for checked DSO APIs.
- **Important symbols/config:** declares `xdlopen`, `xdlmopen`, `xdlsym`, `xdlvsym`, `xdlclose`.
- **Dependencies/integration:** included by tests needing loader operations.
- **Risks/study notes:** Guard macro name (`SUPPORT_DLOPEN_H`) is generic but consistent internally.

### `sources/base-system/glibc/support/xdlmopen.c`
- **Purpose:** Checked wrapper for namespace-aware `dlmopen`.
- **Important symbols/config:** fatal on NULL with `dlerror` message.
- **Dependencies/integration:** complements `xdlfcn.c`.
- **Risks/study notes:** Requires platform loader support for `dlmopen`.

### `sources/base-system/glibc/support/xdup.c`
- **Purpose:** Checked `dup`.
- **Important symbols/config:** returns new fd or exits.
- **Dependencies/integration:** xunistd fd utility set.
- **Risks/study notes:** simple fail-fast utility.

### `sources/base-system/glibc/support/xdup2.c`
- **Purpose:** Checked `dup2`.
- **Important symbols/config:** no return value, exits on error.
- **Dependencies/integration:** used heavily in FD redirection tests.
- **Risks/study notes:** none beyond fail-fast policy.

### `sources/base-system/glibc/support/xfchmod.c`
- **Purpose:** Checked `fchmod`.
- **Important symbols/config:** mode printed in octal (`0%o`).
- **Dependencies/integration:** xunistd wrapper.
- **Risks/study notes:** standard wrapper behavior.

### `sources/base-system/glibc/support/xfclose.c`
- **Purpose:** Strong checked `fclose` with pre-close error and flush checks.
- **Important symbols/config:** checks `ferror`, then `fflush`, then `fclose`.
- **Dependencies/integration:** stdio wrapper family; used by memstream helper.
- **Risks/study notes:** stricter than raw `fclose`; can surface latent stream errors earlier.

### `sources/base-system/glibc/support/xfdopendir.c`
- **Purpose:** Checked `fdopendir`.
- **Important symbols/config:** returns `DIR*` or exits.
- **Dependencies/integration:** dirent wrapper suite.
- **Risks/study notes:** transfers fd ownership to DIR on success (standard libc behavior).

### `sources/base-system/glibc/support/xfgets.c`
- **Purpose:** Checked `fgets`.
- **Important symbols/config:** only fails on `ferror`; EOF returns NULL normally.
- **Dependencies/integration:** stdio wrappers.
- **Risks/study notes:** caller still must handle EOF/null case.

### `sources/base-system/glibc/support/xfmemopen.c`
- **Purpose:** Checked `fmemopen`.
- **Important symbols/config:** includes mode string in failure message.
- **Dependencies/integration:** stdio wrappers for in-memory file tests.
- **Risks/study notes:** mode-specific behavior still caller responsibility.

### `sources/base-system/glibc/support/xfopen.c`
- **Purpose:** Checked `fopen`.
- **Important symbols/config:** path+mode included in diagnostics.
- **Dependencies/integration:** foundational stdio test helper.
- **Risks/study notes:** no retries; direct fail-fast.

### `sources/base-system/glibc/support/xfork.c`
- **Purpose:** Checked `fork`.
- **Important symbols/config:** returns PID or exits.
- **Dependencies/integration:** process-control wrappers.
- **Risks/study notes:** none beyond normal fork constraints.

### `sources/base-system/glibc/support/xfread.c`
- **Purpose:** “Read exactly N items” checked wrapper around `fread`.
- **Important symbols/config:** loops until `nmemb` read; errors only if `ferror`.
- **Dependencies/integration:** stdio wrappers.
- **Risks/study notes:** If EOF before completion and no error, loop can stall (`ret==0`, `ferror==0`).

### `sources/base-system/glibc/support/xfreopen.c`
- **Purpose:** Checked `freopen`.
- **Important symbols/config:** same diagnostics style as `xfopen`.
- **Dependencies/integration:** stdio wrappers.
- **Risks/study notes:** stream replacement semantics unchanged.

### `sources/base-system/glibc/support/xftruncate.c`
- **Purpose:** Checked `ftruncate64`.
- **Important symbols/config:** takes `long long` length.
- **Dependencies/integration:** xunistd wrappers.
- **Risks/study notes:** 64-bit specific syscall variant; portability tied to glibc interfaces.

### `sources/base-system/glibc/support/xgetline.c`
- **Purpose:** Checked `getline` with EOF-as-zero-byte return convention.
- **Important symbols/config:** validates `ferror/feof` consistency; returns `0` on EOF else positive length.
- **Dependencies/integration:** stdio wrappers.
- **Risks/study notes:** wrapper changes raw `getline` API shape (`ssize_t` -> `size_t` with EOF=0).

### `sources/base-system/glibc/support/xgetpeername.c`
- **Purpose:** Checked `getpeername`.
- **Important symbols/config:** fatal on nonzero return.
- **Dependencies/integration:** socket wrappers.
- **Risks/study notes:** caller must size `sockaddr` correctly.

### `sources/base-system/glibc/support/xgetsockname.c`
- **Purpose:** Checked `getsockname`.
- **Important symbols/config:** direct fail-fast.
- **Dependencies/integration:** socket wrappers.
- **Risks/study notes:** none special.

### `sources/base-system/glibc/support/xlisten.c`
- **Purpose:** Checked `listen`.
- **Important symbols/config:** reports fd/backlog on failure.
- **Dependencies/integration:** socket wrappers.
- **Risks/study notes:** backlog semantics remain kernel-defined.

### `sources/base-system/glibc/support/xlseek.c`
- **Purpose:** Checked `lseek64`.
- **Important symbols/config:** returns new offset `long long`.
- **Dependencies/integration:** xunistd wrappers.
- **Risks/study notes:** large-file behavior explicit.

### `sources/base-system/glibc/support/xmalloc.c`
- **Purpose:** Checked `malloc`.
- **Important symbols/config:** OOM => `oom_error("malloc", n)`.
- **Dependencies/integration:** foundational allocation utility.
- **Risks/study notes:** ensures tests abort instead of propagating NULL.

### `sources/base-system/glibc/support/xmemstream.c`
- **Purpose:** Checked lifecycle helpers for `open_memstream`.
- **Important symbols/config:** `xopen_memstream` zero-inits struct and preserves caller `errno`; `xfclose_memstream` closes stream.
- **Dependencies/integration:** `xmemstream.h`, `xfclose`.
- **Risks/study notes:** caller must free `stream->buffer` after close.

### `sources/base-system/glibc/support/xmemstream.h`
- **Purpose:** Declares `struct xmemstream` and open/close wrappers.
- **Important symbols/config:** fields: `FILE *out`, `char *buffer`, `size_t length`.
- **Dependencies/integration:** used by tests that need capture-to-memory output.
- **Risks/study notes:** explicit ownership contract for `buffer`.

### `sources/base-system/glibc/support/xmkdir.c`
- **Purpose:** Checked `mkdir`.
- **Important symbols/config:** mode printed as octal.
- **Dependencies/integration:** xunistd wrappers.
- **Risks/study notes:** fail-fast only.

### `sources/base-system/glibc/support/xmkdirp.c`
- **Purpose:** Recursive checked equivalent of `mkdir -p`.
- **Important symbols/config:** early-return on empty path/existing dir; recursive parent creation via `xstrndup`.
- **Dependencies/integration:** `stat`, `mkdir`, `xmkdirp` recursion.
- **Risks/study notes:** recursive depth tied to path depth; handles repeated slashes.

### `sources/base-system/glibc/support/xmkfifo.c`
- **Purpose:** Checked `mkfifo`.
- **Important symbols/config:** reports path/mode on error.
- **Dependencies/integration:** xunistd wrappers.
- **Risks/study notes:** filesystem permission/umask effects external.

### `sources/base-system/glibc/support/xmmap.c`
- **Purpose:** Checked `mmap` helper using offset 0.
- **Important symbols/config:** fatal on `MAP_FAILED`, detailed prot/flags in message.
- **Dependencies/integration:** memory-mapping tests.
- **Risks/study notes:** fixed-offset helper; not suitable for nonzero offsets.

### `sources/base-system/glibc/support/xmprotect.c`
- **Purpose:** Checked `mprotect`.
- **Important symbols/config:** reports address/length/prot.
- **Dependencies/integration:** memory-protection tests.
- **Risks/study notes:** fail-fast only.

### `sources/base-system/glibc/support/xmunmap.c`
- **Purpose:** Checked `munmap`.
- **Important symbols/config:** reports length on failure.
- **Dependencies/integration:** mmap lifecycle helpers.
- **Risks/study notes:** none beyond standard API constraints.

### `sources/base-system/glibc/support/xnewlocale.c`
- **Purpose:** Checked `newlocale`.
- **Important symbols/config:** returns `locale_t`, fails on null.
- **Dependencies/integration:** locale-related tests.
- **Risks/study notes:** failure message includes raw pointer for `base`.

### `sources/base-system/glibc/support/xopen.c`
- **Purpose:** Checked `open64`.
- **Important symbols/config:** path/flags/mode diagnostic.
- **Dependencies/integration:** core file descriptor opener for tests.
- **Risks/study notes:** always uses `open64` path.

### `sources/base-system/glibc/support/xopendir.c`
- **Purpose:** Checked `opendir`.
- **Important symbols/config:** reports failing path.
- **Dependencies/integration:** dirent wrappers.
- **Risks/study notes:** none special.

### `sources/base-system/glibc/support/xpipe.c`
- **Purpose:** Checked `pipe`.
- **Important symbols/config:** fills `fds[2]` or exits.
- **Dependencies/integration:** process/subprocess I/O tests.
- **Risks/study notes:** no `pipe2` flags support here.

### `sources/base-system/glibc/support/xpoll.c`
- **Purpose:** Checked `poll`.
- **Important symbols/config:** returns count, exits on `<0`.
- **Dependencies/integration:** socket/event loop tests.
- **Risks/study notes:** caller handles timeout/ready semantics.

### `sources/base-system/glibc/support/xposix_memalign.c`
- **Purpose:** Checked `posix_memalign`.
- **Important symbols/config:** on nonzero return sets `errno=ret` then `oom_error`.
- **Dependencies/integration:** allocation wrappers.
- **Risks/study notes:** treats alignment errors similarly to OOM in reporting path.

### `sources/base-system/glibc/support/xposix_spawn.c`
- **Purpose:** Checked `posix_spawn`.
- **Important symbols/config:** returns child `pid`, fails if status nonzero.
- **Dependencies/integration:** spawn wrapper API (`xspawn.h`).
- **Risks/study notes:** uses `%m` despite non-errno status from `posix_spawn` (diagnostic may misreport cause).

### `sources/base-system/glibc/support/xposix_spawn_file_actions_addclose.c`
- **Purpose:** Checked wrapper for `posix_spawn_file_actions_addclose`.
- **Important symbols/config:** returns status; exits on `status == -1`.
- **Dependencies/integration:** used in spawn setup.
- **Risks/study notes:** API returns error code, not `-1`; check likely too weak.

### `sources/base-system/glibc/support/xposix_spawn_file_actions_adddup2.c`
- **Purpose:** Checked wrapper for `posix_spawn_file_actions_adddup2`.
- **Important symbols/config:** same pattern as addclose wrapper.
- **Dependencies/integration:** spawn file actions utilities.
- **Risks/study notes:** same potential bug: should likely check `status != 0`.

### `sources/base-system/glibc/support/xpthread_attr_destroy.c`
- **Purpose:** Checked `pthread_attr_destroy`.
- **Important symbols/config:** delegates to `xpthread_check_return`.
- **Dependencies/integration:** thread wrapper family.
- **Risks/study notes:** uniform fail-fast pthread policy.

### `sources/base-system/glibc/support/xpthread_attr_init.c`
- **Purpose:** Checked `pthread_attr_init`.
- **Important symbols/config:** via `xpthread_check_return`.
- **Dependencies/integration:** thread attr helpers.
- **Risks/study notes:** none special.

### `sources/base-system/glibc/support/xpthread_attr_setaffinity_np.c`
- **Purpose:** Linux-only checked `pthread_attr_setaffinity_np`.
- **Important symbols/config:** compiled under `__linux__`.
- **Dependencies/integration:** CPU affinity tests.
- **Risks/study notes:** non-portable by design.

### `sources/base-system/glibc/support/xpthread_attr_setdetachstate.c`
- **Purpose:** Checked `pthread_attr_setdetachstate`.
- **Important symbols/config:** fail-fast wrapper.
- **Dependencies/integration:** thread attr config.
- **Risks/study notes:** none special.

### `sources/base-system/glibc/support/xpthread_attr_setguardsize.c`
- **Purpose:** Checked `pthread_attr_setguardsize`.
- **Important symbols/config:** message key typo `"pthread_attr_setguardize"`.
- **Dependencies/integration:** thread attr wrapper.
- **Risks/study notes:** typo only affects diagnostics.

### `sources/base-system/glibc/support/xpthread_attr_setstack.c`
- **Purpose:** Checked `pthread_attr_setstack`.
- **Important symbols/config:** fail-fast wrapper.
- **Dependencies/integration:** small-stack/explicit-stack tests.
- **Risks/study notes:** caller must ensure valid memory lifetime/alignment.

### `sources/base-system/glibc/support/xpthread_attr_setstacksize.c`
- **Purpose:** Checked `pthread_attr_setstacksize`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** thread stack sizing helpers.
- **Risks/study notes:** invalid small sizes will abort test.

### `sources/base-system/glibc/support/xpthread_barrier_destroy.c`
- **Purpose:** Checked `pthread_barrier_destroy`.
- **Important symbols/config:** wrapper via `xpthread_check_return`.
- **Dependencies/integration:** barrier test support.
- **Risks/study notes:** none special.

### `sources/base-system/glibc/support/xpthread_barrier_init.c`
- **Purpose:** Checked `pthread_barrier_init`.
- **Important symbols/config:** accepts optional attrs and count.
- **Dependencies/integration:** barrier setup helpers.
- **Risks/study notes:** caller must ensure sane participant count.

### `sources/base-system/glibc/support/xpthread_barrier_wait.c`
- **Purpose:** Checked `pthread_barrier_wait` with normalized return.
- **Important symbols/config:** returns `1` if serial thread, `0` otherwise; errors abort.
- **Dependencies/integration:** simplifies caller branching in tests.
- **Risks/study notes:** API differs from raw pthread return constants.

### `sources/base-system/glibc/support/xpthread_barrierattr_destroy.c`
- **Purpose:** Checked `pthread_barrierattr_destroy`.
- **Important symbols/config:** standard wrapper.
- **Dependencies/integration:** barrierattr lifecycle.
- **Risks/study notes:** none.

### `sources/base-system/glibc/support/xpthread_barrierattr_init.c`
- **Purpose:** Checked `pthread_barrierattr_init`.
- **Important symbols/config:** standard wrapper.
- **Dependencies/integration:** barrierattr setup.
- **Risks/study notes:** none.

### `sources/base-system/glibc/support/xpthread_barrierattr_setpshared.c`
- **Purpose:** Checked `pthread_barrierattr_setpshared`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** process-shared barrier tests.
- **Risks/study notes:** platform capability dependent.

### `sources/base-system/glibc/support/xpthread_cancel.c`
- **Purpose:** Checked `pthread_cancel`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** cancellation behavior tests.
- **Risks/study notes:** cancellation points semantics external.

### `sources/base-system/glibc/support/xpthread_check_return.c`
- **Purpose:** Central pthread error-to-fatal conversion.
- **Important symbols/config:** if `value != 0`, sets `errno=value`, emits `%m`, exits.
- **Dependencies/integration:** almost all `xpthread_*` wrappers call this.
- **Risks/study notes:** consistent diagnostics across pthread wrappers.

### `sources/base-system/glibc/support/xpthread_cond_signal.c`
- **Purpose:** Checked `pthread_cond_signal`.
- **Important symbols/config:** wrapper via `xpthread_check_return`.
- **Dependencies/integration:** condvar tests.
- **Risks/study notes:** none special.

### `sources/base-system/glibc/support/xpthread_cond_wait.c`
- **Purpose:** Checked `pthread_cond_wait`.
- **Important symbols/config:** aborts on any nonzero return.
- **Dependencies/integration:** condvar synchronization tests.
- **Risks/study notes:** no timeout variant here.

### `sources/base-system/glibc/support/xpthread_create.c`
- **Purpose:** Checked `pthread_create`.
- **Important symbols/config:** returns created `pthread_t`.
- **Dependencies/integration:** core thread creation helper.
- **Risks/study notes:** no detached flag handling beyond passed attr.

### `sources/base-system/glibc/support/xpthread_detach.c`
- **Purpose:** Checked `pthread_detach`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** thread lifecycle tests.
- **Risks/study notes:** none special.

### `sources/base-system/glibc/support/xpthread_join.c`
- **Purpose:** Checked `pthread_join` returning joined value.
- **Important symbols/config:** wraps join status checks.
- **Dependencies/integration:** thread lifecycle wrappers.
- **Risks/study notes:** assumes joinable thread.

### `sources/base-system/glibc/support/xpthread_key_create.c`
- **Purpose:** Checked TLS key creation.
- **Important symbols/config:** returns `pthread_key_t`; optional destructor.
- **Dependencies/integration:** thread-local storage tests.
- **Risks/study notes:** file header misses explicit “This file is part...” line, but code semantics fine.

### `sources/base-system/glibc/support/xpthread_key_delete.c`
- **Purpose:** Checked TLS key deletion.
- **Important symbols/config:** wraps `pthread_key_delete`.
- **Dependencies/integration:** TLS test cleanup.
- **Risks/study notes:** same header style anomaly as key_create.

### `sources/base-system/glibc/support/xpthread_kill.c`
- **Purpose:** Checked `pthread_kill`.
- **Important symbols/config:** signal send to thread with error checking.
- **Dependencies/integration:** thread-signal tests.
- **Risks/study notes:** signal validity/thread lifetime must be caller-managed.

### `sources/base-system/glibc/support/xpthread_mutex_consistent.c`
- **Purpose:** Checked robust-mutex recovery call.
- **Important symbols/config:** wraps `pthread_mutex_consistent`.
- **Dependencies/integration:** robust mutex tests.
- **Risks/study notes:** only meaningful for robust mutex states.

### `sources/base-system/glibc/support/xpthread_mutex_destroy.c`
- **Purpose:** Checked `pthread_mutex_destroy`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** mutex lifecycle helpers.
- **Risks/study notes:** none.

### `sources/base-system/glibc/support/xpthread_mutex_init.c`
- **Purpose:** Checked `pthread_mutex_init`.
- **Important symbols/config:** attr-aware wrapper.
- **Dependencies/integration:** mutex setup helpers.
- **Risks/study notes:** none.

### `sources/base-system/glibc/support/xpthread_mutex_lock.c`
- **Purpose:** Checked `pthread_mutex_lock`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** synchronization helpers.
- **Risks/study notes:** deadlock conditions still caller logic.

### `sources/base-system/glibc/support/xpthread_mutex_unlock.c`
- **Purpose:** Checked `pthread_mutex_unlock`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** synchronization helpers.
- **Risks/study notes:** misuse aborts immediately.

### `sources/base-system/glibc/support/xpthread_mutexattr_destroy.c`
- **Purpose:** Checked `pthread_mutexattr_destroy`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** mutexattr lifecycle.
- **Risks/study notes:** none.

### `sources/base-system/glibc/support/xpthread_mutexattr_init.c`
- **Purpose:** Checked `pthread_mutexattr_init`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** mutexattr setup.
- **Risks/study notes:** none.

### `sources/base-system/glibc/support/xpthread_mutexattr_setprotocol.c`
- **Purpose:** Checked `pthread_mutexattr_setprotocol`.
- **Important symbols/config:** protocol flag wrapper.
- **Dependencies/integration:** PI/PP mutex tests.
- **Risks/study notes:** platform support dependent.

### `sources/base-system/glibc/support/xpthread_mutexattr_setpshared.c`
- **Purpose:** Checked `pthread_mutexattr_setpshared`.
- **Important symbols/config:** process-shared flag wrapper.
- **Dependencies/integration:** shared-memory pthread tests.
- **Risks/study notes:** capability dependent.

### `sources/base-system/glibc/support/xpthread_mutexattr_setrobust.c`
- **Purpose:** Checked `pthread_mutexattr_setrobust`.
- **Important symbols/config:** robust flag wrapper.
- **Dependencies/integration:** robust mutex tests.
- **Risks/study notes:** platform support dependent.

### `sources/base-system/glibc/support/xpthread_mutexattr_settype.c`
- **Purpose:** Checked `pthread_mutexattr_settype`.
- **Important symbols/config:** mutex type flag wrapper.
- **Dependencies/integration:** recursive/errorcheck mutex tests.
- **Risks/study notes:** none.

### `sources/base-system/glibc/support/xpthread_once.c`
- **Purpose:** Checked `pthread_once`.
- **Important symbols/config:** one-time init wrapper.
- **Dependencies/integration:** init ordering tests.
- **Risks/study notes:** function must be async-signal-safe only if used that way by caller.

### `sources/base-system/glibc/support/xpthread_rwlock_destroy.c`
- **Purpose:** Checked `pthread_rwlock_destroy`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** rwlock lifecycle.
- **Risks/study notes:** none.

### `sources/base-system/glibc/support/xpthread_rwlock_init.c`
- **Purpose:** Checked `pthread_rwlock_init`.
- **Important symbols/config:** attr-aware wrapper.
- **Dependencies/integration:** rwlock setup.
- **Risks/study notes:** none.

### `sources/base-system/glibc/support/xpthread_rwlock_rdlock.c`
- **Purpose:** Checked `pthread_rwlock_rdlock`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** rwlock synchronization.
- **Risks/study notes:** potential starvation semantics external.

### `sources/base-system/glibc/support/xpthread_rwlock_unlock.c`
- **Purpose:** Checked `pthread_rwlock_unlock`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** rwlock synchronization.
- **Risks/study notes:** none.

### `sources/base-system/glibc/support/xpthread_rwlock_wrlock.c`
- **Purpose:** Checked `pthread_rwlock_wrlock`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** rwlock synchronization.
- **Risks/study notes:** deadlock handling remains caller concern.

### `sources/base-system/glibc/support/xpthread_rwlockattr_init.c`
- **Purpose:** Checked `pthread_rwlockattr_init`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** rwlockattr setup.
- **Risks/study notes:** none.

### `sources/base-system/glibc/support/xpthread_rwlockattr_setkind_np.c`
- **Purpose:** Checked GNU extension `pthread_rwlockattr_setkind_np`.
- **Important symbols/config:** preference/kind wrapper.
- **Dependencies/integration:** nonportable rwlock fairness tests.
- **Risks/study notes:** GNU-specific API.

### `sources/base-system/glibc/support/xpthread_sigmask.c`
- **Purpose:** Checked `pthread_sigmask` usable in sensitive contexts.
- **Important symbols/config:** on failure writes fixed message via `write_message` and calls `_exit(1)` (not `exit`).
- **Dependencies/integration:** `xsignal.h`, low-level signal-safe diagnostics.
- **Risks/study notes:** message says `pthread_setmask` (typo); intentionally avoids non-async-signal-safe paths.

### `sources/base-system/glibc/support/xpthread_spin_lock.c`
- **Purpose:** Checked `pthread_spin_lock`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** spinlock tests.
- **Risks/study notes:** busy-wait behavior external.

### `sources/base-system/glibc/support/xpthread_spin_unlock.c`
- **Purpose:** Checked `pthread_spin_unlock`.
- **Important symbols/config:** direct wrapper.
- **Dependencies/integration:** spinlock tests.
- **Risks/study notes:** none.

### `sources/base-system/glibc/support/xptrace.h`
- **Purpose:** Declares helper to read Linux YAMA ptrace scope.
- **Important symbols/config:** `support_ptrace_scope()` returns `0..3` or `-1`.
- **Dependencies/integration:** ptrace-sensitive tests skip/adapt behavior.
- **Risks/study notes:** Linux security-module dependent.

### `sources/base-system/glibc/support/xraise.c`
- **Purpose:** Checked `raise`.
- **Important symbols/config:** exits with signal number context on error.
- **Dependencies/integration:** signal wrapper suite.
- **Risks/study notes:** trivial fail-fast helper.

### `sources/base-system/glibc/support/xread.c`
- **Purpose:** Checked full-length `read` loop wrapper.
- **Important symbols/config:** loops until requested bytes consumed; errors on `<0`.
- **Dependencies/integration:** xunistd I/O wrappers.
- **Risks/study notes:** if `read` returns `0` early (EOF), loop can spin forever.

### `sources/base-system/glibc/support/xreadlink.c`
- **Purpose:** Allocating checked `readlink` wrapper with dynamic growth.
- **Important symbols/config:** uses `scratch_buffer`; repeats until returned count `< buf.length`; returns `xstrndup`.
- **Dependencies/integration:** `scratch_buffer`, `xstrndup`, `FAIL_EXIT1`.
- **Risks/study notes:** robust against unknown link lengths; include uses `<xunistd.h>` (not `support/xunistd.h`) consistent with glibc internal include paths.

### `sources/base-system/glibc/support/xrealloc.c`
- **Purpose:** Checked `realloc`.
- **Important symbols/config:** allows `realloc(p,0)` NULL without OOM if `p!=NULL`; otherwise OOM => fatal.
- **Dependencies/integration:** support allocation helpers.
- **Risks/study notes:** mirrors C realloc corner semantics deliberately.

### `sources/base-system/glibc/support/xrecvfrom.c`
- **Purpose:** Checked `recvfrom`.
- **Important symbols/config:** returns received size (`size_t`) or exits on error.
- **Dependencies/integration:** socket wrapper set.
- **Risks/study notes:** signed `ssize_t` cast to `size_t` safe because negatives already trapped.

### `sources/base-system/glibc/support/xsched.h`
- **Purpose:** Scheduler/clone wrapper declarations.
- **Important symbols/config:** exposes `xclone` on Linux only.
- **Dependencies/integration:** used by clone-based tests.
- **Risks/study notes:** header is intentionally minimal.

### `sources/base-system/glibc/support/xsendto.c`
- **Purpose:** Checked `sendto` requiring full datagram write.
- **Important symbols/config:** errors on syscall failure or short send.
- **Dependencies/integration:** socket wrappers.
- **Risks/study notes:** strict full-length assumption is appropriate for datagrams/tests.

### `sources/base-system/glibc/support/xsetlocale.c`
- **Purpose:** Checked `setlocale`.
- **Important symbols/config:** returns locale string pointer; exits on NULL.
- **Dependencies/integration:** locale tests.
- **Risks/study notes:** returned pointer lifetime follows libc rules.

### `sources/base-system/glibc/support/xsetsockopt.c`
- **Purpose:** Checked `setsockopt`.
- **Important symbols/config:** reports fd/level/name/value-size on failure.
- **Dependencies/integration:** socket setup helpers.
- **Risks/study notes:** no getsockopt companion here beyond separate wrappers.

### `sources/base-system/glibc/support/xsigaction.c`
- **Purpose:** Checked `sigaction`.
- **Important symbols/config:** direct fail-fast wrapper.
- **Dependencies/integration:** signal utility layer.
- **Risks/study notes:** none beyond standard signal caveats.

### `sources/base-system/glibc/support/xsignal.c`
- **Purpose:** Checked legacy `signal` wrapper.
- **Important symbols/config:** returns previous handler; guarded by `_GNU_SOURCE` in header.
- **Dependencies/integration:** `xsignal.h`.
- **Risks/study notes:** `signal` semantics vary vs `sigaction`; wrapper just checks errors.

### `sources/base-system/glibc/support/xsignal.h`
- **Purpose:** Public signal support API declarations.
- **Important symbols/config:** checked `xraise/xsignal/xsigaction/xpthread_sigmask`; alt-stack APIs `xalloc_sigstack/xfree_sigstack/xget_sigstack_location`.
- **Dependencies/integration:** consumed by tests requiring robust signal setup.
- **Risks/study notes:** documents guard-band behavior for alt signal stacks.

### `sources/base-system/glibc/support/xsigstack.c`
- **Purpose:** Implements alternate signal stack allocation/activation helpers.
- **Important symbols/config:** `sigstack_desc` cookie stores allocated stack + previous stack; uses `support_stack_alloc/free` and `sigaltstack`.
- **Dependencies/integration:** integrates with `xsignal.h`; used by `tst-xsigstack`.
- **Risks/study notes:** restoring previous stack is mandatory; wrapper enforces it via `xfree_sigstack`.

### `sources/base-system/glibc/support/xsocket.c`
- **Purpose:** Checked `socket`.
- **Important symbols/config:** returns fd or exits with domain/type/protocol context.
- **Dependencies/integration:** root of socket wrapper family.
- **Risks/study notes:** message includes newline; behavior otherwise straightforward.

### `sources/base-system/glibc/support/xsocket.h`
- **Purpose:** Declarations for checked socket-related wrappers.
- **Important symbols/config:** includes wrappers for create/bind/connect/listen/accept/send/recv/poll/name/opts.
- **Dependencies/integration:** shared across networking tests.
- **Risks/study notes:** API intentionally synchronous/fail-fast.

### `sources/base-system/glibc/support/xspawn.h`
- **Purpose:** Declarations for checked `posix_spawn` helpers.
- **Important symbols/config:** file-action add wrappers and `xposix_spawn`.
- **Dependencies/integration:** used by spawn/capture tests.
- **Risks/study notes:** implementation-level error handling quality varies (see addclose/adddup2).

### `sources/base-system/glibc/support/xstatx.c`
- **Purpose:** Checked `statx`.
- **Important symbols/config:** wrapper signature mirrors syscall-style args; diagnostics currently print `AT_FDCWD` literal text.
- **Dependencies/integration:** modern stat tests, e.g., FUSE test.
- **Risks/study notes:** error message can be misleading when `fd != AT_FDCWD`.

### `sources/base-system/glibc/support/xstdio.h`
- **Purpose:** Declarations for checked stdio wrappers.
- **Important symbols/config:** `xfopen/xfclose/xfreopen/xfmemopen/xfread/xfgets/xgetline`.
- **Dependencies/integration:** common test I/O layer.
- **Risks/study notes:** `xgetline` contract differs from raw POSIX getline.

### `sources/base-system/glibc/support/xstdlib.h`
- **Purpose:** Declaration header for checked stdlib helpers.
- **Important symbols/config:** currently declares `xsystem`.
- **Dependencies/integration:** used by `xsystem.c` consumers.
- **Risks/study notes:** intentionally narrow scope.

### `sources/base-system/glibc/support/xstrdup.c`
- **Purpose:** Checked `strdup`.
- **Important symbols/config:** OOM routed to `oom_error("strdup", strlen(s))`.
- **Dependencies/integration:** allocation helper set.
- **Risks/study notes:** assumes `s` non-NULL (as `strdup` does).

### `sources/base-system/glibc/support/xstrndup.c`
- **Purpose:** Checked `strndup`.
- **Important symbols/config:** OOM reports requested max length.
- **Dependencies/integration:** widely used by dynamic string helpers (e.g., `xreadlink`).
- **Risks/study notes:** none special.

### `sources/base-system/glibc/support/xsymlink.c`
- **Purpose:** Checked `symlink`.
- **Important symbols/config:** fatal with target/linkpath context.
- **Dependencies/integration:** filesystem setup helpers.
- **Risks/study notes:** error message omits `%m` detail (less diagnostic depth).

### `sources/base-system/glibc/support/xsysconf.c`
- **Purpose:** Checked `sysconf` preserving caller `errno`.
- **Important symbols/config:** temporary `errno=0` to distinguish valid `-1` from error.
- **Dependencies/integration:** environment/property tests.
- **Risks/study notes:** careful errno preservation is key integration behavior.

### `sources/base-system/glibc/support/xsystem.c`
- **Purpose:** Checked wrapper for `system`.
- **Important symbols/config:** special handling for `cmd==NULL`, status `127`, and `<0`.
- **Dependencies/integration:** stdlib wrapper API.
- **Risks/study notes:** does not decode other nonzero child statuses; only explicit fatal cases.

### `sources/base-system/glibc/support/xthread.h`
- **Purpose:** Central declaration header for checked pthread helpers and related utilities.
- **Important symbols/config:** large API surface (`xpthread_*`, delayed exit, small-stack helpers, PI support probe).
- **Dependencies/integration:** thread-related tests use this as canonical wrapper interface.
- **Risks/study notes:** wrapper API often normalizes returns (e.g., barrier wait), so callers must use wrapper semantics.

### `sources/base-system/glibc/support/xtime.h`
- **Purpose:** Time helper declarations with optional time64 redirects.
- **Important symbols/config:** `SETTIME_ENV_NAME`, `xclock_gettime/xclock_settime`, inline `xclock_now`.
- **Dependencies/integration:** used by timing and clock-setting tests.
- **Risks/study notes:** clock-setting wrapper intentionally gated by env policy.

### `sources/base-system/glibc/support/xunistd.h`
- **Purpose:** Declaration hub for checked POSIX wrappers.
- **Important symbols/config:** process/fd/fs/io/mmap/stat/statx wrappers; macro wrappers for stat-family; `xcopy_file_range`.
- **Dependencies/integration:** foundational include for many support modules.
- **Risks/study notes:** mixes function and macro wrappers; caller must note semantic differences (e.g., `xread` exact-length intent).

### `sources/base-system/glibc/support/xunlink.c`
- **Purpose:** Checked `unlink`.
- **Important symbols/config:** path-specific fatal diagnostic.
- **Dependencies/integration:** file cleanup helpers.
- **Risks/study notes:** none.

### `sources/base-system/glibc/support/xuselocale.c`
- **Purpose:** Checked `uselocale`.
- **Important symbols/config:** returns previous locale; exits on null return.
- **Dependencies/integration:** thread-local locale tests.
- **Risks/study notes:** caller manages locale object lifetime.

### `sources/base-system/glibc/support/xwaitpid.c`
- **Purpose:** Checked `waitpid`.
- **Important symbols/config:** returns waited pid; exits on `<0`.
- **Dependencies/integration:** process-control wrappers.
- **Risks/study notes:** no automatic status interpretation.

### `sources/base-system/glibc/support/xwrite.c`
- **Purpose:** Checked full-length write loop with short-write retry.
- **Important symbols/config:** loops until all bytes written; errors on `<0` and on zero-length progress.
- **Dependencies/integration:** core robust output helper used throughout support code.
- **Risks/study notes:** strong guard against silent truncation/stalls; good model for deterministic test I/O.

