# Research: sources/gaming/wine/dlls/toolhelp.dll16/toolhelp.dll16.spec

Source group: `group-019511-9878908cf907`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/toolhelp.dll16/Makefile.in`
- **Purpose**: Build recipe for the 16-bit ToolHelp DLL module in Wine.
- **Important configuration**
  - `MODULE = toolhelp.dll16`: names the target binary.
  - `EXTRADLLFLAGS = -m16`: forces 16-bit code generation/ABI.
  - `SOURCES = toolhelp.c`: single compilation unit.
- **Dependencies**: Relies on Wine’s build system conventions for `Makefile.in` and 16-bit DLL toolchain support.
- **Integration role**: Declares this DLL as a standalone legacy component that exports Win16 ToolHelp APIs.
- **Risks**
  - Single-source module means all API behavior and stubs are concentrated in one file.
  - `-m16` path is niche/legacy; regressions may be under-tested compared to 32/64-bit paths.
- **Study notes**: Start here to confirm scope (one C file) and architecture mode before analyzing runtime behavior.

### `sources/gaming/wine/dlls/toolhelp.dll16/toolhelp.c`
- **Purpose**: Implements Win16 ToolHelp APIs (global/local heap walking, module/task enumeration, memory read/write, timer/system memory info, notify registration), mostly by reading Wine’s internal Win16 structures.
- **Important symbols/structures**
  - Internal heap/task/module structs: `GLOBALARENA`, `LOCALHEAPINFO`, `LOCALARENA`, `LOCALHANDLEENTRY`, `INSTANCEDATA`, `THHOOK`, `NE_MODULE`.
  - Core helpers: `get_thhook()`, `get_global_arena()`, `get_local_heap()`.
  - Exported implementations: `Global*16`, `Local*16`, `Module*16`, `Task*16`, `MemManInfo16`, `SystemHeapInfo16`, `MemoryRead16`, `MemoryWrite16`, `TimerCount16`, `TerminateApp16`, notify APIs.
  - Stub/semi-stub areas: `GlobalEntryModule16`, stack trace APIs, interrupt APIs, `Local32*16`, notify callbacks integration (commented FIXME).
- **Dependencies**
  - Wine/Win16 internals: `GetProcAddress16`, `GetModuleHandle16`, `MapSL`, `GlobalLock16`, `WOWGlobalLock16`, selector helpers, `CURRENT_DS`, `LoadLibrary16`/`FreeLibrary16`, `GetCurrentPDB16`, `GetCurrentTask`.
  - NT/Win32 APIs: `NtQuerySystemInformation`, `GlobalMemoryStatus`, `ExitThread`, heap allocation APIs.
- **Integration role**
  - Acts as a compatibility bridge exposing TOOLHELP ordinal APIs for legacy Win16 software.
  - Traverses kernel-managed Win16 runtime state (`THHOOK`, TDB chain, NE module list) rather than owning those datasets.
- **Risks**
  - Heavy reliance on undocumented/internal layouts (`THHOOK`, `NE_MODULE`, `TDB`) and pointer arithmetic; layout drift can silently break enumeration.
  - Many functions are stubs or partial (`FIXME`), so behavior may differ from real Windows.
  - `MemoryWrite16` enables raw writes to selector memory; high corruption risk if called with bad selector/offset.
  - Notify system stores registrations but does not execute callbacks globally (explicit FIXME), so feature is incomplete.
  - Minimal validation of incoming structure sizes (`dwSize` mostly ignored), which may reduce robustness.
- **Study notes**
  - Verify call paths to and ownership of ordinal `332` from `KERNEL` (`get_thhook` anchor).
  - Cross-check `LocalNext16` handle-table walk and arena termination logic for edge cases.
  - Map which exported APIs are compatibility-critical vs intentionally stubbed.

### `sources/gaming/wine/dlls/toolhelp.dll16/toolhelp.dll16.spec`
- **Purpose**: Defines Win16 export table (ordinals 50–86), calling conventions, return style, and stubbed entries.
- **Important configuration**
  - `pascal` calling convention and frequent `-ret16` for Win16 ABI compliance.
  - Ordinal-to-function bindings for implemented APIs (`Global*`, `Local*`, `Module*`, `Task*`, `MemManInfo`, etc.).
  - Explicit stubs: `ClassFirst`, `ClassNext`, `TASKSETCSIP`, `TASKGETCSIP`, `TASKSWITCH`.
- **Dependencies**: Must match function signatures in `toolhelp.c`/`toolhelp.h` and Wine loader expectations for 16-bit DLL exports.
- **Integration role**: ABI contract surface for legacy clients; ordinals are the compatibility key, not just names.
- **Risks**
  - Any signature/ordinal mismatch can cause hard-to-debug runtime breakage in Win16 apps.
  - Stubbed ordinals may satisfy linking but fail functional expectations at runtime.
- **Study notes**: Treat this as authoritative API surface; reconcile each entry with implementation completeness status in `toolhelp.c`.

### `sources/gaming/wine/dlls/toolhelp.dll16/toolhelp.h`
- **Purpose**: Public Win16 ToolHelp interface definitions: structs, constants, flags, and function prototypes used by implementation and callers.
- **Important symbols/configuration**
  - Packed layout (`#pragma pack(push,1)`) critical for Win16 binary compatibility.
  - Core structs: `GLOBALINFO/GLOBALENTRY`, `LOCALINFO/LOCALENTRY`, `LOCAL32INFO/LOCAL32ENTRY`, `MODULEENTRY`, `TASKENTRY`, `MEMMANINFO`, `SYSHEAPINFO`, `TIMERINFO`, `CLASSENTRY`, `STACKTRACEENTRY`.
  - Flag/type spaces: `GLOBAL_*`, `GT_*`, `GD_*`, `LF_*`, `LT_*`, notify event IDs (`NFY_*`), registration flags (`NF_*`).
  - Size limits: `MAX_MODULE_NAME=9`, `MAX_PATH16=255`, etc.
- **Dependencies**: Includes `windef.h` and `wine/windef16.h` for Win16/Win32 type definitions.
- **Integration role**: Shared ABI schema between `.spec` exports, C implementations, and consumers expecting Win16 ToolHelp behavior.
- **Risks**
  - Packed struct offsets are fragile; any accidental field/order change can break ABI.
  - Coexistence of many legacy constants and partially implemented APIs increases mismatch risk between declared and actual behavior.
- **Study notes**
  - Use this header as the baseline when checking whether implementation fills required fields.
  - Pay attention to dual-use enums (`LT_GDI_*` and `LT_USER_*` overlap by design) when validating callers.

