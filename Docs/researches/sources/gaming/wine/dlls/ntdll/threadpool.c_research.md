# Research: sources/gaming/wine/dlls/ntdll/threadpool.c

Source group: `group-019244-7b0b53085909`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ntdll/threadpool.c`

- **Purpose**
  - Implements Wine `ntdll` threadpool behavior for both legacy RTL APIs (`RtlQueueWorkItem`, timer queue, wait registration, IO completion callback) and newer object-oriented `Tp*` APIs (work/timer/wait/io/pool/cleanup-group).

- **Important symbols / configuration**
  - Core types: `threadpool`, `threadpool_object`, `threadpool_instance`, `threadpool_group`.
  - Object kinds: `TP_OBJECT_TYPE_{SIMPLE,WORK,TIMER,WAIT,IO}`.
  - Global subsystems:
    - `timerqueue` with absolute/relative timer lists and a dedicated queue thread.
    - `waitqueue` bucketized waits (`MAXIMUM_WAITQUEUE_OBJECTS`) with per-bucket wait threads.
    - `ioqueue` IOCP-backed completion dispatch thread.
  - Worker scaling knobs: `max_workers`, `min_workers`, `THREADPOOL_WORKER_TIMEOUT`.
  - Legacy timer queue magic/validation: `TIMER_QUEUE_MAGIC`.

- **Dependencies**
  - Heavy use of NT primitives: `NtWaitFor*`, `NtCreateTimer/Event/IoCompletion`, `NtSetInformationFile`, `RtlCreateUserThread`, `RtlSleepConditionVariableCS`.
  - Wine infra: `wine/list.h`, `wine/debug.h`, `Rtl*` heap/locks/atomics.

- **Integration role**
  - This is central runtime scheduling/plumbing for asynchronous execution in Wine user-mode `ntdll`.
  - Bridges API contracts to internal queues and worker threads while preserving Windows-like callback lifetime and cancellation semantics.

- **Risks / edge cases**
  - High concurrency complexity (shared state across pool/timer/wait/io locks + refcounts).
  - Several partial behaviors marked as not fully native:
    - `RtlDeleteTimerQueueEx`: async completion event path explicitly FIXME/unimplemented.
    - Legacy IO completion poller notes missing additional threads for hung callbacks.
    - Environment features like activation context/persistent threads are FIXME in object init.
  - Sensitive counter management (`pending/running/associated`, `pending_count/skipped_count`) is correctness-critical; misuse can strand objects or release too early.

- **Study notes**
  - Trace lifecycle: `TpAlloc* -> tp_*_lock -> tp_object_initialize -> tp_object_submit/execute -> TpRelease*`.
  - Verify lock ordering assumptions (`pool->cs`, `waitqueue.cs`, `timerqueue.cs`, `ioqueue.cs`) before modifying.
  - Compare cancellation/wait semantics against Windows for `TpWaitFor*` + cleanup groups.

---

## FILE: `sources/gaming/wine/dlls/ntdll/time.c`

- **Purpose**
  - Provides NT time conversion/query helpers: FILETIME-style ticks, timezone conversions, elapsed-time decomposition, perf counter wrappers, tick count, and timezone queries.

- **Important symbols / configuration**
  - Constants: `TICKSPERSEC`, `TICKSPERMSEC`, epoch offsets (`SECS_1601_TO_1970`, `...1980`).
  - Core conversion APIs: `RtlTimeToTimeFields`, `RtlTimeFieldsToTime`, `RtlTimeToSecondsSince{1970,1980}`, inverse converters.
  - Query APIs: `RtlGetSystemTimePrecise` (via unix call), `RtlQueryPerformanceCounter/Frequency`, `NtGetTickCount`.
  - Timezone APIs: `RtlQueryTimeZoneInformation`, `RtlQueryDynamicTimeZoneInformation`, local/system conversions.

- **Dependencies**
  - NT system info (`NtQuerySystemInformation`), perf counter, shared user data (`user_shared_data`), unix bridge call `unix_system_time_precise`.

- **Integration role**
  - Canonical time math and compatibility layer used by higher-level Win32/NT APIs across Wine.

- **Risks / edge cases**
  - Explicitly ignores leap seconds in calendar conversions.
  - `RtlSetTimeZoneInformation` is stubbed to `STATUS_PRIVILEGE_NOT_HELD`.
  - `RtlQueryUnbiasedInterruptTime` has FIXME about bias subtraction.
  - Some conversions depend on 32-bit output bounds (`RtlTimeToSecondsSince*`).

- **Study notes**
  - Good place to validate epoch math and sign conventions (relative NT timeout/tick units).
  - Check cross-platform behavior of `unix_system_time_precise` for precision guarantees.

---

## FILE: `sources/gaming/wine/dlls/ntdll/unixlib.h`

- **Purpose**
  - Declares the ntdll<->Unix bridge call surface: parameter structs and dispatch IDs for unixlib calls.

- **Important symbols / configuration**
  - Param structs for operations like debug write, fd/handle translation, `spawnvp`, SO DLL loading, builtin unwind dispatch.
  - Dispatch enum `ntdll_unix_funcs` including `unix_system_time_precise`.
  - Shared handle: `extern unixlib_handle_t __wine_unixlib_handle`.

- **Dependencies**
  - `wine/unixlib.h` ABI and NT/Wine handle/types.

- **Integration role**
  - Thin contract layer ensuring both sides agree on call IDs and payload layout.

- **Risks / edge cases**
  - Enum ordering and struct layout are ABI-sensitive; accidental reordering breaks dispatch.
  - Pointer-containing payloads require strict process/address-space assumptions.

- **Study notes**
  - Treat this header as interface-stable; audit all users when adding enum entries.

---

## FILE: `sources/gaming/wine/dlls/ntdll/unwind.c`

- **Purpose**
  - Implements structured exception unwinding/runtime function lookup across non-i386 targets, with architecture-specific engines (ARM64/ARM/x86-64), dynamic function table registration, and C-specific exception handlers.

- **Important symbols / configuration**
  - Dynamic unwind registration:
    - `RtlInstallFunctionTableCallback`
    - `RtlAddGrowableFunctionTable`, `RtlGrowFunctionTable`, `RtlDeleteGrowableFunctionTable`, `RtlDeleteFunctionTable`
    - global `dynamic_unwind_list` + `dynamic_unwind_section`.
  - Lookup/unwind entry points:
    - `RtlLookupFunctionTable`, `RtlLookupFunctionEntry`
    - `RtlVirtualUnwind2` / `RtlVirtualUnwind`
    - `__C_specific_handler`, `RtlUnwind`, `_local_unwind`.
  - Substantial opcode interpreters for ARM64/ARM unwind metadata and x64 UNWIND_INFO parsing.

- **Dependencies**
  - PE loader metadata (`LdrFindEntryForAddress`, `RtlImageDirectoryEntryToData`), architecture context structs, `unwind.h` context conversion helpers, NT exception machinery.

- **Integration role**
  - Core EH stack walking and handler dispatch for language runtimes/SEH; correctness here impacts crash handling, C++ EH, and unwinder-based diagnostics.

- **Risks / edge cases**
  - Very high complexity and arch-specific branching.
  - Multiple FIXME/TODO paths (`limit_low/high` unsupported, some opcode/condition handling incomplete).
  - Metadata corruption or invalid pointers can trigger access violations; code uses guarded exception blocks in critical paths.
  - Behavior differences around prolog/epilog detection can cause subtle unwind mismatches.

- **Study notes**
  - For modifications, isolate by architecture path first.
  - Regression test around dynamic function tables and chained unwind info is essential.
  - Verify `RtlVirtualUnwind2` parity with Windows for edge prolog/epilog PCs.

---

## FILE: `sources/gaming/wine/dlls/ntdll/unwind.h`

- **Purpose**
  - Provides inline helpers for ARM64EC/x64 context translation and flag/status register conversion used by unwind logic.

- **Important symbols / configuration**
  - Flag mapping: `ctx_flags_x64_to_arm`, `ctx_flags_arm_to_x64`.
  - Status register conversions: `eflags_to_cpsr`, `cpsr_to_eflags`, `mxcsr_to_fpcsr`, `fpcsr_to_mxcsr`.
  - Full context translators: `context_x64_to_arm`, `context_arm_to_x64`.

- **Dependencies**
  - Windows context type definitions from `winnt.h`/base headers.

- **Integration role**
  - Glue layer enabling mixed-mode unwind handling (notably ARM64EC interop in `unwind.c`).

- **Risks / edge cases**
  - Mapping is selective/transformative; some registers are synthesized or zeroed.
  - Bit-level conversion bugs here would cascade into wrong unwind state or incorrect exception resumption.

- **Study notes**
  - Keep this in sync with ABI expectations for ARM64EC context layout changes.
  - Unit-style validation for round-trip conversions is high value.

---

## FILE: `sources/gaming/wine/dlls/ntdll/version.c`

- **Purpose**
  - Implements Wine’s reported Windows version model, initialization from config/registry, and NT version query/verification APIs.

- **Important symbols / configuration**
  - Version catalog: `VersionData[]` (from Win20 through Win11 presets).
  - Name mapping: `version_names[]` for config string parsing.
  - Runtime state: `current_version`, `wine_version`.
  - Init path: `version_init()` reads `HKCU\Software\Wine` and AppDefaults, then falls back to NT/Win9x registry keys.
  - Public APIs: `RtlGetVersion`, `RtlGetNtVersionNumbers`, `RtlVerifyVersionInfo`, `VerSetConditionMask`, `RtlGetProductInfo`.

- **Dependencies**
  - NT registry/sysinfo APIs, PEB fields (`NtCurrentTeb()->Peb->OS*`), Wine system version query (`SystemWineVersionInformation`).

- **Integration role**
  - Central compatibility switch affecting app behavior, manifest/version checks, installer logic, and OS feature gating.

- **Risks / edge cases**
  - Hardcoded defaults may lag modern Windows build semantics.
  - Some semantics intentionally approximate/native-divergent (`FIXME` notes, product type simplification, suite mask gaps).
  - `current_version` must be initialized before callers; comment notes intentional crash risk if accessed too early.

- **Study notes**
  - Validate config precedence: AppDefaults per-exe value overrides global.
  - Version-compare logic in `RtlVerifyVersionInfo` is subtle; test mixed condition masks and chained comparisons.

