# Research: sources/gaming/wine/dlls/xactengine3_5/xactengine3_5.spec

Source group: `group-019872-4181adf633de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/xactengine3_5/Makefile.in`

- **Purpose**
  - Defines how Wine builds the `xactengine3_5.dll` module (XACT 3.5 variant) and ties it to shared implementation from another XACT version tree.

- **Important symbols / configuration**
  - `MODULE = xactengine3_5.dll`: output DLL identity.
  - `EXTRADEFS = -DXACT3_VER=0x0305`: compile-time version switch; likely drives version-specific code paths.
  - `PARENTSRC = ../xactengine3_7`: reuses source layout/logic from `xactengine3_7`, with this directory providing version-specific overlay files.
  - `SOURCES`: only `xact_classes.idl` and `xact_dll.c` are locally declared, suggesting minimal delta layer.

- **Dependencies**
  - `IMPORTS = $(FAUDIO_PE_LIBS) ole32 uuid`:
    - FAudio-related PE libs for audio/XACT behavior.
    - `ole32` and `uuid` indicate COM registration/object factory interactions.
  - `EXTRAINCL = $(FAUDIO_PE_CFLAGS)` injects FAudio include/compiler flags.

- **Integration role**
  - Acts as a thin versioned wrapper DLL in Wine’s XACT family, likely sharing most runtime behavior with newer sibling sources while pinning ABI/version macro to 3.5.

- **Risks**
  - Version macro mismatch (`XACT3_VER`) could silently alter ABI/behavior.
  - Reliance on parent source (`xactengine3_7`) risks regressions when parent code changes.
  - Build fragility if `FAUDIO_PE_*` variables differ across build targets/toolchains.

- **Study notes**
  - Compare with neighboring `xactengine3_*` `Makefile.in` files to map the versioning pattern.
  - Trace `XACT3_VER` use in shared parent sources to identify behavioral branches.
  - Check generated IDL artifacts for COM class/interface differences by version.

## `sources/gaming/wine/dlls/xactengine3_5/xactengine3_5.spec`

- **Purpose**
  - Declares exported entry points for `xactengine3_5.dll` in Wine’s `.spec` format.

- **Important symbols / configuration**
  - Exports (all `-private`, `stdcall`):
    - `DllCanUnloadNow()`
    - `DllGetClassObject(ptr ptr ptr)`
    - `DllRegisterServer()`
    - `DllUnregisterServer()`
  - The `-private` marker suggests these are not meant as general public API exports beyond COM server mechanics.

- **Dependencies**
  - COM lifecycle/export model aligns with `ole32` usage from the Makefile.
  - `DllGetClassObject` signature implies class factory resolution via CLSID/IID pointers.

- **Integration role**
  - Provides the canonical COM DLL entry surface so the module can be instantiated/registered by consumers expecting XACT 3.5 COM server behavior.

- **Risks**
  - Any mismatch between `.spec` exports and implementation (`xact_dll.c`) can break loading/registration.
  - Incorrect calling convention/signature in exports would cause runtime failures on invocation.

- **Study notes**
  - Verify these exports map 1:1 to implemented functions in `xact_dll.c`.
  - Cross-check with other XACT version `.spec` files to spot intentional or accidental export differences.
  - Confirm registration paths (if any) align with class IDs defined in related IDL.

