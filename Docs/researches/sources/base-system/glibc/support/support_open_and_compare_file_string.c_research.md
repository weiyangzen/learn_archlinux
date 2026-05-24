# Research: sources/base-system/glibc/support/support_open_and_compare_file_string.c

Source group: `group-002614-6679c6f28c2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/support/support_format_sgrp.c`
- Purpose: Formats `struct sgrp` (gshadow entry) into a multiline debug string.
- Key symbols/config: `support_format_sgrp`, NULL input path returns `"error: (errno ...)"`.
- Dependencies: `<gshadow.h>`, `xasprintf`, `xopen_memstream`/`xfclose_memstream`.
- Integration role: NSS/test diagnostics helper for readable expected-vs-actual output.
- Risks/study notes: Assumes `sg_adm`/`sg_mem` are NULL-terminated and non-NULL when iterated.

### `sources/base-system/glibc/support/support_format_spwd.c`
- Purpose: Formats `struct spwd` (shadow password entry) for diagnostics.
- Key symbols/config: `support_format_spwd`; prints all scalar fields (`sp_lstchg`…`sp_flag`).
- Dependencies: `<shadow.h>`, support alloc/memstream helpers.
- Integration role: Used by tests comparing shadow/NSS results.
- Risks/study notes: Outputs sensitive fields (`sp_pwdp`); intended for test-only environment.

### `sources/base-system/glibc/support/support_fuse.c`
- Purpose: Full in-process FUSE test harness (mount, request parsing, reply construction, unmount, cleanup).
- Key symbols/config: `struct support_fuse`; APIs like `support_fuse_mount`, `support_fuse_next`, `support_fuse_reply_*`, `support_fuse_prepare_*`, `support_fuse_unmount`; constructor/destructor manage mountpoint root.
- Dependencies: Linux FUSE ABI headers/types, mount namespace/root helpers, x* wrappers, pthreads, `/dev/fuse`, `/sys/fs/fuse/connections`.
- Integration role: Enables deterministic filesystem protocol tests without external daemon.
- Risks/study notes: Linux-heavy behavior, concurrency between handler/main thread, dynamic buffer growth on `EINVAL`, and disconnect/unmount races are central to understand.

### `sources/base-system/glibc/support/support_isolate_in_subprocess.c`
- Purpose: Runs callback in child process and fails if child exits non-zero.
- Key symbols/config: `support_isolate_in_subprocess`.
- Dependencies: `xfork`, `xwaitpid`, `FAIL_EXIT1`.
- Integration role: Isolation helper for stateful or crash-prone test code.
- Risks/study notes: Raw wait status check (`status != 0`) treats signaled exits as failures too (intended strictness).

### `sources/base-system/glibc/support/support_mem_access.c`
- Purpose: Probes readable/writable accessibility of an address via signal trapping.
- Key symbols/config: `check_mem_access`, global `sigjmp_buf`, SIGSEGV/SIGBUS handler.
- Dependencies: `sigsetjmp/siglongjmp`, `xsigaction`.
- Integration role: Negative/guard-page tests for memory safety behavior.
- Risks/study notes: Explicitly not thread-safe; installs process-global signal handlers once.

### `sources/base-system/glibc/support/support_mutex_pi_monotonic.c`
- Purpose: Detects kernel support for PI futex op compatible with monotonic semantics (`FUTEX_LOCK_PI2` probe).
- Key symbols/config: `support_mutex_pi_monotonic`, direct `syscall(__NR_futex, ..., 13)`.
- Dependencies: Linux syscall numbers, runtime syscall path.
- Integration role: Capability gate for PI/timing-related tests.
- Risks/study notes: Returns true only on exact probe success; syscall-number portability nuances matter.

### `sources/base-system/glibc/support/support_need_proc.c`
- Purpose: Marks test unsupported if `/proc/self/maps` is unavailable.
- Key symbols/config: `support_need_proc(const char *why_msg)`.
- Dependencies: `access`, `FAIL_UNSUPPORTED`.
- Integration role: Early precondition check for procfs-dependent tests.
- Risks/study notes: Linux-only guard; non-Linux no-op.

