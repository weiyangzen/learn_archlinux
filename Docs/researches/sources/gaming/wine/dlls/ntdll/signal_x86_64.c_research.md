# Research: sources/gaming/wine/dlls/ntdll/signal_x86_64.c

Source group: `group-019243-5e36ebd0b5ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ntdll/signal_x86_64.c`

- **Purpose**
  - Core x86-64 exception/signal/SEH/APC/callback dispatch layer for Wine `ntdll`.
  - Bridges CPU context capture/restore, stack unwinding, Windows-style SEH, and Unix-host unwind integration.

- **Important symbols / configuration**
  - `ALL_SYSCALLS` + `__ASM_SYSCALL_FUNC`: generates syscall entry stubs.
  - `RtlCaptureContext`, `RtlRestoreContext`, `RtlUnwindEx`, `RtlRaiseException`: main control-flow primitives.
  - `call_seh_handlers()`, `call_seh_handler()`, `nested_exception_handler()`: SEH dispatch pipeline.
  - `call_unwind_handler()`, `unwind_exception_handler()`: collided-unwind handling.
  - `KiUserExceptionDispatcher`, `KiUserApcDispatcher`, `KiUserCallbackDispatcher`: user-mode trap/dispatch entrypoints.
  - Build split via `#ifdef __arm64ec_x64__` and `#ifdef __WINE_PE_BUILD` changes ABI/handler path.

- **Dependencies**
  - Heavy use of `RtlVirtualUnwind(2)`, `RtlLookupFunctionEntry`, TEB (`NtCurrentTeb()`), `NtContinue`, `NtRaiseException`, `NtCallbackReturn`.
  - Wine internals: `WINE_UNIX_CALL(unix_unwind_builtin_dll, ...)`, `__wine_push_frame/__wine_pop_frame`, relay/debug channels.
  - Precise Windows x64 context layout offsets are hard-coded in assembly.

- **Integration role**
  - Central runtime glue between generated code, Windows exception semantics, debugger behavior, APC delivery, and thread startup (`LdrInitializeThunk`, `signal_start_thread`).

- **Risks**
  - Extremely offset-sensitive asm/CFI/SEH metadata; small layout drift can break unwinding.
  - Hybrid handling of language handlers + TEB frame “hack” paths can diverge from native edge cases.
  - Collided unwind and consolidate callback paths are subtle and high-regression areas.

- **Study notes**
  - Trace one end-to-end path: `RtlRaiseException -> KiUserExceptionDispatcher -> dispatch_exception -> call_seh_handlers`.
  - Compare `__WINE_PE_BUILD` vs non-PE wrappers to understand alternate unwinder mechanics.
  - Focus on why `ContextFlags` clears xstate bit (`~0x40`) in multiple places.

---

## `sources/gaming/wine/dlls/ntdll/string.c`

- **Purpose**
  - Implements CRT-like memory/string/ctype/parse/format helper APIs exported by `ntdll`.

- **Important symbols / configuration**
  - Fundamental memory ops: `memcpy` (explicitly memmove-like), `memmove`, `memset` (optimized aligned writes).
  - “Safe” APIs: `memcpy_s`, `strcpy_s`, `strncat_s`, `_makepath_s`, etc., with `EINVAL/ERANGE/STRUNCATE`.
  - Parsing/conversion: `strtol`, `strtoul`, `_atoi64`, `_vsscanf`, integer-to-string family (`_i64toa_s`, etc.).
  - Ctype table: static `ctypes[257]` backs `isalnum`, `isspace`, etc.

- **Dependencies**
  - Uses `RtlAnsiCharToUnicodeChar`, `RtlUpcaseUnicodeToMultiByteN` for `toupper`.
  - Uses RTL bitmap APIs in `_vsscanf` `%[...]` handling (`RtlInitializeBitMap`, `RtlSetBits`, `RtlAreBitsSet/Clear`).
  - Depends on Windows constants/macros from `winternl.h`, `winnls.h`, `ntdll_misc.h`.

- **Integration role**
  - Provides low-level libc-compatible behavior inside Wine’s `ntdll`; many other modules rely on these semantics (including secure-CRT return conventions).

- **Risks**
  - Behavioral compatibility mismatches are likely in edge cases (`_vsscanf`, truncation semantics, base autodetection).
  - `_strupr` implementation appears suspicious (`*str += 'A' + 'a'`), likely causing incorrect conversion/corruption.
  - Many routines intentionally omit strict validation (matching native crash-prone behavior), so callers must be careful.

