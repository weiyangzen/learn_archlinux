# Research: sources/gaming/wine/dlls/xactengine3_0/xactengine3_0.spec

Source group: `group-019867-ab18ec296aaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/xactengine3_0/Makefile.in`

**Purpose**
- Defines build wiring for Wine’s `xactengine3_0.dll`, a version-specific XACT engine DLL.

**Important symbols/configuration**
- `MODULE = xactengine3_0.dll`: output binary name.
- `IMPORTS = $(FAUDIO_PE_LIBS) ole32 uuid`: links against FAudio-related PE libs plus COM/OLE support libs.
- `EXTRAINCL = $(FAUDIO_PE_CFLAGS)`: injects FAudio include/compiler flags.
- `EXTRADEFS = -DXACT3_VER=0x0300`: compile-time version macro selecting XACT 3.0 behavior.
- `PARENTSRC = ../xactengine3_7`: reuses/shared source layout from newer `xactengine3_7` tree.
- `SOURCES`: local compile units are `xact_classes.idl` and `xact_dll.c`.

**Dependencies**
- Build-time/runtime dependency on FAudio integration knobs (`FAUDIO_PE_*`).
- COM-related dependency path via `ole32` and `uuid`.
- IDL processing toolchain required for `xact_classes.idl`.

**Integration role**
- Acts as a thin versioned wrapper around shared XACT implementation patterns, likely with version-specific ABI toggled by `XACT3_VER`.
- Fits into Wine’s DLL matrix for app compatibility across XACT versions.

**Risks**
- Version skew risk: using `PARENTSRC` from `xactengine3_7` can accidentally inherit behavior not valid for 3.0 unless guarded by `XACT3_VER`.
- Build fragility if `FAUDIO_PE_LIBS/CFLAGS` are unset or mismatched.
- COM class/interface drift risk if IDL-generated artifacts diverge from expected 3.0 contracts.

**Study notes**
- Next verification targets: inspect `xact_dll.c` for `#if XACT3_VER` branching and any forwarded/shared implementation hooks.
- Compare this Makefile with sibling `xactengine3_x` versions to map compatibility strategy.

---

### `sources/gaming/wine/dlls/xactengine3_0/xactengine3_0.spec`

**Purpose**
- Declares DLL export table for `xactengine3_0.dll` in Wine, focused on COM server lifecycle entry points.

**Important symbols/configuration**
- Exports (all marked `-private`, `stdcall`):
  - `DllCanUnloadNow()`
  - `DllGetClassObject(ptr ptr ptr)`
  - `DllRegisterServer()`
  - `DllUnregisterServer()`

**Dependencies**
- COM server model expectations (`DllGetClassObject`, registration/unregistration semantics).
- Coupled to implementation in C source (`xact_dll.c`) and likely registry/CLSID data from IDL/resources.

**Integration role**
- Provides canonical COM entry points required by clients/loading infrastructure.
- `-private` suggests Wine-internal export intent/handling rather than public SDK-style exposure.

**Risks**
- ABI/signature mismatch risk if spec declarations and C implementations drift.
- Registration behavior can fail silently if CLSID/progid metadata is incomplete elsewhere.
- Missing non-COM exports could break titles expecting direct XACT entrypoints (cannot confirm from provided snippet alone).

**Study notes**
- Cross-check spec against implemented functions and calling conventions in `xact_dll.c`.
- Validate whether version-specific CLSID/class factory behavior is controlled by `XACT3_VER` or shared parent source logic.