### `sources/base-system/glibc/support/support_nscd.c`
- Purpose: Test helpers to configure/start/stop/invalidate `nscd`.
- Key symbols/config: `support_nscd_copy_configuration`, `support_nscd_start/stop/invalidate`, static `nscd_pid`.
- Dependencies: nscd paths/macros, `xmkdirp`, `xposix_spawn`, `system`, root privileges.
- Integration role: Controls daemon lifecycle so NSS cache behavior can be tested end-to-end.
- Risks/study notes: Requires root; uses polling for socket readiness; `system()` command construction is test-scoped but shell-dependent.

### `sources/base-system/glibc/support/support_open_and_compare_file_bytes.c`
- Purpose: Convenience function to open file and compare exact byte content.
- Key symbols/config: `support_open_and_compare_file_bytes`.
- Dependencies: `xfopen/xfclose`, `support_compare_file_bytes`.
- Integration role: Reduces boilerplate in file-content assertions.
- Risks/study notes: Compares from current file offset of opened stream (start for new open).

### `sources/base-system/glibc/support/support_open_and_compare_file_string.c`
- Purpose: String wrapper around byte-compare helper.
- Key symbols/config: `support_open_and_compare_file_string`.
- Dependencies: `strlen`, `support_open_and_compare_file_bytes`.
- Integration role: Common textual file assertion helper.
- Risks/study notes: Exact match length only; no newline normalization.

### `sources/base-system/glibc/support/support_openpty.c`
- Purpose: Portable-ish PTY pair open/config helper with fallback path.
- Key symbols/config: `support_openpty`, internal `xptsname`.
- Dependencies: `posix_openpt/grantpt/unlockpt`, optional `TIOCGPTPEER`, `tcsetattr`, `TIOCSWINSZ`.
- Integration role: Provides robust PTY setup for TTY/container tests.
- Risks/study notes: `xptsname` loop depends on proper `ptsname_r` behavior; ioctl feature variance handled via fallback.

### `sources/base-system/glibc/support/support_path_support_time64.c`
- Purpose: Checks if a path supports large timestamp values via time64 syscall/statx verification.
- Key symbols/config: `support_path_support_time64_value(path, at, mt)`.
- Dependencies: Linux `statx`, `__NR_utimensat_time64` fallback macro, syscall wrapper.
- Integration role: Filesystem capability probe for Y2038/time64 tests.
- Risks/study notes: Mutates file timestamps then restores; restore failure is fatal.

### `sources/base-system/glibc/support/support_paths.c`
- Purpose: Exposes build/install path constants to runtime test code.
- Key symbols/config: globals like `support_srcdir_root`, `support_objdir_root`, `support_objdir_elf_ldso`, etc.; compile-time `#error` if missing defines.
- Dependencies: Makefile-provided `-D..._PATH=...` macros.
- Integration role: Central path wiring between build system and support helpers.
- Risks/study notes: Hard compile-time contract; wrong macro values can break many helpers.

### `sources/base-system/glibc/support/support_process_state.c`
- Purpose: Waits for process/thread Linux state by polling `/proc/*/status`.
- Key symbols/config: `support_process_state_wait`, `support_thread_state_wait`, state mapping table (`R/S/D/T/t/X/Z/P`).
- Dependencies: `getline`, `/proc`, `nanosleep`, `xfopen`.
- Integration role: Synchronization primitive for race-sensitive process-state tests.
- Risks/study notes: Polling-based and Linux-specific; thread-status file can disappear (`ESRCH`) and is treated as dead.

### `sources/base-system/glibc/support/support_ptrace.c`
- Purpose: Reads YAMA ptrace policy value.
- Key symbols/config: `support_ptrace_scope` returns `-1` if unavailable.
- Dependencies: `/proc/sys/kernel/yama/ptrace_scope`.
- Integration role: Environment introspection for ptrace-related test decisions.
- Risks/study notes: Optional kernel feature; callers must handle `-1`.

### `sources/base-system/glibc/support/support_quote_blob.c`
- Purpose: Narrow-character instantiation wrapper for generic blob quoting logic.
- Key symbols/config: macro setup then `#include "support_quote_blob_main.c"`.
- Dependencies: Template include pattern.
- Integration role: Builds `support_quote_blob`.
- Risks/study notes: Behavior defined in shared template file.

### `sources/base-system/glibc/support/support_quote_blob_main.c`
- Purpose: Core blob-to-C-literal escaping engine.
- Key symbols/config: `SUPPORT_QUOTE_BLOB(blob,length)` template symbol; handles control escapes, octal/`\x{}` escapes.
- Dependencies: xmemstream support.
- Integration role: Underpins string/blob diagnostics (`TEST_COMPARE_*` helpers).
- Risks/study notes: Escape style differs for narrow vs wide via `WIDE` macro.