- **Study notes**
  - Validate secure-string API semantics against Windows tests first; they’re easy to regress.
  - Audit `_vsscanf` prefixes/width/suppression behavior against MSVCRT quirks.
  - Confirm suspected `_strupr` issue against upstream tests/history before changing.

---

## `sources/gaming/wine/dlls/ntdll/sync.c`

- **Purpose**
  - Implements synchronization primitives: run-once, critical sections, SRW locks, condition variables, futex-like waits, SLIST interlocked ops, RW resources, and barriers.

- **Important symbols / configuration**
  - Run-once: `RtlRunOnceBeginInitialize/Complete/ExecuteOnce`.
  - Critical section core: `RtlEnter/LeaveCriticalSection`, `RtlpWaitForCriticalSection`, optional debug info allocation.
  - SRW lock encoded state in `struct srw_lock` (`exclusive_waiters` bitfield + `owners` count).
  - Condition vars over `RtlWaitOnAddress`/`RtlWakeAddress*`.
  - Win32 futex emulation: `futex_queue[256]`, hashed by address, `NtWaitForAlertByThreadId` + alert wake APIs.
  - Barrier internals in `struct barrier_impl`.

- **Dependencies**
  - NT waits/signals: `NtWaitForSingleObject`, `NtReleaseSemaphore`, keyed events, alert-by-thread-id APIs.
  - Atomics/interlocked ops and Wine list utilities.
  - TEB/PEB for process/thread environment checks (shutdown/version/cpu count).

- **Integration role**
  - Concurrency substrate used broadly across `ntdll` and higher DLL layers; correctness here affects scheduler fairness, lock contention behavior, and app compatibility.

- **Risks**
  - Fairness/starvation behavior can differ subtly from Windows under load.
  - Mixed spin + wait paths and fallback lock encodings are race-prone if modified casually.
  - Barrier delete/wait interleavings are intentionally delicate; comments note Windows-like deadlock corner cases.

- **Study notes**
  - Map each primitive to its backing wait primitive (`NtWait*` vs `RtlWaitOnAddress`) before debugging.
  - For SRW and futex logic, reason on packed state transitions, not just API flow.
  - Use stress tests for simultaneous wake/sleep races; single-thread tests miss major bugs.

---

## `sources/gaming/wine/dlls/ntdll/thread.c`

- **Purpose**
  - Thread/runtime support for `ntdll`: debug channel output plumbing, thread create/exit/stack APIs, thread-local errno/error mode, active frame helpers, and Fiber Local Storage (FLS) management.

- **Important symbols / configuration**
  - Global `user_shared_data` mapped at `0x7ffe0000`.
  - Debug pipeline: `__wine_dbg_get_channel_flags`, `__wine_dbg_header`, `__wine_dbg_output`, per-thread `debug_info`.
  - Thread lifecycle: `RtlCreateUserThread`, `RtlExitUserThread`, `RtlCreateUserStack`, `RtlFreeUserStack`.
  - TEB helpers: `RtlPushFrame`, `RtlPopFrame`, `RtlGetFrame`, `_errno`, thread error mode getters/setters.
  - FLS subsystem: global `fls_data`, `RtlFlsAlloc/Free/SetValue/GetValue`, `RtlProcessFlsData`.

- **Dependencies**
  - NT thread/process syscalls (`NtCreateThreadEx`, `NtTerminateThread`, `NtSetInformationProcess`, etc.).
  - Activation context APIs during thread creation.
  - RTL heap and critical-section APIs for FLS global state.

- **Integration role**
  - Provides core per-thread runtime behavior that higher-level Win32/CRT logic assumes; especially important for loader/thread startup consistency and callback cleanup on thread teardown.

- **Risks**
  - FLS index/chunk bookkeeping is complex; off-by-one errors are easy (index 0 intentionally reserved).
  - Global FLS list + callbacks under lock can become contention/reentrancy-sensitive.
  - Debug output buffering can raise `STATUS_BUFFER_OVERFLOW` intentionally on oversized lines.

- **Study notes**
  - Understand FLS chunk math helpers first (`fls_chunk_size`, index mappings); they define all allocation/free logic.
  - Trace thread creation path with activation context suspended/resume behavior.
  - For diagnostics issues, inspect per-thread `debug_info` layout and flushing rules.

