# Research: sources/gaming/wine/dlls/krnl386.exe16/selector.c

Source group: `group-018973-f17bf7ff3041`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/krnl386.exe16/relay.c`
- **Purpose:** Win16 relay dispatcher and tracing path for 16-bit→32-bit calls, including argument decoding and return logging.
- **Important symbols/config:** `RELAY16_InitDebugLists`, `build_list`, `check_list`, `relay_call_from_16`, `relay_call_from_16_no_debug`, `call_entry_point` (x86 asm), registry keys under `HKCU\Software\Wine\Debug` (`RelayInclude/Exclude`, `SnoopInclude/Exclude`).
- **Dependencies:** NE module metadata (`NE_MODULE`, entry tables), stack/context structs (`STACK16FRAME`, `CALLFROM16`, `CONTEXT`), pointer mapping (`MapSL`), lock checks (`SYSLEVEL_CheckNotLevel`), Wine debug channels.
- **Integration role:** Core call bridge used by generated relay stubs; also provides debug filtering logic used by snoop path (`SNOOP16_ShowDebugmsgSnoop`).
- **Risks:** Hard cap of 20 decoded args, fixed-size name buffers, manual parsing of NE entry/name tables, and mixed 16/32 pointer conversions are fragile on malformed modules/calling conventions.
- **Study notes:** Compare cdecl vs non-cdecl branches and `ARG_*` decoding; `get_entry_point` + `call->ret` scanning explain how call type/return size is inferred at runtime.

## `sources/gaming/wine/dlls/krnl386.exe16/resource.c`
- **Purpose:** Win16 resource API implementation across NE resources and PE resources (with 32→16 conversion).
- **Important symbols/config:** `FindResource16`, `LoadResource16`, `SizeofResource16`, `FreeResource16`, `SetResourceHandler16`, `NE_DefResourceHandler`, HRSRC mapping helpers, converters (`ConvertDialog32To16`, `ConvertMenu32To16`, `ConvertAccelerator32To16`).
- **Dependencies:** NE resource tables (`NE_TYPEINFO`, `NE_NAMEINFO`), `WOWCallback16Ex` for custom loaders, Win32 resource APIs for PE modules, global memory/selector APIs.
- **Integration role:** Compatibility layer letting Win16 callers consume both native NE and mapped PE resources, including format translation for UI resources.
- **Risks:** Parsing is pointer-arithmetic heavy with minimal input-size validation; malformed resource blobs can cause overread/overwrite; several paths are partial/stubbed (e.g., `RT_STRING` FIXME).
- **Study notes:** Track the dual-path logic (`pModule->module32` vs NE table walk) and the NameTable resolution (`NE_FindNameTableId`) for named-resource behavior.

## `sources/gaming/wine/dlls/krnl386.exe16/selector.c`
- **Purpose:** Local Descriptor Table (LDT) management and 16:16↔flat pointer mapping utilities.
- **Important symbols/config:** `init_selectors`, `AllocSelector16`, `FreeSelector16`, `SELECTOR_AllocBlock/ReallocBlock`, `MapLS/UnMapLS`, `MapSL`, `IsBad*Ptr16`; bitmap-backed allocation (`ldt_bitmap`), `first_ldt_entry`.
- **Dependencies:** `NtSetLdtEntries`, `RtlBitmap` APIs, DOS memory mapping (`DOSMEM_Map*`), thread/TEB state (`ldt_copy()` from PEB spare slot), segment templates (`data_segment`, `code16_segment`).
- **Integration role:** Foundational memory/segment service for nearly all Win16 thunking, resource, and callback code.
- **Risks:** Global map entry list is reused but not deeply reclaimed; behavior depends on strict selector validity; pointer checks are heuristic and can differ from real hardware/Win9x edge behavior.
- **Study notes:** `MapLS` aligns to 32KB regions and reuses selectors by base; review selector count/limit math (`get_sel_count`, granularity) for block allocations.

## `sources/gaming/wine/dlls/krnl386.exe16/snoop.c`
- **Purpose:** Win16 DLL-call snooping instrumentation via dynamically generated far-call trampolines.
- **Important symbols/config:** `SNOOP16_RegisterDLL`, `SNOOP16_GetProcAddress16`, `__wine_snoop_entry`, `__wine_snoop_return`, structures `SNOOP16_FUN`/`SNOOP16_RETURNENTRY`.
- **Dependencies:** NE export name tables (resident/non-resident), code-segment global allocations, relay debug filter (`SNOOP16_ShowDebugmsgSnoop`), context/stack rewrites.
- **Integration role:** Optional diagnostics layer that wraps exported 16-bit procedures and logs call/return signatures.
- **Risks:** Manual return-address patching and argument inference from SP deltas are convention-sensitive; no explicit synchronization around global snoop lists; possible leaks of per-function name allocations.
- **Study notes:** First call infers arg count lazily (`nrofargs < 0` path); the return-trampoline pool (`firstrets`) is central to understanding control flow rewrite.

## `sources/gaming/wine/dlls/krnl386.exe16/syslevel.c`
- **Purpose:** Implements Win16/global locking discipline (`SYSLEVEL`) and Win16 mutex ownership tracking.
- **Important symbols/config:** `Win16Mutex`, `_EnterSysLevel`, `_LeaveSysLevel`, `_ConfirmSysLevel`, `ReleaseThunkLock`, `RestoreThunkLock`, `SYSLEVEL_CheckNotLevel`.
- **Dependencies:** `RtlCriticalSection` APIs, per-thread kernel data (`kernel_get_thread_data()->sys_count/sys_mutex`), `CallTo16_TebSelector`.
- **Integration role:** Concurrency guardrail used by thunk/relay/task code before blocking calls and cross-boundary execution.
- **Risks:** Lock levels are hard-coded and enforced by debug breaks; misuse can deadlock or trip intentional breakpoints; correctness depends on all call sites following level order.
- **Study notes:** `_EnterSysLevel` deadlock warning loop and thunk lock release/restore pair are key for understanding safe Win32 calls from Win16 contexts.

## `sources/gaming/wine/dlls/krnl386.exe16/task.c`
- **Purpose:** Win16 task lifecycle, task list/scheduling metadata, MakeProcInstance thunk pools, and stack/task utility APIs.
- **Important symbols/config:** `TASK_Create/SawnTask/ExitTask`, `TASK_LinkTask`, `InitTask16`, `Yield16`, `WaitEvent16/PostEvent16`, `MakeProcInstance16`, `SwitchStackTo16/SwitchStackBack16`, `GetCurrentTask`.
- **Dependencies:** `TDB/PDB16` internals, NE loader startup (`NE_StartTask`, `NE_InitializeDLLs`), Win16 lock (`_EnterWin16Lock`), thread creation + TIB setup, global 16-bit memory APIs.
- **Integration role:** Core Win16 process model emulation; ties module loading, per-task DOS state, and cooperative-ish behavior into Wine’s threading model.
- **Risks:** Many legacy/stubbed queue APIs, substantial global mutable state, and heavy pointer arithmetic in stack switching; cleanup paths must align with owner/selector semantics to avoid stale handles.
- **Study notes:** Distinguish main Win32 host task vs spawned Win16 tasks; follow `TASK_Create` object ownership and `TASK_DeleteTask` teardown ordering carefully.

## `sources/gaming/wine/dlls/krnl386.exe16/thunk.c`
- **Purpose:** Main thunking engine for multiple Win9x-era 16/32 interop styles (LS/SL, QT/FT, callback thunklets, CBClient, WOW call helpers).
- **Important symbols/config:** `ThunkConnect32`, `ThunkConnect16`, `QT_Thunk`, `FT_Prolog/FT_Thunk/FT_Exit*`, `ThunkInitLS/LSF/SL`, `C16ThkSL/C16ThkSL01`, thunklet alloc/find APIs, `CallProc32W16/CallProcEx32W16`.
- **Dependencies:** `WOWCallback16Ex`, selector mapping (`MapLS/MapSL`), lock handoff (`ReleaseThunkLock`), runtime code generation in executable heap, many custom asm entrypoints.
- **Integration role:** Central interop hub for legacy DLL thunk contracts, OLE/Win32s paths, callback bridging, and dynamic stub patching.
- **Risks:** Large surface of handwritten asm + self-modifying stubs, many FIXMEs/stubs, argument-count limits (often 32), and some explicitly non-thread-safe list operations.
- **Study notes:** Start with magic/version handshake (`SL01`/`LS01`, `_loadthunk` checksum checks), then map each thunk family to its stack contract; CBClient and K32Thk1632 hack sections are high-complexity hotspots.

## `sources/gaming/wine/dlls/krnl386.exe16/utthunk.c`
- **Purpose:** Win32s Universal Thunk registration/dispatch between a Win32 module and a paired Win16 DLL.
- **Important symbols/config:** `UTRegister`, `UTUnRegister`, `UTGlue16`, `UTGlue32`, `UTAlloc/UTFree/UTFind`, `UTINFO` list containing paired machine-code thunk records (`UT16THUNK`, `UT32THUNK`).
- **Dependencies:** Win16 loader/proc lookup (`LoadLibrary16`, `GetProcAddress16`), `WOWCallback16Ex`, segment mapping (`MapLS/UnMapLS/MapSL`), PEB lock for list mutation.
- **Integration role:** High-level API façade over lower-level thunking primitives, used by components expecting Win32s universal thunk semantics.
- **Risks:** Global linked-list keyed by `HMODULE`, translation-list assumptions (null-terminated, valid writable pointers), and minimal cleanup/validation beyond basic registration.
- **Study notes:** `UTRegister` flow is: load 16-bit side, allocate UTINFO, optional `UTInit16` callback bootstrap, return 32-bit thunk entry (`ut->ut32`).

