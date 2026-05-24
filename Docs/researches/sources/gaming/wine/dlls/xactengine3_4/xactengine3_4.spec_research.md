# Research: sources/gaming/wine/dlls/xactengine3_4/xactengine3_4.spec

Source group: `group-019871-2dde1a784007`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/xactengine3_4/Makefile.in`

**Purpose**
Defines how Wine builds the versioned `xactengine3_4.dll` module as a thin variant over shared XACT code.

**Important symbols/configuration**
- `MODULE = xactengine3_4.dll`: output binary identity.
- `IMPORTS = $(FAUDIO_PE_LIBS) ole32 uuid`: links to FAudio-backed audio stack plus COM/GUID support.
- `EXTRAINCL = $(FAUDIO_PE_CFLAGS)`: injects FAudio include flags.
- `EXTRADEFS = -DXACT3_VER=0x0304`: compile-time API/ABI selector for XACT 3.4 behavior.
- `PARENTSRC = ../xactengine3_7`: sources are inherited from the `3_7` directory.
- `SOURCES = xact_classes.idl xact_dll.c`: canonical shared source set (resolved via `PARENTSRC` here).

**Dependencies**
- Build-time: FAudio PE flags/libs (`FAUDIO_PE_*`), Wine build system support for `PARENTSRC`.
- Runtime/link: `ole32`, `uuid`, and FAudio-related imports.

**Integration role**
Acts as one member of Wine’s multi-version XACT family (`xactengine3_0`..`3_7`), reusing one implementation while specializing behavior through `XACT3_VER`.

**Risks**
- Strong coupling to `../xactengine3_7` shared source: upstream edits can regress 3.4 semantics.
- `XACT3_VER` mismatch would silently compile the wrong interface/CLSID paths.
- Easy to misread as incomplete because local directory has no `xact_dll.c`.

**Study notes**
- Cross-read `xactengine3_7/xact_classes.idl` and `xactengine3_7/xact_dll.c` for `#if XACT3_VER` branches.
- Compare with sibling `xactengine3_0..3_6` Makefiles; pattern is intentionally uniform except version macro.

---

### FILE: `sources/gaming/wine/dlls/xactengine3_4/xactengine3_4.spec`

**Purpose**
Declares the DLL export surface for the `xactengine3_4` COM server.

**Important symbols/configuration**
Exports four `stdcall` entry points, all marked `-private`:
- `DllCanUnloadNow()`
- `DllGetClassObject(ptr ptr ptr)`
- `DllRegisterServer()`
- `DllUnregisterServer()`

**Dependencies**
- Implementations come from shared `xact_dll.c` (via `PARENTSRC`).
- COM infrastructure (`ole32`) is required for class factory and registration flows.

**Integration role**
Provides standard COM server lifecycle/class-factory exports; game-facing functionality is obtained through COM interfaces, not direct DLL function exports.

**Risks**
- Signature/ABI drift between `.spec` and implementation can break COM activation.
- `-private` exports reduce accidental external linkage but require correct internal loader expectations.
- Registration/unregistration correctness is version-sensitive due to `XACT3_VER`-selected CLSIDs.

**Study notes**
- Verify `DllGetClassObject` CLSID handling under `XACT3_VER=0x0304`.
- Check parity of this `.spec` with other `xactengine3_*` versions; they are intentionally identical while behavior differs in shared code.