### `sources/base-system/glibc/support/support_quote_blob_wide.c`
- Purpose: Wide-character instantiation of quote template.
- Key symbols/config: defines `CHAR wchar_t`, `WIDE 1`, exports `support_quote_blob_wide`.
- Dependencies: template include.
- Integration role: Wide-string diagnostics.
- Risks/study notes: Relies on N2785-style delimited hex escapes path in template.

### `sources/base-system/glibc/support/support_quote_string.c`
- Purpose: Quotes a C string by delegating to blob quoter.
- Key symbols/config: `support_quote_string`.
- Dependencies: `strlen`, `support_quote_blob`.
- Integration role: Simpler API for textual diagnostics.
- Risks/study notes: Stops at first NUL (not suitable for binary buffers).

### `sources/base-system/glibc/support/support_readdir.c`
- Purpose: Type-generic readdir test wrapper across modern/deprecated/compat symbol variants.
- Key symbols/config: `support_readdir`, `support_readdir_expect_error`, op enum helpers, compat symbol loading via `dlvsym`.
- Dependencies: dirent APIs, `xdirent` wrappers, GLIBC_2.1 compat symbols.
- Integration role: Validates ABI behavior across readdir family variants.
- Risks/study notes: Includes deprecated `readdir_r` paths intentionally; compat paths architecture/version dependent.

### `sources/base-system/glibc/support/support_readdir_check.c`
- Purpose: Shared error checker for `xreaddir` wrappers.
- Key symbols/config: `support_readdir_check(name, result, saved_errno)`.
- Dependencies: `errno`, `FAIL_EXIT1`.
- Integration role: Centralizes “NULL+errno means error” semantics.
- Risks/study notes: Restores caller’s saved errno after check.

### `sources/base-system/glibc/support/support_readdir_r_check.c`
- Purpose: Error checker for `xreaddir_r` wrappers.
- Key symbols/config: `support_readdir_r_check`.
- Dependencies: errno/reporting macros.
- Integration role: Enforces expected `readdir_r` contract in wrapper layer.
- Risks/study notes: Treats returned pointer mismatch as fatal.

### `sources/base-system/glibc/support/support_record_failure.c`
- Purpose: Shared failure accounting across parent/child processes.
- Key symbols/config: mmap-backed `struct test_failures`, APIs `support_record_failure`, `support_report_failure`, OOM acceptance counters.
- Dependencies: anonymous shared `mmap`, atomics, test-driver hooks.
- Integration role: Core infrastructure for consistent aggregated test failure status.
- Risks/study notes: Memory-order comments are important; OOM counter overflow/underflow deliberately fatal.

### `sources/base-system/glibc/support/support_run_diff.c`
- Purpose: Writes two strings to temp files and invokes `diff -u` for diagnostics.
- Key symbols/config: `support_run_diff`, internal `write_to_temp_file`.
- Dependencies: temp-file API, `xfork`, `execlp("diff",...)`.
- Integration role: Human-friendly mismatch display in many formatting tests.
- Risks/study notes: If `diff` unavailable, falls back to printing both blobs.

### `sources/base-system/glibc/support/support_select_modifies_timeout.c`
- Purpose: Reports whether `select` modifies timeout argument on this platform.
- Key symbols/config: Linux returns `true`, others `false`.
- Dependencies: compile-time OS check.
- Integration role: Platform-conditional expectations in select tests.
- Risks/study notes: Policy constant, not runtime probe.

### `sources/base-system/glibc/support/support_select_normalizes_timeout.c`
- Purpose: Reports whether `select` normalizes timeout.
- Key symbols/config: Linux `true`, else `false`.
- Dependencies: compile-time OS check.
- Integration role: Drives test expectation branching.
- Risks/study notes: Same caveat as above (compile-time assumption).

### `sources/base-system/glibc/support/support_set_small_thread_stack_size.c`
- Purpose: Chooses/applies “small but safe” thread stack size.
- Key symbols/config: `support_small_thread_stack_size`, `support_set_small_thread_stack_size`.
- Dependencies: `PTHREAD_STACK_MIN`, `xpthread_attr_setstacksize`.
- Integration role: Standardized small-stack setup for stack-sensitive tests.
- Risks/study notes: Uses 256 KiB floor unless explicitly requesting `PTHREAD_STACK_MIN`.

