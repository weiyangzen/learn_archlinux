# Research: sources/gaming/wine/dlls/ntdll/handletable.c

Source group: `group-019237-b9754fe0d009`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/ntdll/env.c`
- **Purpose:** Implements NTDLL environment/process-parameter APIs: environment block create/query/set/expand, current environment swap, process parameter normalize/denormalize, process parameter construction/destruction, and early process-parameter initialization.
- **Important symbols/config:** `get_env_length()`, `ENV_FindVariable()`, `RtlQueryEnvironmentVariable[_U]()`, `RtlSetEnvironmentVariable()`, `RtlExpandEnvironmentStrings[_U]()`, `RtlCreateProcessParametersEx()`, `RtlNormalizeProcessParams()`, `RtlDeNormalizeProcessParams()`, `init_user_process_params()`, `set_wow64_environment()`, `PROCESS_PARAMS_FLAG_NORMALIZED`.
- **Dependencies:** Heavy use of PEB/TEB (`NtCurrentTeb()->Peb`), heap APIs (`RtlAllocateHeap/RtlFreeHeap/RtlReAllocateHeap`), NT virtual-memory/process APIs, Unicode helpers, image header/machine detection, and Wow64 helpers.
- **Integration role:** Core bridge between process startup state and Win32-visible environment/process metadata; ensures architecture-specific vars (`PROCESSOR_ARCHITECTURE`, `PROCESSOR_ARCHITEW6432`, ProgramFiles variants) are coherent under WoW64 and native modes.
- **Risks:** Concurrency relies on `FastPebLock` discipline; environment block math/copies are length-sensitive; `RtlExpandEnvironmentStrings_U()` has a noted overflow FIXME; behavior around missing vars and truncation is intentionally Windows-compatible but subtle.
- **Study notes:** Track the double-NULL environment format and pointer normalization model (relative vs absolute pointers in `RTL_USER_PROCESS_PARAMETERS`); verify how callers expect `STATUS_BUFFER_TOO_SMALL` vs partial copy semantics.

### `sources/gaming/wine/dlls/ntdll/error.c`
- **Purpose:** Maintains thread-local NT/Win32 last-error state and NTSTATUS→Win32 error translation.
- **Important symbols/config:** `RtlNtStatusToDosErrorNoTeb()`, `RtlNtStatusToDosError()`, `RtlGetLastNtStatus()`, `RtlGetLastWin32Error()`, `RtlSetLastWin32Error()`, `RtlSetLastWin32ErrorAndNtStatusFromNtStatus()`.
- **Dependencies:** TEB fields (`LastStatusValue`, `LastErrorValue`) and `map_status()` table from `error.h`.
- **Integration role:** Central error propagation layer used by ntdll subsystems after NTSTATUS-returning operations.
- **Risks:** Mapping gaps emit warnings and return `ERROR_MR_MID_NOT_FOUND`; special-case NTSTATUS ranges (`0xc001`, `0x8007`, `0xc007`) bypass generic mapping.
- **Study notes:** When debugging API-level failures, inspect both NTSTATUS and Win32 last-error because this file controls their coupling.

### `sources/gaming/wine/dlls/ntdll/exception.c`
- **Purpose:** Implements exception dispatch/control flow, vectored exception/continue handler management, unhandled exception filter plumbing, debug/assert helpers, stack backtrace helpers, and extended context/XSTATE utilities.
- **Important symbols/config:** `dispatch_exception()`, `add/remove_vectored_handler()`, `call_vectored_handlers()`, `RtlAdd/RemoveVectoredExceptionHandler()`, `RtlSetUnhandledExceptionFilter()`, `call_unhandled_exception_handler()`, `RtlRaiseStatus()`, `RtlCaptureStackBackTrace()`, `RtlGetExtendedContextLength2()`, `RtlInitializeExtendedContext2()`, `RtlLocateExtendedFeature2()`, `RtlCopyContext()`, `RtlCopyExtendedContext()`.
- **Dependencies:** SEH helpers (`call_seh_handlers`, `NtContinue`, `NtRaiseException`), TEB/PEB callback table, encoded pointers, shared XSTATE config (`user_shared_data->XState`), arch-specific context layouts.
- **Integration role:** Core runtime exception pipeline for Wine user-mode execution; also provides modern CPU context feature handling needed by debuggers/unwinders/instrumentation.
- **Risks:** Hard-coded context copy ranges/offsets are arch-fragile; custom `XSTATE_CONFIGURATION` is explicitly unsupported; global unhandled filter pointer is unsynchronized; handler removal during callback relies on refcount protocol correctness.
- **Study notes:** Separate mental models: (1) dispatch path (`vectored -> SEH -> unhandled`), (2) context/XSTATE serialization rules (compacted vs non-compacted, feature masks, alignment).

### `sources/gaming/wine/dlls/ntdll/handletable.c`
- **Purpose:** Provides RTL handle table reserve/commit allocator with freelist-based handle management and validity checks.
- **Important symbols/config:** `RtlInitializeHandleTable()`, `RtlDestroyHandleTable()`, `RtlpAllocateSomeHandles()`, `RtlAllocateHandle()`, `RtlFreeHandle()`, `RtlIsValidHandle()`, `RtlIsValidIndexHandle()`.
- **Dependencies:** NT VM APIs (`NtAllocateVirtualMemory`, `NtFreeVirtualMemory`), `RTL_HANDLE_TABLE`/`RTL_HANDLE`.
- **Integration role:** Generic table utility for components needing indexable pseudo-handles rather than kernel handles.
- **Risks:** No internal locking (caller must serialize); free path does not validate handle ownership/alignment first; validity depends on low-bit tagging convention of `Handle->Next` (must be set by allocation consumer path).
- **Study notes:** Confirm who sets/clears allocated-bit semantics in broader codebase; this file prepares structure and freelist mechanics but not full safety policy.

### `sources/gaming/wine/dlls/ntdll/heap.c`
- **Purpose:** Main Wine NTDLL heap allocator: classic heap + large-block VM allocations + LFH frontend + debug validation/walk/query APIs.
- **Important symbols/config:** Core structs (`heap`, `SUBHEAP`, `block`, `ARENA_LARGE`, LFH `group/bin`), flags (`HEAP_*`, `BLOCK_FLAG_*`), APIs (`RtlCreateHeap`, `RtlAllocateHeap`, `RtlFreeHeap`, `RtlReAllocateHeap`, `RtlDestroyHeap`, `RtlSizeHeap`, `RtlValidateHeap`, `RtlWalkHeap`, `RtlQuery/SetHeapInformation`), LFH controls (`bin_try_enable`, `compat_info`), delayed free ring (`MAX_FREE_PENDING`).
- **Dependencies:** NT VM allocation/decommit, critical sections and interlocked ops, PEB global flags (`RtlGetNtGlobalFlags()`), TEB affinity field (`HeapVirtualAffinity`), list/slist helpers.
- **Integration role:** Process-wide memory backbone (`process_heap`) used across ntdll and higher layers; emulates Windows heap behavior including compatibility/debug modes and partial API stubs.
- **Risks:** Complex concurrency (standard heap lock + lock-free-ish LFH paths); metadata corruption can cascade; several behaviors are stubs/partial (`RtlCompactHeap`, `RtlQueryProcessHeapInformation`, limited info classes); size/threshold logic and 4GB caps are subtle and architecture-sensitive.
- **Study notes:** Best read in layers: block metadata model -> free-list allocator -> large allocations -> LFH group lifecycle -> validation/debug paths; pay attention to transitions between LFH and standard backend.

### `sources/gaming/wine/dlls/ntdll/large_int.c`
- **Purpose:** Implements RTL large-integer math/conversion helpers plus i386 compiler-runtime 64-bit helper routines/assembly entry points.
- **Important symbols/config:** Arithmetic helpers (`RtlLargeIntegerAdd/Subtract/...`), division/multiply helpers (`RtlExtended*`, `RtlEnlarged*`), conversion (`RtlLargeIntegerToChar`, `RtlInt64ToUnicodeString`), atomic compare-exchange 64-bit, i386 helpers (`_alldiv`, `_allmul`, `_allrem`, `_aulldiv`, `_aullrem`, `_allshl/_allshr/_aullshr`, `_alldvrm/_aulldvrm`), `udivmod()` core routine.
- **Dependencies:** Arch guards (`_WIN64`, `__i386__`), inline asm/`wine/asm.h`, NTSTATUS + UNICODE_STRING types.
- **Integration role:** Supplies ABI-compatible math/runtime primitives needed by 32-bit builds and by callers expecting Windows RTL semantics.
- **Risks:** Intentional behavioral differences from native are documented (notably base `0` acceptance and large-value conversion quirks); divide-by-zero handling follows underlying operations (no explicit guard); shift semantics rely on compiler/arch assumptions in some paths.
- **Study notes:** Distinguish portable C helpers vs ABI glue assembly; comments explicitly document compatibility deviations that are important for bug triage.

