# Research: sources/gaming/wine/dlls/kernel32/tests/heap.c

Source group: `group-018952-30b2288a15cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/kernel32/tests/heap.c`

### Purpose
Comprehensive Wine conformance test suite for Win32 heap-related APIs in `kernel32` (and some `ntdll` internals), validating behavior against Windows across normal, edge, invalid, debug-heap, and legacy `GlobalAlloc`/`LocalAlloc` semantics.

### Important symbols / configuration
- Dynamic API resolution via `load_functions()` for optional/undocumented entry points:
  - `HeapQueryInformation`, `HeapSetInformation`, `GetPhysicallyInstalledSystemMemory`
  - `RtlGetNtGlobalFlags`, `RtlGetUserInfoHeap`, `RtlSetUserValueHeap`, `RtlSetUserFlagsHeap`
- Undocumented/internal constants and structs used for layout validation:
  - Heap flags: `HEAP_ADD_USER_INFO`, `HEAP_PAGE_ALLOCS`, `HEAP_VALIDATE*`
  - Internal `struct heap` fields (`flags`, `force_flags`, magic `ffeeffee`)
  - `struct rtl_heap_entry` for `RtlWalkHeap` parity checks vs `HeapWalk`
- Core test drivers:
  - `test_HeapCreate`, `test_GlobalAlloc`, `test_LocalAlloc`
  - `test_block_layout`, `test_heap_checks`, `test_heap_tail_zeroing`
  - `test_debug_heap` + `test_child_heap` (child process with registry-driven `GlobalFlag`)
  - `test_GlobalMemoryStatus`, `test_GetPhysicallyInstalledSystemMemory`, `test_HeapSummary`
  - `test_heap_sizes`/`test_heap_size` for subheap growth and commit/reserve expectations

### Dependencies
- Win32/NT APIs: heap APIs, process/thread/event sync, virtual memory query, registry APIs, system info APIs.
- Wine test framework macros/utilities: `ok`, `todo_wine`, `broken`, `flaky`, `win_skip`, `wait_child_process`, context push/pop.
- Assumes ability to spawn subprocesses and (for some paths) write under:
  - `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options\...`
  - `HKLM\SYSTEM\CurrentControlSet\Control\Session Manager` (read for global flags)

### Integration role
- Acts as a behavioral contract for Wine’s heap implementation and compatibility shims.
- Covers both documented user-facing API behavior and de facto Windows quirks.
- Validates interactions between process heap internals, LFH enablement heuristics, debug flags, and legacy movable-handle allocators.

### Risks / fragility points
- Heavy reliance on undocumented internals (`struct heap`, `Rtl*` heap APIs, block layout assumptions).
- Platform/version sensitivity is explicit (`broken`, `todo_wine`, Win7-specific branches, flaky range checks).
- Potentially brittle timing/concurrency checks (`WaitForSingleObject` timeouts with helper thread).
- Debug-heap tests require privileged registry writes; can skip in restricted environments.
- Some tests intentionally touch tail/padding bytes beyond requested size, which can upset sanitizers/instrumented runtimes.

### Study notes
- `GlobalAlloc`/`LocalAlloc` are effectively wrappers over heap allocations plus handle metadata (`mem_entry`) and user-value flags; this file is a good map of that emulation model.
- LFH behavior is tested in stages: explicit enable, auto-enable pattern, and walk-layout manifestations.
- `test_child_heap` is key for understanding how NT global flags map to per-heap `flags`/`force_flags`.
- `test_block_layout` and `test_heap_tail_zeroing` contain the most precise expectations around padding/tail bytes/alignment and are useful when debugging allocator regressions.