### `sources/base-system/glibc/support/support_set_vma_name_supported.c`
- Purpose: Runtime probe for `prctl(PR_SET_VMA_ANON_NAME)` support.
- Key symbols/config: `support_set_vma_name_supported`.
- Dependencies: Linux `prctl`, temporary anonymous mapping.
- Integration role: Feature gate for VMA naming tests.
- Risks/study notes: Uses `PROT_NONE` region; requires kernel support and permissions.

### `sources/base-system/glibc/support/support_shared_allocate.c`
- Purpose: Alloc/free shared anonymous mapping with embedded size header.
- Key symbols/config: `support_shared_allocate`, `support_shared_free`, internal `struct header`.
- Dependencies: `xmmap/xmunmap`, overflow check with `oom_error`.
- Integration role: IPC/shared-memory test fixture allocations.
- Risks/study notes: Pointer arithmetic assumes valid pointer returned by allocator API.

### `sources/base-system/glibc/support/support_small_stack_thread_attribute.c`
- Purpose: Lazily creates reusable `pthread_attr_t` with small stack.
- Key symbols/config: `support_small_stack_thread_attribute`, `allocate_once`, destructor cleanup.
- Dependencies: `allocate_once`, xthread helpers.
- Integration role: Shared attribute singleton for many tests.
- Risks/study notes: Lifetime managed globally; destructor handles cleanup.

### `sources/base-system/glibc/support/support_socket_so_timestamp_time64.c`
- Purpose: Detects support for 64-bit socket timestamp option.
- Key symbols/config: `support_socket_so_timestamp_time64(fd)`, kernel/version fast path vs `getsockopt` syscall probe.
- Dependencies: Linux kernel version macros, `socket-constants-time64.h`.
- Integration role: Capability gate for time64 socket tests.
- Risks/study notes: Mixed compile-time/runtime detection; behavior differs by arch/kernel macros.

### `sources/base-system/glibc/support/support_spawn_wrap.c`
- Purpose: Rewrites spawn path/argv/env to run under test rtld wrapper and inject env overrides.
- Key symbols/config: `support_spawn_wrap`, `rewrite_argv`, `rewrite_env`, `support_spawn_wrapped_free`.
- Dependencies: path constants (`support_objdir_elf_ldso`), `RTLD_PREFIX`, `RUN_PROGRAM_ENV`, `support_hardcoded_paths_in_test`.
- Integration role: Ensures subprocesses run with correct dynamic linker/test environment.
- Risks/study notes: String-heavy rewriting; correctness of env override matching (`NAME=` prefix) is critical.

### `sources/base-system/glibc/support/support_stack_alloc.c`
- Purpose: Allocates guarded stack region suitable for clone/sigaltstack tests.
- Key symbols/config: `support_stack_alloc`, `support_stack_free`, guard/stack sizing logic.
- Dependencies: `xmmap`, `xmprotect`, page size via `sysconf`, `DEFAULT_STACK_PROT_PERMS`.
- Integration role: Robust stack fixture for low-level threading/signal tests.
- Risks/study notes: Large guard sizing strategy prevents wild-offset overlap; mapping flags vary by platform support.

### `sources/base-system/glibc/support/support_stat_nanoseconds.c`
- Purpose: Checks nanosecond timestamp precision via `utimensat` + `stat`.
- Key symbols/config: `support_stat_nanoseconds(path)`.
- Dependencies: Linux timestamp fields (`st_atim/st_mtim`), restore-original timestamp logic.
- Integration role: Filesystem capability probe.
- Risks/study notes: Temporarily mutates file times; assumes restore succeeds.

### `sources/base-system/glibc/support/support_subprocess.c`
- Purpose: Subprocess creation/management with stdout+stderr capture pipes and termination helpers.
- Key symbols/config: `support_subprocess`, `support_subprogram`, `support_process_wait`, `support_process_terminate`.
- Dependencies: fork/spawn, file-action setup, wait/kill logic, temp-file cleanup hook.
- Integration role: Core process harness for many support tests.
- Risks/study notes: Kill path uses process-group signaling; assumes child is or may be pg leader.

