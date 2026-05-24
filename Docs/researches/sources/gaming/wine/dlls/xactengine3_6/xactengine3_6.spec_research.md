# Research: sources/gaming/wine/dlls/xactengine3_6/xactengine3_6.spec

Source group: `group-019873-0c3ed131c4f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/xactengine3_6/Makefile.in`

- **Purpose**
  - Build recipe for Wine’s `xactengine3_6.dll`, likely a versioned XACT engine shim/implementation.
- **Important symbols / configuration**
  - `MODULE = xactengine3_6.dll`: output binary identity.
  - `IMPORTS = $(FAUDIO_PE_LIBS) ole32 uuid`: links against FAudio PE libs plus COM/UUID support.
  - `EXTRAINCL = $(FAUDIO_PE_CFLAGS)`: injects FAudio include flags.
  - `EXTRADEFS = -DXACT3_VER=0x0306`: compile-time version selection for XACT 3.6 behavior.
  - `PARENTSRC = ../xactengine3_7`: reuses parent source tree from 3.7 implementation.
  - `SOURCES`: local compilation units are `xact_classes.idl` and `xact_dll.c`.
- **Dependencies**
  - Build-time/runtime coupling to FAudio-related Wine config variables.
  - COM infrastructure via `ole32` and `uuid`.
  - Shared code/layout dependency on `dlls/xactengine3_7`.
- **Integration role**
  - Defines how this versioned DLL is produced while sharing most implementation with adjacent XACT version module(s).
- **Risks**
  - Version macro (`0x0306`) can drift from shared parent logic if 3.7 code paths assume newer semantics.
  - Build fragility if `FAUDIO_PE_*` variables are missing/misconfigured.
  - Tight coupling to parent directory can hide version-specific regressions.
- **Study notes**
  - Verify how `XACT3_VER` gates behavior inside shared source.
  - Diff against `xactengine3_7` make/spec files to confirm intended deltas are only version/export surface.

### FILE: `sources/gaming/wine/dlls/xactengine3_6/xactengine3_6.spec`

- **Purpose**
  - Export definition file for DLL entry points exposed by `xactengine3_6.dll`.
- **Important symbols / configuration**
  - Exports 4 COM server functions, all marked `-private`:
    - `DllCanUnloadNow()`
    - `DllGetClassObject(ptr ptr ptr)`
    - `DllRegisterServer()`
    - `DllUnregisterServer()`
  - `stdcall` ABI is explicitly declared for each export.
- **Dependencies**
  - COM class factory/registration path (aligns with `ole32` import in Makefile).
  - Likely tied to CLSID/type registration emitted from IDL and implementation in `xact_dll.c`.
- **Integration role**
  - Provides the COM server contract needed for class activation and optional registration flows.
- **Risks**
  - Any calling convention/signature mismatch between `.spec` and implementation causes hard runtime failures.
  - `-private` visibility implies Wine-internal/controlled exposure; external expectations may differ.
- **Study notes**
  - Cross-check function prototypes in `xact_dll.c` and generated headers from `xact_classes.idl`.
  - Confirm registration behavior against other XACT versioned DLLs to detect missing/extra exports.

