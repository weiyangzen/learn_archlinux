# Research: sources/gaming/wine/dlls/xactengine2_7/xactengine2_7.spec

Source group: `group-019865-dff2e54d4a45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/xactengine2_7/Makefile.in`

### Purpose
Build definition for Wine’s `xactengine2_7.dll` module (XACT 2.7 compatibility layer), wiring shared XACT implementation and external audio dependencies into this DLL variant.

### Important symbols / configuration
- `MODULE = xactengine2_7.dll`: output DLL identity.
- `IMPORTS = $(FAUDIO_PE_LIBS) ole32 uuid`: links against FAudio-related libs plus COM support libs.
- `EXTRAINCL = $(FAUDIO_PE_CFLAGS)`: injects FAudio include/compiler flags.
- `EXTRADEFS = -DXACT3_VER=0x0207`: compile-time version selector; likely gates version-specific behavior in shared code.
- `PARENTSRC = ../xactengine3_7`: reuses parent source tree logic/code from XACT 3.7 area.
- `SOURCES`:
  - `xact_classes.idl` (COM class/interface metadata)
  - `xact_dll.c` (DLL entry/COM export implementation glue)

### Dependencies
- FAudio toolchain variables (`FAUDIO_PE_LIBS`, `FAUDIO_PE_CFLAGS`) must be defined by build system.
- COM runtime linkage via `ole32` and `uuid`.
- Parent source coupling to `../xactengine3_7`.

### Integration role
Acts as a version-specialized wrapper module in Wine’s gaming/audio stack, reusing shared XACT code while exposing a distinct DLL/version ABI (`2_7`).

### Risks
- Version define mismatch (`XACT3_VER`) could silently alter ABI/behavior.
- Tight coupling to parent source may cause regressions when shared code changes for other XACT versions.
- Build fragility if FAudio PE vars are missing or inconsistent across targets.

### Study notes
- Track where `XACT3_VER` is consumed in parent/shared sources to map version branching.
- Compare with neighboring `xactengine*` Makefiles to understand Wine’s multi-version pattern.
- Inspect generated artifacts from `xact_classes.idl` to confirm COM class/interface surface.

---

## `sources/gaming/wine/dlls/xactengine2_7/xactengine2_7.spec`

### Purpose
Defines exported entry points for `xactengine2_7.dll` in Wine’s spec format.

### Important symbols / configuration
Private stdcall COM exports:
- `DllCanUnloadNow()`
- `DllGetClassObject(ptr ptr ptr)`
- `DllRegisterServer()`
- `DllUnregisterServer()`

All are marked `-private`, indicating internal/COM registration-facing exports rather than broad public API surface.

### Dependencies
- COM class factory and registration flow (implemented in C sources referenced by Makefile).
- Export correctness must align with calling convention (`stdcall`) and signatures expected by Windows clients/loaders.

### Integration role
Provides the canonical COM DLL contract needed for activation, class-object retrieval, and self-registration lifecycle of this XACT engine component.

### Risks
- Signature/calling convention drift causes runtime loader or COM activation failures.
- Missing/incorrect registration handlers break component discovery in COM scenarios.
- `-private` scope may affect test visibility/debugging if external tools expect broader exports.

### Study notes
- Cross-check implementations in `xact_dll.c` for exact behavior and HRESULT mapping.
- Compare spec with other XACT version DLLs to identify intended export parity.
- Verify whether registration paths are stubbed or fully functional in this Wine module.