### `sources/base-system/glibc/support/support_test_compare_blob.c`
- Purpose: Blob equality assertion with detailed printable+hex diagnostics.
- Key symbols/config: `support_test_compare_blob`, helpers `report_length/report_blob`.
- Dependencies: `support_quote_blob`, `support_record_failure`.
- Integration role: Backend for `TEST_COMPARE_BLOB` macros.
- Risks/study notes: Treats NULL+nonzero length as mismatch and reports explicitly.

### `sources/base-system/glibc/support/support_test_compare_failure.c`
- Purpose: Generic numeric comparison failure reporting.
- Key symbols/config: `support_test_compare_failure`, `report`; special errno-name formatting when expr is `"errno"`.
- Dependencies: `strerrorname_np`, `support_record_failure`.
- Integration role: Shared diagnostics for numeric compare macros.
- Risks/study notes: Preserves `errno` around reporting.

### `sources/base-system/glibc/support/support_test_compare_string.c`
- Purpose: Narrow-string instantiation of generic compare template.
- Key symbols/config: macro bindings then include of `support_test_compare_string_main.c`.
- Dependencies: template pattern.
- Integration role: Exports `support_test_compare_string`.
- Risks/study notes: Behavior details live in template file.

### `sources/base-system/glibc/support/support_test_compare_string_main.c`
- Purpose: Core implementation for string/wide-string compare reporting.
- Key symbols/config: `SUPPORT_TEST_COMPARE_STRING`; length/null handling, quoted+hex dump on mismatch.
- Dependencies: quote-blob helpers, `support_record_failure`.
- Integration role: Diagnostic engine for string compare macros.
- Risks/study notes: Accepts both NULL pointers as equal; otherwise strict length+content check.

### `sources/base-system/glibc/support/support_test_compare_string_wide.c`
- Purpose: Wide-string instantiation of compare template.
- Key symbols/config: macro overrides (`wchar_t`, `wcslen`, `wmemcmp`, `LPREFIX "L"`).
- Dependencies: shared template.
- Integration role: Exports wide compare helper.
- Risks/study notes: Uses wide-quote helper for diagnostics.

### `sources/base-system/glibc/support/support_test_in_thread_wrapper.c`
- Purpose: Runs configured test either on main thread with companion thread or on worker thread.
- Key symbols/config: `support_test_in_thread_wrapper`, `TEST_THREAD_MAIN/WORKER`, barrier synchronization.
- Dependencies: pthread wrappers.
- Integration role: Optional threading mode injected by test driver (`TEST_IN_THREAD`).
- Risks/study notes: Separate compilation avoids forcing pthread linkage for all tests.

### `sources/base-system/glibc/support/support_test_main.c`
- Purpose: Main test supervisor: parse args, prepare env, fork+timeout monitor, expected-status/signal handling, cleanup/reporting.
- Key symbols/config: `support_test_main`, timeout `signal_handler`, `run_test_function`, `WAIT_FOR_DEBUGGER`, `TEST_DIRECT`, `TIMEOUTFACTOR`, OOM heuristic.
- Dependencies: test config struct/hooks, temp-file weak hooks, support failure/oom hooks.
- Integration role: Central execution contract for virtually all C tests.
- Risks/study notes: Complex control flow (direct vs wrapped, debugger mode, signals); key file to study first for harness semantics.

### `sources/base-system/glibc/support/support_test_verify_impl.c`
- Purpose: Runtime implementation for `TEST_VERIFY` and `TEST_VERIFY_EXIT`.
- Key symbols/config: `support_test_verify_impl`, `support_test_verify_exit_impl`.
- Dependencies: failure recorder, stdio/exit.
- Integration role: Uniform assertion reporting.
- Risks/study notes: Preserves `errno` for non-exit variant.

### `sources/base-system/glibc/support/support_wait_for_thread_exit.c`
- Purpose: Waits until only current thread remains.
- Key symbols/config: `support_wait_for_thread_exit`.
- Dependencies: Linux `/proc/self/task` scan; fallback sleep on non-Linux.
- Integration role: Stabilization helper before thread-sensitive checks.
- Risks/study notes: Polling with short sleeps; special-case `"0"` entries from some kernels.

