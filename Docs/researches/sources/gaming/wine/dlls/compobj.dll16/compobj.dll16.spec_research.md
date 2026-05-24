# Research: sources/gaming/wine/dlls/compobj.dll16/compobj.dll16.spec

Source group: `group-018550-04ed8a9daefd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/compobj.dll16/Makefile.in`
- **Purpose**: Build recipe for Wine’s 16-bit `compobj` compatibility DLL (`compobj.dll16`), which exposes Win16 COM/OLE entrypoints.
- **Important config**
  - `MODULE = compobj.dll16`: names output module.
  - `IMPORTS = uuid ole32 advapi32`: links to GUID definitions, core COM runtime, and registry/security APIs.
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,ole32.dll`: forces 16-bit build mode and associates this thunk/helper module with `ole32.dll`.
  - `SOURCES = compobj.c`: single implementation unit.
- **Dependencies**: Strong runtime coupling to `ole32` and Win16 thunking infrastructure; registry paths are handled through imported Windows APIs.
- **Integration role**: Packaging boundary that turns the C shim into a loadable Win16 COM bridge DLL with exported ordinals defined in `.spec`.
- **Risks / notes**
  - Single-source module concentrates behavior and technical debt.
  - Main-module coupling implies behavior expectations from `ole32` internals/versioning.

### `sources/gaming/wine/dlls/compobj.dll16/compobj.c`
- **Purpose**: Implements a Win16-facing COMPOBJ layer by forwarding to Win32 COM where possible and emulating legacy behaviors (allocator, GUID parsing/formatting, class-object loading).
- **Important symbols / behavior**
  - **16-bit allocator bridge**: `IMalloc16Vtbl`, `IMalloc16`, `IMalloc16Impl`, plus `IMalloc16_fn*` methods and `IMalloc16_Constructor()`.
  - **Thunk helpers**: `call_IMalloc_AddRef/Release/Alloc()` invoke 16-bit callbacks through `WOWCallback16Ex`; pointer mapping via `MapSL/MapLS/UnMapLS`.
  - **Global state**: `static SEGPTR compobj_malloc` (process-global allocator), `hETask`/`Table_ETask` task bookkeeping stubs.
  - **COM init lifecycle**: `CoInitialize16`, `CoUninitialize16`, `CoGetMalloc16`, `CoCreateStandardMalloc16`, `CoMemAlloc`.
  - **GUID/string and ProgID conversion**: `CLSIDFromString16`, `StringFromCLSID16`, `StringFromGUID216`, `CLSIDFromProgID16`, `ProgIDFromCLSID16`.
  - **Class factory loading path**: `CoGetClassObject16` resolves `HKCR\CLSID\{...}\InprocServer`, `LoadLibrary16`, `GetProcAddress16("DllGetClassObject")`, then calls into 16-bit DLL.
- **Dependencies**
  - Win32 COM/OLE APIs (`CoBuildVersion`, `CoFreeUnusedLibraries`, `CoCreateGuid`, etc.).
  - Win16/WOW thunking (`wownt32.h`, `winbase16`, callback conventions).
  - Registry APIs (`RegOpenKeyA`, `RegQueryValueA`) and codepage conversion (`WideCharToMultiByte`).
- **Integration role**: Core compatibility shim allowing older Win16 COM clients/components to operate inside Wine’s mostly Win32 COM implementation.
- **Risks**
  - Many exports are explicit stubs (`FIXME`, `E_NOTIMPL`, `0`/`S_OK` placeholders), so behavior may be silently incomplete.
  - `CoInitialize16` uses global allocator state, not clearly task/thread isolated.
  - `CLSIDFromProgID16` uses fixed `buf2[80]` for CLSID text; brittle if unexpected data length.
  - `StringFromGUID216` uses `sprintf`; guarded by `cmax` check but still legacy formatting style.
  - `CoGetClassObject16` handles mainly `CLSCTX_INPROC_SERVER`; other contexts return `E_NOTIMPL`.
- **Study notes**
  - Track every `FIXME("stub")` path as functional gap candidates.
  - Verify Win16 pointer lifetime discipline around `MapLS/UnMapLS` in allocator and reallocation paths.
  - Compare `CoGetClassObject16` registry key usage (`InprocServer`) against historical Win16 expectations.

### `sources/gaming/wine/dlls/compobj.dll16/compobj.dll16.spec`
- **Purpose**: Defines exported ordinals/signatures for `compobj.dll16`, mapping Win16 ABI calls to C implementations or stubs.
- **Important symbols/configuration**
  - Core mapped exports: `CoInitialize16` (2), `CoUninitialize16` (3), `CoGetClassObject16` (7), `CoCreateStandardMalloc16` (71), `CoGetState16` (115), `CallObjectInWOW` (201).
  - Win16 relay methods for interface vtable callbacks: ordinals `500–508` for `IMalloc16_*` cdecl entries.
  - Declares many GUID/IID/CLSID variables as exported `variable` entries.
  - Large number of `stub` entries preserve ordinal compatibility with legacy binaries.
- **Dependencies**: Tight ABI contract with callers expecting specific ordinals, calling conventions (`pascal`, `cdecl`), and return-width annotations (`-ret16`).
- **Integration role**: Compatibility surface definition; this file is the authoritative link between external Win16 consumers and internal Wine implementations.
- **Risks**
  - High stub density means broad API surface with partial functionality.
  - Duplicate-ordinal notes (`169`, `176`) signal historical quirks requiring careful compatibility handling.
  - Any ordinal/signature drift can break binary compatibility even if C code compiles.
- **Study notes**
  - Use this spec as the checklist for implementation coverage audits.
  - Prioritize non-stub high-use COM paths (class object creation, instance creation, marshaling-related ordinals).

