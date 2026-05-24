# Research: sources/gaming/wine/dlls/xactengine3_1/xactengine3_1.spec

Source group: `group-019868-1322ed373bcf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/xactengine3_1/Makefile.in`

- **Purpose**
  - Defines build metadata for `xactengine3_1.dll` (Wine’s XACT 3.1 DLL target).
  - Reuses shared implementation from `../xactengine3_7` via `PARENTSRC`, suggesting versioned wrappers over a common codebase.

- **Important symbols/configuration**
  - `MODULE = xactengine3_1.dll`: output DLL identity.
  - `EXTRADEFS = -DXACT3_VER=0x0301`: compile-time version switch; likely gates behavior/ABI for XACT 3.1.
  - `SOURCES = xact_classes.idl xact_dll.c`: COM/interface definitions + DLL entry/registration logic.
  - `IMPORTS = $(FAUDIO_PE_LIBS) ole32 uuid`: links against FAudio-related libs and core COM/UUID runtime libs.
  - `EXTRAINCL = $(FAUDIO_PE_CFLAGS)`: injects FAudio include/compiler flags.

- **Dependencies**
  - Internal: parent source tree `dlls/xactengine3_7` (shared code).
  - External/runtime: `ole32`, `uuid`, and FAudio PE libs/cflags.

- **Integration role**
  - Acts as a version-specific build facade that binds shared XACT engine code to the `3_1` DLL name and version macro.

- **Risks**
  - Version macro drift (`0x0301`) vs shared parent implementation can cause subtle ABI/behavior mismatches.
  - FAudio build/link flag changes may break this thin wrapper even if source code stays unchanged.
  - Heavy reliance on parent source means regressions in `xactengine3_7` propagate here.

- **Study notes**
  - Next high-value reads: parent `../xactengine3_7` implementation and this module’s `xact_dll.c` for version branching and class registration behavior.

---

### `sources/gaming/wine/dlls/xactengine3_1/xactengine3_1.spec`

- **Purpose**
  - Declares exported entry points for the DLL using Wine’s `.spec` mechanism.

- **Important symbols/configuration**
  - Private COM-style exports:
    - `DllCanUnloadNow()`
    - `DllGetClassObject(ptr ptr ptr)`
    - `DllRegisterServer()`
    - `DllUnregisterServer()`
  - All marked `-private`, indicating they are not intended as normal public API surface beyond loader/COM expectations.

- **Dependencies**
  - COM infrastructure (`DllGetClassObject`, registration/unregistration flow) implies dependency on registration/class-factory code in `xact_dll.c` and IDL-defined CLSIDs/IIDs.

- **Integration role**
  - Provides the minimal COM DLL contract required for class factory retrieval and registration lifecycle, matching the module built in `Makefile.in`.

- **Risks**
  - Signature/export mismatches between `.spec` and implementation can break COM activation at runtime.
  - Registration path issues (`DllRegisterServer` / `DllUnregisterServer`) can cause component discovery failures.

- **Study notes**
  - Verify correspondence between `.spec` entries and actual function implementations in `xact_dll.c`.
  - Check IDL-generated GUID/class mappings to confirm `DllGetClassObject` targets the expected CLSIDs for XACT 3.1.