### `sources/base-system/glibc/support/support_write_file_string.c`
- Purpose: Writes full string to file with robust partial-write loop.
- Key symbols/config: `support_write_file_string`.
- Dependencies: `xopen/xclose`, `write`, failure macros.
- Integration role: Utility for test setup/config file generation.
- Risks/study notes: Fails on zero-length write to avoid silent stalls.

### `sources/base-system/glibc/support/temp_file-internal.h`
- Purpose: Declares weak internal hooks used by test driver for temp-file lifecycle.
- Key symbols/config: weak `support_set_test_dir`, `support_delete_temp_files`, `support_print_temp_files`.
- Dependencies: weak symbol linkage model.
- Integration role: Decouples driver from temp-file implementation.
- Risks/study notes: Hooks are optional; caller must null-check.

### `sources/base-system/glibc/support/temp_file.c`
- Purpose: Temporary file/dir creation, registry, cleanup (including special too-long-path trees).
- Key symbols/config: `create_temp_file*`, `support_create_temp_directory`, toolong APIs, linked-list registry with owner PID.
- Dependencies: `mkstemp/mkdtemp`, filesystem ops, `pathconf`, cleanup hooks.
- Integration role: Shared temp resource manager used across support utilities/tests.
- Risks/study notes: PID-based ownership assumes parent persists; “toolong” APIs assume single-filesystem characteristics.

### `sources/base-system/glibc/support/temp_file.h`
- Purpose: Public declarations for temporary file/directory support APIs.
- Key symbols/config: API list for creation and toolong-path helpers.
- Dependencies: C declarations only.
- Integration role: Contract consumed by many test sources.
- Risks/study notes: Caller owns returned heap strings.

### `sources/base-system/glibc/support/test-container.c`
- Purpose: Linux namespace/chroot-based container runner for tests with per-test scriptable root setup.
- Key symbols/config: rsync-like sync engine, `.root`/`.script` conventions, `su`/`pidns` directives, bind mounts, UID/GID maps, child PID handoff for debugging.
- Dependencies: unshare/mount/chroot/proc/dev setup, support path constants, capture subprocess for `ldconfig`.
- Integration role: Enables isolated filesystem/network/proc environments without external container runtime.
- Risks/study notes: Very high complexity; race/error handling around namespace permissions and mount availability is critical.

### `sources/base-system/glibc/support/test-driver.c`
- Purpose: Thin `main` generator wiring macros into a `test_config` then calling `support_test_main`.
- Key symbols/config: honors `TEST_FUNCTION*`, `PREPARE`, expected status/signal, timeout, cmdline/test-in-thread macros.
- Dependencies: `support_test_main`, compile-time macro protocol.
- Integration role: Standard entrypoint include for C tests.
- Risks/study notes: Typo check macro uses `TEST_FUNCTON_ARGV` in guard (as in source); worth noticing when debugging macro conflicts.

### `sources/base-system/glibc/support/test-driver.h`
- Purpose: Defines `struct test_config`, driver constants/options, and public driver globals/helpers.
- Key symbols/config: `EXIT_UNSUPPORTED`, `DEFAULT_TIMEOUT`, `TEST_DEFAULT_OPTIONS`, `TEST_THREAD_MAIN/WORKER`.
- Dependencies: shared by test files and driver implementation.
- Integration role: Test harness ABI between individual tests and support layer.
- Risks/study notes: `options` typed as `const void *` to avoid getopt header coupling in this header.

### `sources/base-system/glibc/support/test-pointer.h`
- Purpose: Declarations for pointer-oriented test helpers.
- Key symbols/config: `support_address_diff`, `support_ptr_after_free`.
- Dependencies: declaration-only.
- Integration role: Header contract for pointer-behavior tests.
- Risks/study notes: Implementations not shown in this work item.

### `sources/base-system/glibc/support/test-run-command.c`
- Purpose: Builds command-runner utility by defining `RUN_COMMAND_MODE` and including `test-driver.c`.
- Key symbols/config: `#define RUN_COMMAND_MODE`.
- Dependencies: test-driver compile-time behavior.
- Integration role: Reuses harness as a general command executor.
- Risks/study notes: No standalone logic; behavior comes from included driver.

### `sources/base-system/glibc/support/timespec-add-time64.c`
- Purpose: Exposes time64 variant of `timespec_add` on non-64-bit-timesize builds.
- Key symbols/config: macro remap to `__timespec64`/`__time64_t`, include of `timespec-add.c`.
- Dependencies: `__TIMESIZE` compile-time branch.
- Integration role: Bridges common algorithm to time64 ABI.
- Risks/study notes: Template-style inclusion pattern shared across timespec files.

