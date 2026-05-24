# Research: sources/gaming/wine/dlls/kernel32/tests/virtual.c

Source group: `group-018959-b22f37109fef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/kernel32/tests/virtual.c`

### Purpose
Comprehensive Wine conformance test suite for Windows virtual memory behavior across `kernel32` + `ntdll` APIs.  
It validates allocation/protection/mapping semantics, cross-process memory I/O, guard pages, write-watch, DEP/ATL thunk edge cases, and memory-ordering effects (`FlushProcessWriteBuffers`).

### Important symbols and configuration
- Global runtime probes:
  - `si` (`SYSTEM_INFO`), `is_wow64`
  - Dynamic function pointers like `pNtCreateSection`, `pNtMapViewOfSection`, `pNtQuerySection`, `pGetWriteWatch`, `pPrefetchVirtualMemory`, `pFlushProcessWriteBuffers`
- Entry and orchestration:
  - `START_TEST(virtual)` loads APIs, checks WOW64, dispatches all test blocks.
  - Child-process modes via CLI args: `"sleep"`, `"sharedmem"`, `"sharedmemro"`.
- Major test blocks:
  - `test_VirtualAllocEx`, `test_VirtualAlloc`, `test_VirtualProtect`
  - `test_MapViewOfFile`, `test_CreateFileMapping`, `test_mappings`/`test_mapping`
  - `test_write_watch`, `test_guard_page` (i386), `test_stack_commit` (x86/x64)
  - `test_atl_thunk_emulation` (i386 DEP/exception behavior)
  - `test_PrefetchVirtualMemory`, `test_ReadProcessMemory`, `test_FlushProcessWriteBuffers`
- Key constants/helpers:
  - `MAPPING_SIZE`, access/protection conversion helpers (`file_access_to_prot`, `map_prot_to_access`, `is_compatible_*`)
  - frequent `todo_wine` / `broken(...)` expectations encode known Windows-version divergences.

### Dependencies
- Headers: Win32 + NT internals (`winbase.h`, `winnt.h`, `winternl.h`, `ntstatus.h`, etc.).
- Wine test harness: `wine/test.h` (`ok`, `todo_wine`, `broken`, `win_skip`, `trace`).
- Runtime reliance on optional exports from `kernel32`, `kernelbase`, `ntdll`.
- Arch-conditional behavior:
  - i386-only DEP/ATL thunk/vectored exception tests.
  - x86/x64 stack commit test.
- Uses GUI subsystem APIs for ATL thunk tests (`RegisterClassExA`, `SendMessageA`, window proc trampolines).

### Integration role
- Acts as a behavioral contract for Wine’s virtual memory subsystem and NT mapping/protection compatibility.
- Bridges user-mode Win32 APIs and NT native APIs by testing both and comparing expected statuses/errors.
- Encodes cross-version Windows quirks to prevent regressions while allowing tolerated deviations (`todo_wine`, `broken`).

### Risks / fragility points
- Highly timing/scheduler sensitive paths:
  - pipe/overlapped I/O + write-watch,
  - multithreaded store-buffer litmus test.
- OS/CPU feature dependence:
  - NX/DEP, WOW64 differences, optional APIs, processor count (`FlushProcessWriteBuffers` logic).
- Uses deprecated probes (`IsBadReadPtr`/`IsBadWritePtr`/`IsBadCodePtr`) whose semantics are legacy and inconsistent.
- i386 ATL thunk tests mutate process execute flags and rely on exception choreography; easy to break if execution environment differs.
- Large matrix tests are broad but can mask root cause unless narrowed to specific map/protection combos.

### Study notes
- Start with `START_TEST` to understand feature gating and run order.
- For mapping semantics, focus on:
  - `test_mapping()` plus helpers (`file_access_to_prot`, `is_compatible_access`, `map_prot_written`).
- For NT-vs-Win32 differences, inspect paired calls in:
  - `test_VirtualAllocEx`, `test_MapViewOfFile`, `test_NtAreMappedFilesTheSame`.
- For hard-to-debug behavior, prioritize:
  - `test_write_watch` (many corner cases),
  - `test_atl_thunk_emulation` (DEP + exception interactions),
  - `test_FlushProcessWriteBuffers` (memory ordering expectations).

