# Research: sources/gaming/wine/dlls/xactengine2_0/xactengine2_0.spec

Source group: `group-019863-72ca35666f6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/xactengine2_0/Makefile.in`

- **Purpose**
  - Defines build metadata for Wine’s `xactengine2_0.dll` shim/implementation (XACT 2.0 generation), likely reusing common code from newer XACT code.
- **Important symbols / configuration**
  - `MODULE = xactengine2_0.dll`: output DLL name.
  - `IMPORTS = $(FAUDIO_PE_LIBS) ole32 uuid`: links against FAudio-related libs plus COM support libs.
  - `EXTRAINCL = $(FAUDIO_PE_CFLAGS)`: injects FAudio include/compiler flags.
  - `EXTRADEFS = -DXACT3_VER=0x0200`: compile-time version selector; code can branch by XACT version.
  - `PARENTSRC = ../xactengine3_7`: source inheritance/shared source directory from `xactengine3_7`.
  - `SOURCES`: local file list is minimal (`xact_classes.idl`, `xact_dll.c`), suggesting heavy reuse via `PARENTSRC`.
- **Dependencies**
  - Build-time/runtime coupling to FAudio and COM (`ole32`, `uuid`).
  - IDL processing for COM class/interface registration artifacts.
- **Integration role**
  - Acts as a versioned compatibility DLL in Wine’s gaming audio stack, with behavior specialized by `XACT3_VER`.
  - Likely part of a family of XACT DLLs sharing common implementation but different version constants.
- **Risks**
  - Version macro mismatch (`0x0200`) could cause subtle ABI/behavior drift if shared code assumes different XACT semantics.
  - Tight dependency on FAudio flags/libs: packaging/build config errors can break this module.
  - Source sharing through `PARENTSRC` can introduce regressions across multiple XACT versions when common code changes.
- **Study notes**
  - Next high-value reads: parent source in `dlls/xactengine3_7` and how `XACT3_VER` gates code paths.
  - Verify whether IDL CLSIDs/IIDs differ by version or are aliased across XACT DLL variants.

### `sources/gaming/wine/dlls/xactengine2_0/xactengine2_0.spec`

- **Purpose**
  - Declares exported DLL entry points and calling conventions for Wine’s loader/PE export table.
- **Important symbols / configuration**
  - Exports only COM server lifecycle functions, all marked `-private`:
  - `DllCanUnloadNow()`
  - `DllGetClassObject(ptr ptr ptr)`
  - `DllRegisterServer()`
  - `DllUnregisterServer()`
  - `stdcall` ABI is explicitly fixed for compatibility.
- **Dependencies**
  - COM infrastructure dependency implied (`DllGetClassObject`, registration/unregistration routines).
  - Works with `ole32`/registry machinery defined in implementation.
- **Integration role**
  - Positions this DLL as a COM class provider rather than a flat API-export DLL.
  - Private exports suggest intended internal/loader use pattern matching native COM server behavior.
- **Risks**
  - Missing/nonstandard exports beyond COM entry points may limit compatibility if some titles expect additional forwards/exports.
  - Incorrect `stdcall` signatures or spec mismatches would cause runtime loading/call failures.
- **Study notes**
  - Correlate with `xact_dll.c` implementations to confirm HRESULT behavior, class factory wiring, and registration side effects.
  - Compare with other `xactengine*/*.spec` files for version consistency and any export deltas.

