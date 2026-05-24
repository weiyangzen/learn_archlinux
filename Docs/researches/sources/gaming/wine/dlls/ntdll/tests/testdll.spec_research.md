# Research: sources/gaming/wine/dlls/ntdll/tests/testdll.spec

Source group: `group-019254-1f243604a199`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/ntdll/tests/sync.c`

- **Purpose**
  - Large conformance suite for NT synchronization primitives in `ntdll`: events, keyed events, mutants (mutex), semaphores, `RtlWaitOnAddress`, RTL resources (`RTL_RWLOCK`), thread-alert APIs, I/O completion scheduling semantics, `NtDelayExecution`/`SleepEx`, and RTL barriers.
- **Important symbols / configuration**
  - Dynamic imports via `GetProcAddress` into many `pNt*` / `pRtl*` pointers.
  - Core test entrypoints: `test_event`, `test_keyed_events`, `test_mutant`, `test_semaphore`, `test_wait_on_address`, `test_resource`, `test_tid_alert`, `test_completion_port_scheduling`, `test_delayexecution`, `test_barrier`.
  - Uses explicit rights constants (`KEYEDEVENT_WAIT`, `KEYEDEVENT_WAKE`) and named objects under `\BaseNamedObjects\...`.
  - Heavy use of `broken(...)` / `todo_wine` for known Windows-version differences.
- **Dependencies**
  - `ntdll` NT syscalls + RTL helpers, Win32 threading/synchronization APIs, Wine test framework (`ok`, `win_skip`, `winetest_push_context`).
- **Integration role**
  - Defines expected kernel/user synchronization behavior Wine must match; guards against regressions in low-level scheduler/locking paths.
- **Risks**
  - Timing-sensitive checks (`Sleep`, timeout ranges, close-while-waiting) can be flaky under load/slow CI.
  - Cross-version behavior divergence is extensive; changing one primitive may break multiple seemingly unrelated assertions.
  - Barrier and completion-port tests exercise race windows that are hard to reproduce deterministically.
- **Study notes**
  - Treat as behavior spec for edge cases: invalid handles/params, access-right mapping, abandoned-object semantics, alert delivery ordering, and close semantics during waits.

---

### `sources/gaming/wine/dlls/ntdll/tests/testdll.c`

- **Purpose**
  - Minimal helper DLL used by thread tests to detect whether thread attach/detach notifications fire.
- **Important symbols / configuration**
  - Exported globals: `seen_thread_attach`, `seen_thread_detach`.
  - `DllMain()` sets flags on `DLL_THREAD_ATTACH` / `DLL_THREAD_DETACH`.
- **Dependencies**
  - Plain Win32 DLL entrypoint behavior.
- **Integration role**
  - Loaded by `thread.c` (`test_skip_thread_attach`) to validate `THREAD_CREATE_FLAGS_SKIP_THREAD_ATTACH`.
- **Risks**
  - Global state persists per module load; tests must ensure clean load/unload sequence.
- **Study notes**
  - This file is intentionally tiny; correctness comes from interaction with loader/thread creation flags in `thread.c`.

---

### `sources/gaming/wine/dlls/ntdll/tests/testdll.spec`

- **Purpose**
  - Wine spec file exporting helper globals from `testdll`.
- **Important symbols / configuration**
  - `@ extern seen_thread_attach`
  - `@ extern seen_thread_detach`
- **Dependencies**
  - Wine build/export system (`.spec` mechanism).
- **Integration role**
  - Makes `GetProcAddress()` in `thread.c` able to read thread attach/detach flags.
- **Risks**
  - Export name mismatch would silently break `test_skip_thread_attach`.
- **Study notes**
  - Keep in sync with symbol names in `testdll.c`.

---

### `sources/gaming/wine/dlls/ntdll/tests/thread.c`

- **Purpose**
  - Conformance tests for thread/process creation and APC-related NT behavior.
- **Important symbols / configuration**
  - Dynamic imports: `NtCreateThreadEx`, `NtSuspendProcess`, `NtResumeProcess`, `NtQueueApcThreadEx/Ex2`, `NtAllocateReserveObject`, WOW64/machine helpers.
  - Key tests: hidden-from-debugger flag behavior, unique TEB per thread, `_errno` TLS slot wiring, `NtCreateUserProcess`, bypass-process-freeze flag, APC queue semantics, skip-thread-attach behavior, ARM64 skip-loader-init path.
  - Environment detection: `is_wow64`, `old_wow64`, `is_arm64_native_machine`.
- **Dependencies**
  - `ntdll`, `kernel32`, TEB/PEB structures, test resource extraction (`testdll.dll` embedded resource).
- **Integration role**
  - Validates advanced thread flags and ABI-sensitive behavior that many runtimes/debuggers depend on.
- **Risks**
  - Architecture/version-specific branches are complex (WOW64, ARM64 native machine, old Windows behavior).
  - Uses low-level assumptions (TEB fields, machine-specific executable code blob) that are fragile across platform changes.
- **Study notes**
  - Good reference for semantics of `THREAD_CREATE_FLAGS_*` and APC reserve-object contracts.

---

### `sources/gaming/wine/dlls/ntdll/tests/threadpool.c`

- **Purpose**
  - Extensive test suite for native threadpool APIs (`Tp*`) plus older `RtlQueueWorkItem` / `RtlRegisterWait`, and kernel32 threadpool I/O wrappers.
- **Important symbols / configuration**
  - Dynamic import table for `TpAlloc*`, `TpSet*`, `TpWait*`, `TpRelease*`, callback-instance helpers, and kernel32 `CreateThreadpoolIo` family.
  - Major areas: simple/work callbacks, cleanup groups and cancellation callbacks, disassociation behavior, timers/window coalescing, waits (single/multi, timeout/cancel/closure), TP I/O completion behavior and cancellation semantics.
  - Uses controlled pools (`TpSetPoolMaxThreads`) to force ordering/cancellation scenarios.
- **Dependencies**
  - `ntdll` threadpool internals, kernel32 threadpool front-end, overlapped I/O on named pipes, Wine test macros.
- **Integration role**
  - Behavioral contract for Wine’s threadpool implementation compatibility across many edge cases and object lifecycles.
- **Risks**
  - Highly timing/race-sensitive; many tests rely on short sleeps and expected scheduling order.
  - Distinguishes subtle API differences (`Tp*` NTSTATUS vs kernel32 error conventions).
  - Potential nondeterminism on slow or heavily loaded runners.
- **Study notes**
  - Use this as a map of cleanup-group semantics, callback lifetime rules, and I/O callback cancellation behavior.

---

### `sources/gaming/wine/dlls/ntdll/tests/time.c`

- **Purpose**
  - Tests for time conversion, timer resolution, performance counters, timezone info, and user-shared-data time fields.
- **Important symbols / configuration**
  - Dynamic imports: `RtlTimeToTimeFields`, `RtlTimeFieldsToTime`, `NtQueryPerformanceCounter`, `NtQuerySystemInformation`, timezone query APIs, `RtlQueryUnbiasedInterruptTime`, auxiliary-counter conversion APIs.
  - Architecture-conditional QPC-bypass checks (x86/x64 non-ARM64EC), including hypervisor shared page math.
  - Timer resolution checks via `NtQueryTimerResolution` / `NtSetTimerResolution` with tolerance (`TIMER_LEEWAY`).
- **Dependencies**
  - `ntdll`, `kernelbase` (aux-counter conversion wrappers), `KUSER_SHARED_DATA` at `0x7ffe0000`, platform intrinsics (`__rdtsc`).
- **Integration role**
  - Verifies low-level timing primitives and shared-data consistency expected by apps and perf-sensitive code.
- **Risks**
  - Hardware/VM dependent behavior (QPC source, hypervisor flags).
  - Timing/order assertions may be noisy; some already marked `todo_wine`/`broken`.
  - Global timer resolution manipulation can be influenced by other processes.
- **Study notes**
  - Especially useful for understanding Windows time base relationships: system time, interrupt time, tick count, QPC, and timezone data projection through `NtQuerySystemInformation`.

