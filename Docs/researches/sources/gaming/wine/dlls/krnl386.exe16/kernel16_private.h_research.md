# Research: sources/gaming/wine/dlls/krnl386.exe16/kernel16_private.h

Source group: `group-018972-eb5583b4b433`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/krnl386.exe16/kernel.c`
- **Purpose:** Core 16-bit kernel bootstrap and compatibility shims for Win16-in-Wine, including process/thread attach lifecycle, early thunk/DOS init, and many KERNEL ordinal implementations.
- **Important symbols/configuration:** `DllMain`, `KERNEL_DllEntryPoint` (ordinal 669), `thread_attach/thread_detach`, `NE_SetEntryPoint` patching for special ordinals (`__WINFLAGS`, `__FLATCS`, BIOS/DOS selectors), `GetVersion16`, `GetWinFlags16`, `SetProcessDword/GetProcessDword`, Win32 wait/event wrappers that release/restore thunk lock.
- **Dependencies:** Heavy use of internal kernel16 subsystems (`WOWTHUNK_Init`, `DOSMEM_Init`, `TASK_*`, `GLOBAL_CreateBlock`, selector helpers), plus Win32/NT APIs (`RtlGetVersion`, `NtRaiseException`, `CreateEventW`, `WaitFor*`, `GetStartupInfoW`).
- **Integration role:** Acts as the runtime glue between 16-bit module exports and modern host behavior, and initializes module-global entrypoints consumed by other Win16 modules and loader code.
- **Risks:** Many deliberate stubs (`DiagOutput`, `Get/SetWinDebugInfo`, boost APIs), compatibility hacks, pointer truncation (`GPD_PDB`), non-lazy 64KB stack allocation per thread, and permissive legacy string helpers (`lstrcat16`, `UnicodeToAnsi16` with huge output limit).
- **Study notes:** Read first in execution order: `DllMain` -> `KERNEL_DllEntryPoint` -> thread/task setup; then inspect thunk-lock-aware wrappers to understand Win16/Win32 scheduling safety.

### `sources/gaming/wine/dlls/krnl386.exe16/kernel16_private.h`
- **Purpose:** Private ABI/contracts for `krnl386.exe16`: NE module/segment structures, relay/thunk layouts, selector helpers, DOS/global/task APIs, and per-thread Win16 kernel state.
- **Important symbols/configuration:** `NE_MODULE`, `SEGTABLEENTRY`, `THHOOK`, `kernel_thread_data`, `stack16_push/pop`, `stack32_push/pop`, `NE_*`/`TASK_*`/`DOSMEM_*` extern contracts, `DEFINE_REGS_ENTRYPOINT` asm macro.
- **Dependencies:** Win16/NT headers plus Wine internal assembly and descriptor types; tightly coupled to TEB layout (`SystemReserved1`) and x86 segmented model.
- **Integration role:** Shared foundation header used by loader, segment manager, local heap, tasking, and thunking; defines in-memory formats that must stay binary-compatible.
- **Risks:** Packed structs/bitfields and inline asm are architecture/ABI fragile; macros assume valid mapped memory and offsets; TEB size assertion prevents silent overflow but not misuse.
- **Study notes:** Treat this as the schema file; map each major `.c` file back to these structs/macros before reasoning about behavior.

### `sources/gaming/wine/dlls/krnl386.exe16/krnl386.exe16.spec`
- **Purpose:** Export map defining Win16 KERNEL ordinals/names/calling conventions and Win32-side thunk exports for the same module.
- **Important symbols/configuration:** Ordinal ranges by platform/version (Win3.x, Win95, WinNT, Win98), `stub` vs implemented mappings, `equate` data exports, varargs/register calling forms, wine-internal exports (`__wine_*`).
- **Dependencies:** Must match C implementations across `kernel.c`, `local.c`, `ne_module.c`, `ne_segment.c`, registry wrappers, and thunk helpers.
- **Integration role:** Source of truth for linker/export behavior and compatibility surface; drives how 16-bit callers resolve APIs and how 32-bit WOW helpers are exposed.
- **Risks:** Documented ordinal conflicts/duplicates (e.g., 215/507/508/531+), guessed names, and many stubs can cause app-specific breakage if assumptions differ from native Windows.
- **Study notes:** Use this as an index: start from failing ordinal -> map to function -> inspect implementation/stub status.

### `sources/gaming/wine/dlls/krnl386.exe16/local.c`
- **Purpose:** Implements 16-bit local heap manager (fixed/moveable/discardable blocks, handle tables, compaction) plus Win95-style undocumented Local32 heap APIs.
- **Important symbols/configuration:** `LOCALARENA`, `LOCALHEAPINFO`, `LOCALHANDLEENTRY`, free-list manipulation helpers, `LocalAlloc16/LocalReAlloc16/LocalFree16`, `LocalCompact16`, `LocalNotify16`, `Local32Init16` and `Local32*` family.
- **Dependencies:** Uses segmented memory mapping (`MapSL`, `CURRENT_DS`), global16 allocation APIs, selector APIs, and module data (`NE_GetPtr`, `NE_SEG_TABLE`).
- **Integration role:** Core allocator for per-module DGROUP local memory and compatibility behaviors used by USER/GDI-style Win16 code paths.
- **Risks:** High-complexity in-place compaction and moveable-handle updates; many pointer reload points after compaction/growth; partial/stubbed features (`LocalShrink16`, `Local32First/Next`); potential fragmentation/corruption bugs are hard to diagnose.
- **Study notes:** Model invariants first (arena ring + free ring + handle tables), then trace `LocalReAlloc16` and `LOCAL_Compact` as the most behavior-dense paths.

### `sources/gaming/wine/dlls/krnl386.exe16/ne_module.c`
- **Purpose:** NE module loader/manager: parse/build in-memory NE modules, load native/builtin 16-bit modules, maintain module list/refcounts, start Win16 tasks, and bridge module handles across 16/32-bit.
- **Important symbols/configuration:** `build_module`, `MODULE_LoadModule16`, `NE_DoLoadModule`, `NE_LoadDLLs`, `NE_StartTask`, `LoadModule16/LoadLibrary16/FreeModule16`, `GetModuleHandle16`, `GetProcAddress16`, `MapHModuleLS/SL`.
- **Dependencies:** Segment manager (`NE_CreateAllSegments`, `NE_LoadAllSegments`), task subsystem, DOS memory init, thunk lock release/restore, global16 object ownership, Win32 loader for builtin wrappers.
- **Integration role:** Central orchestration layer for all NE lifecycle events and dependency loading; coordinates with `ne_segment.c` for memory/relocs and with kernel entry bootstrap for runtime init.
- **Risks:** Complex error/cleanup paths with historical compatibility hacks; basename/case-insensitive matching can resolve unintended modules; mixed builtin/native ownership/refcount handling is subtle.
- **Study notes:** Follow load paths separately: native NE file mapping vs builtin embedded NE; then follow task startup path for EXE modules.

### `sources/gaming/wine/dlls/krnl386.exe16/ne_segment.c`
- **Purpose:** Segment allocation/loading and relocation for NE modules, including self-loading module support and DLL init entrypoint sequencing.
- **Important symbols/configuration:** `NE_LoadSegment`, `apply_relocations`, relocation type/address constants, `NE_CreateSegment`, `NE_FixupSegmentPrologs`, `NE_InitializeDLLs`, `NE_DllProcessAttach`, `MyAlloc16`.
- **Dependencies:** NE metadata from `kernel16_private.h`, global16 alloc/selectors, module import tables, WOW callback machinery, USER signal proc, thunking.
- **Integration role:** Executes low-level image materialization after module parse: allocates segment memory, copies/iterates segment data, applies fixups, patches prologs, and runs DLL init hooks.
- **Risks:** Relocation failures may patch unresolved targets to `0xdeadbeef`; iterated-segment decoding is explicitly under-documented; self-loading callback flow trusts module-provided code and custom stack handling.
- **Study notes:** Validate segment state transitions (`ALLOCATED`, `LOADED`, reloc applied) and understand additive vs chained relocation logic for debugging bad code pointers.

### `sources/gaming/wine/dlls/krnl386.exe16/registry.c`
- **Purpose:** Thin Win16 registry API wrappers that forward to `advapi32` ANSI registry functions.
- **Important symbols/configuration:** Lazy `init_func_ptrs`, function-pointer table (`pReg*`), `fix_win16_hkey` remapping Win16 root key `0/1` to `HKEY_CLASSES_ROOT`.
- **Dependencies:** `advapi32.dll` dynamic loading and classic registry APIs (`RegOpenKeyA`, `RegSetValueExA`, etc.).
- **Integration role:** Provides KERNEL ordinals 216–227 compatibility without reimplementing registry logic.
- **Risks:** Initialization is not synchronized; missing `GetProcAddress` checks after load; fatal `ExitProcess(1)` if `advapi32` load fails; legacy size-masking hack in `RegQueryValue16`.
- **Study notes:** Mostly passthrough behavior; focus on key normalization and data-length semantics differences from strict Win32 callers.

