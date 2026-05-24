# Research: sources/gaming/wine/dlls/xactengine3_3/xactengine3_3.spec

Source group: `group-019870-059e63f9529b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/xactengine3_3/Makefile.in`

**Purpose**
- Defines how Wine builds the `xactengine3_3.dll` module (XACT 3.3 variant) using shared source infrastructure.

**Important symbols / configuration**
- `MODULE = xactengine3_3.dll`: output PE DLL target.
- `IMPORTS = $(FAUDIO_PE_LIBS) ole32 uuid`: links against FAudio-related libs plus COM/UUID support libraries.
- `EXTRAINCL = $(FAUDIO_PE_CFLAGS)`: injects FAudio compile flags/includes.
- `EXTRADEFS = -DXACT3_VER=0x0303`: compile-time version selector for XACT 3.3 behavior.
- `PARENTSRC = ../xactengine3_7`: source-sharing relationship; this module likely reuses implementation from the 3.7 tree.
- `SOURCES`: only `xact_classes.idl` and `xact_dll.c` are explicitly listed here.

**Dependencies**
- Build-time/runtime reliance on FAudio PE libs and flags.
- COM infrastructure through `ole32` and `uuid`.
- Implicit structural dependency on sibling source layout via `PARENTSRC`.

**Integration role**
- Acts as a versioned facade DLL in Wine’s XACT stack, with version behavior controlled by `XACT3_VER` while reusing common code.

**Risks**
- Version macro drift: incorrect `XACT3_VER` would produce wrong API/version behavior.
- Parent-source coupling: refactors in `../xactengine3_7` can silently affect this DLL.
- FAudio flag/lib mismatch could break build or runtime audio behavior.

**Study notes**
- Compare with other `xactengine3_*` `Makefile.in` variants to map version-selection pattern.
- Trace how `XACT3_VER` is consumed in `xact_dll.c` / shared parent sources.
- Confirm generated IDL outputs and COM class registration expectations.

---

### FILE: `sources/gaming/wine/dlls/xactengine3_3/xactengine3_3.spec`

**Purpose**
- Declares exported entry points for the DLL in Wine’s `.spec` format.

**Important symbols / configuration**
- Private stdcall exports:
  - `DllCanUnloadNow()`
  - `DllGetClassObject(ptr ptr ptr)`
  - `DllRegisterServer()`
  - `DllUnregisterServer()`
- `-private` indicates internal/COM-oriented exports, not part of a broad public API surface.

**Dependencies**
- COM class factory lifecycle (`DllGetClassObject`, `DllCanUnloadNow`) and registration flow (`DllRegisterServer`, `DllUnregisterServer`), consistent with `ole32` usage in build config.

**Integration role**
- Provides standard COM server contract so Wine can load/register the XACT 3.3 COM server implementation and hand out class objects.

**Risks**
- Signature/calling-convention mismatch in implementation would cause load/call failures.
- Missing or incorrect registration logic could break client discovery/activation.
- Private export set may be intentionally minimal; adding/removing entries affects compatibility expectations.

**Study notes**
- Cross-check these exports against the actual implementations in `xact_dll.c`.
- Compare with `xactengine3_7.spec` to identify intentional differences vs. inherited behavior.

