# Research: sources/gaming/wine/dlls/krnl386.exe16/wowthunk.c

Source group: `group-018974-73b861650959`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/krnl386.exe16/vxd.c`

**Purpose**
Implements Wine’s Win16/Win32 VxD bridge for `krnl386.exe16`: loading VxD DLLs, dispatching VxD calls by service ID, and emulating many classic VxD service entrypoints (especially Win32s).

**Important symbols and configuration**
- `struct vxd_module`, `vxd_modules[MAX_VXD_MODULES]`: global registry from file index -> loaded VxD module + `DeviceIoControl` proc.
- `struct vxdcall_service`, `vxd_services[]`: maps VxD service high word (`0x0001` VMM, `0x002a` VWIN32) to lazy-loaded `VxDCall`.
- `__wine_vxd_open()`, `__wine_vxd_get_proc()`: normalize/load `.vxd`, register modules, duplicate handles, recover per-module IO proc.
- `__regs_VxDCall()`: pops service from 32-bit stack, resolves target module, forwards to module `VxDCall`.
- `W32S_offset`, `W32S_APP2WINE`, `W32S_WINE2APP`: Win32s flat-address translation shim (`0x10000`) for Linux/LDT constraints.
- `__wine_vxd_win32s()`: very large service multiplexer (`0x0000..0x001f`) implementing memory/section/view APIs, module mapping, PSP init, etc.
- `vxd_section` critical section: protects shared module/service state.

**Dependencies**
- NT/Win32 APIs: `NtQueryInformationFile`, `VirtualAlloc/Free/Protect/Query`, `CreateFileMapping`, `MapViewOfFileEx`, `UnmapViewOfFile`, `FlushViewOfFile`, `DuplicateHandle`.
- Wine internals: `MapSL`, 16-bit global/task helpers, `DosFileHandleToWin32Handle`, `RtlImageNtHeader`, PE relocation parsing.
- Debug/logging: `TRACE`, `FIXME`, `ERR`, `WARN`.

**Integration role**
Acts as the compatibility boundary where 16-bit/Win32s-era software expects VxD semantics, while Wine maps behavior onto host Win32/NT primitives and Wine memory models.

**Risks / gaps**
- Many service cases are stubbed or partial (`FIXME` paths), so behavior can diverge from real Win9x/Win32s.
- Error mapping is coarse (`STATUS_NO_MEMORY` used for many unrelated failures).
- Global module table is fixed-size (`MAX_VXD_MODULES=32`) and process-shared; overflow and lifecycle/leak edge cases exist.
- `__wine_vxd_get_proc()` cannot resolve inherited cross-process VxD handles (explicitly noted).
- Win32s pointer translation is global/static and delicate; misuse in other call paths can corrupt address handling.
- `timer_thread` runs forever after allocation; no teardown path.

**Study notes**
- Start with `__wine_vxd_win32s()` service IDs; it is the highest-value behavior surface.
- Track every place using `W32S_APP2WINE/WINE2APP`; correctness depends on consistent translation.
- For loader behavior, follow `__wine_vxd_open` -> module registry -> `__wine_vxd_get_proc` lookup by file index.
- PE `MapModule` path includes manual section load + reloc fixups; it is a key nontrivial emulation block.

---

## `sources/gaming/wine/dlls/krnl386.exe16/wowthunk.c`

**Purpose**
Implements WOW generic thunk support: calling 16-bit code from 32-bit side, exception mediation for relay code, pointer/handle conversion helpers, and KERNEL32 WOW exports.

**Important symbols and configuration**
- Relay entrypoints from `relay16.s`: `wine_call_to_16`, `wine_call_to_16_regs`, `__wine_call_to_16_ret`, `__wine_call16_start/end`.
- `WOWTHUNK_Init()`: allocates selectors for thunk code and callback return stubs; initializes `call16_ret_addr`.
- `fix_selector()`: patches selector-pop faults inside relay code by zeroing bad selector on stack.
- `call16_handler()`: exception handler for 16-bit calls; handles unwind bookkeeping, emulation, and Win16 GP-handler redirection.
- `K32WOWGetVDMPointer*`, `K32WOWGlobal*16`, `K32WOWYield16`: compatibility wrappers for WOW32-facing APIs.
- `gdi_handle32()`, `K32WOWHandle32()`, `K32WOWHandle16()`: convert 16-bit handles <-> 32-bit handles, including GDI shared-handle-table path.
- `K32WOWCallback16Ex()`: core callback path; copies args to 16-bit stack, pushes return segptr, optionally passes register context, acquires/releases Win16 lock.

**Dependencies**
- Wine 16-bit runtime: selector allocators, LDT helpers, stack macros, Win16 scheduler/lock (`_EnterWin16Lock`, `Yield16`, `DirectedYield16`).
- Exception/runtime internals: `__wine_emulate_instruction`, `HasGPHandler16`, SEH structs.
- TEB/PEB and GDI shared memory structures (`TEB64`, `PEB64`, `GDI_SHARED_MEMORY`).

**Integration role**
This is the central WOW thunk glue used by forwarded KERNEL32 WOW exports and by mixed 16/32-bit execution paths. It ensures stack discipline, lock semantics, and minimal fault recovery when crossing boundaries.

**Risks / gaps**
- Assumes caller-prepared argument layout; incorrect `cbArgs`/convention from caller can silently corrupt 16-bit stack.
- Selector fault “fixup” is heuristic and narrowly scoped to known relay instruction patterns.
- Handle conversion has explicit unsupported/partial types (`WOW_TYPE_FULLHWND`, `HMETAFILE` warnings/fixmes).
- `K32WOWGetVDMPointer` notes missing size validation.
- Heavy reliance on Win16 lock ordering; misuse can deadlock or reentrancy-break mixed-task scheduling.

**Study notes**
- Read `K32WOWCallback16Ex()` first; it defines real call boundary mechanics.
- Pair `call16_handler()` with relay assembly to understand exception/unwind invariants.
- For handle bugs, inspect `K32WOWHandle32/16` type switch behavior and GDI shared-table lookup path.
- For scheduler issues, trace every path that conditionally skips lock handling with `WCB16_INTERRUPT`.