### `sources/base-system/glibc/support/timespec-add.c`
- Purpose: Overflow-safe addition of two `struct timespec` values with saturation.
- Key symbols/config: `timespec_add`; uses `INT_ADD_WRAPV`, `TYPE_MIN/MAX`.
- Dependencies: `timespec.h`, `intprops.h`.
- Integration role: Core arithmetic primitive used by time-related test checks.
- Risks/study notes: Assumes normalized inputs (`0 <= tv_nsec < TIMESPEC_HZ`).

### `sources/base-system/glibc/support/timespec-sub-time64.c`
- Purpose: time64 wrapper instantiating `timespec_sub` for non-64-bit-timesize builds.
- Key symbols/config: macro remap and include.
- Dependencies: `__TIMESIZE` branch.
- Integration role: Complements add-time64 path.
- Risks/study notes: Same template mechanics as add-time64.

### `sources/base-system/glibc/support/timespec-sub.c`
- Purpose: Overflow-safe subtraction of timespec values with saturation.
- Key symbols/config: `timespec_sub`; borrow-from-seconds logic.
- Dependencies: `intprops.h`, `timespec.h`.
- Integration role: Used in timing comparison diagnostics.
- Risks/study notes: Also assumes normalized input nanoseconds.

### `sources/base-system/glibc/support/timespec-time64.c`
- Purpose: time64 instantiation for broader timespec helper functions in `timespec.c`.
- Key symbols/config: redirects names like `support_timespec_ns_time64`, `test_timespec_before_impl_time64`.
- Dependencies: `__TIMESIZE != 64`, include of `timespec.c`.
- Integration role: Provides consistent helper APIs in time64-redirection builds.
- Risks/study notes: Name remapping matrix is easy to break if edited casually.

### `sources/base-system/glibc/support/timespec.c`
- Purpose: Timespec comparison/reporting and utility helpers (`ns` conversion, normalization, range checks).
- Key symbols/config: `test_timespec_before_impl`, `test_timespec_equal_or_after_impl`, `support_timespec_ns`, `support_timespec_normalize`, `support_timespec_check_in_range`.
- Dependencies: `timespec_sub`, `intprops`.
- Integration role: Backend for `TEST_TIMESPEC_*` macros and timing assertions.
- Risks/study notes: `support_timespec_check_in_range` asserts non-zero expected value.

### `sources/base-system/glibc/support/timespec.h`
- Purpose: Public timespec helper API and assertion macros with optional time64 redirects.
- Key symbols/config: `TIMESPEC_HZ`, `make_timespec`, `TEST_TIMESPEC_BEFORE`, `TEST_TIMESPEC_EQUAL_OR_AFTER`, redirect declarations under `__USE_TIME64_REDIRECTS`.
- Dependencies: `support/check.h`, `support/xtime.h`.
- Integration role: Header front-door for time comparison utilities in tests.
- Risks/study notes: Macro wrappers preserve/restore `errno` around `xclock_gettime`.

### `sources/base-system/glibc/support/true-container.c`
- Purpose: Minimal `/bin/true` replacement for container rootfs.
- Key symbols/config: `main` returns `0`.
- Dependencies: none beyond C runtime.
- Integration role: Utility binary available inside test-container environments.
- Risks/study notes: Intentional minimalism.

### `sources/base-system/glibc/support/tst-glibcpp.py`
- Purpose: Python unit tests for `scripts/glibcpp.py` tokenizer/macro parser/evaluator.
- Key symbols/config: `check_macro_definitions`, `check_macro_eval`, custom reporters, global `errors`.
- Dependencies: `glibcpp` Python module, `inspect` for source locations.
- Integration role: Validates macro parsing/evaluation logic used in build tooling.
- Risks/study notes: Tests include expected error text; diagnostics string changes can break tests.

### `sources/base-system/glibc/support/tst-support-namespace.c`
- Purpose: Validates namespace helper behavior and loopback multi-address binding in isolated netns.
- Key symbols/config: `test_localhost_bind`, `do_test` with `support_become_root`/`support_enter_network_namespace`.
- Dependencies: sockets/getaddrinfo, namespace support helpers.
- Integration role: Regression test for namespace setup correctness.
- Risks/study notes: Feature-dependent; test paths conditional on acquired privileges.

### `sources/base-system/glibc/support/tst-support-open-dev-null-range.c`
- Purpose: Tests `support_open_dev_null_range` behavior across gaps and RLIMIT changes.
- Key symbols/config: `number_of_opened_files`, `/proc/self/fd` path validation to `/dev/null`.
- Dependencies: fd/syscall ops, `/proc`.
- Integration role: Ensures descriptor-range opener is robust under fragmented fd tables.
- Risks/study notes: Linux `/proc` assumptions; RLIMIT manipulation can affect subsequent code if reused.

### `sources/base-system/glibc/support/tst-support-openpty-c.c`
- Purpose: Container variant wrapper of `tst-support-openpty.c`.
- Key symbols/config: includes base test source directly.
- Dependencies: test-container build wiring.
- Integration role: Re-runs same PTY sanity check under containerized runtime.
- Risks/study notes: No independent logic.

### `sources/base-system/glibc/support/tst-support-openpty.c`
- Purpose: Basic smoke test for `support_openpty` (especially in container context).
- Key symbols/config: calls `support_openpty` with raw termios + winsize.
- Dependencies: tty support helper.
- Integration role: Confirms test infrastructure supports PTYs.
- Risks/study notes: Intentional minimal assertions; relies on helper’s internal checks.

### `sources/base-system/glibc/support/tst-support-process_state.c`
- Purpose: End-to-end test of process state waiting API across stop/sleep/run/zombie transitions.
- Key symbols/config: child signal choreography; `support_process_state_wait`.
- Dependencies: signals, waitid, process_state helpers.
- Integration role: Validates `/proc` state polling helper semantics.
- Risks/study notes: Timing/race-sensitive; includes tracing-stop allowance for ptrace environments.

### `sources/base-system/glibc/support/tst-support_accept_oom.c`
- Purpose: Manual/stress test for OOM suppression mechanism (`support_accept_oom`).
- Key symbols/config: env toggles `oom_test_active`, `reject_oom`, `inject_error`; `populate_memory`.
- Dependencies: mmap/page touching, support OOM APIs.
- Integration role: Verifies harness behavior under SIGKILL/OOM scenarios.
- Risks/study notes: Explicitly long/stressful and not run by default.

### `sources/base-system/glibc/support/tst-support_blob_repeat.c`
- Purpose: Tests repeated-blob allocators (normal/shared) including large mappings and mutation behavior.
- Key symbols/config: `support_blob_repeat_allocate(_shared)`, `support_blob_repeat_free`.
- Dependencies: blob_repeat support APIs, compare macros.
- Integration role: Validates memory pattern generation utilities used in tests.
- Risks/study notes: Large allocation paths may be skipped with warnings on constrained systems.

### `sources/base-system/glibc/support/tst-support_capture_subprocess.c`
- Purpose: Exhaustive tests for subprocess output capture APIs (`support_capture_subprocess/subprogram`).
- Key symbols/config: combinatorial test matrix over output sizes/order, exit status vs signal, restart mode.
- Dependencies: capture APIs, test-driver cmdline options, random data generation.
- Integration role: High-confidence validation of process I/O capture primitives.
- Risks/study notes: Complex argument conventions for re-exec path; fragile if driver invocation format changes.

### `sources/base-system/glibc/support/tst-support_descriptors.c`
- Purpose: Tests file-descriptor snapshot/check utilities by inducing open/close/change mismatches.
- Key symbols/config: subprocess cases, `support_descriptors_list/check/dump`, preserved `good` flag.
- Dependencies: descriptor support APIs, capture_subprocess, failure-reset helpers.
- Integration role: Ensures descriptor leak/change diagnostics are accurate.
- Risks/study notes: Output-string matching includes environment-dependent inode/device differences.

### `sources/base-system/glibc/support/tst-support_format_dns_packet.c`
- Purpose: Tests DNS packet formatter against crafted packets, including malformed AAAA length and CNAME chain.
- Key symbols/config: `check_packet`, `support_format_dns_packet`, `support_run_diff`.
- Dependencies: format_nss helper, diff helper, compare/report framework.
- Integration role: Regression coverage for parser/formatter edge cases in NSS-related diagnostics.
- Risks/study notes: Uses hand-built wire packets; excellent corpus for future parser hardening studies.

