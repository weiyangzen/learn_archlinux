# Research: sources/gaming/wine/dlls/xactengine2_9/xactengine2_9.spec

Source group: `group-019866-2742051d0598`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/xactengine2_9/Makefile.in`

**Purpose**
Build definition for Wine’s `xactengine2_9.dll`, indicating this is a versioned XACT engine wrapper/module (XACT 2.9 variant).

**Important symbols / configuration**
- `MODULE = xactengine2_9.dll`: output PE DLL name.
- `EXTRADEFS = -DXACT3_VER=0x0209`: compile-time version macro selecting XACT API behavior for 2.9.
- `PARENTSRC = ../xactengine3_7`: reuses shared source tree from `xactengine3_7` (strong hint of code-sharing across XACT versions).
- `SOURCES`:
  - `xact_classes.idl` (COM class/interface registration artifacts).
  - `xact_dll.c` (DLL entry/COM exports implementation glue).

**Dependencies**
- `IMPORTS = $(FAUDIO_PE_LIBS) ole32 uuid`
  - FAudio PE libs: backend audio implementation dependency.
  - `ole32`, `uuid`: COM activation / CLSID-IID infrastructure.
- `EXTRAINCL = $(FAUDIO_PE_CFLAGS)`: pulls FAudio include flags into this build.

**Integration role**
Acts as a version-specific Wine DLL shim that likely maps legacy XACT 2.9 app expectations onto shared XACT/FAudio implementation code.

**Risks**
- Version drift risk if shared `PARENTSRC` logic changes in ways incompatible with `XACT3_VER=0x0209`.
- Build/runtime coupling to FAudio flags/libs; misconfigured FAudio toolchain could break this module.
- COM registration/runtime behavior depends on correct IDL/spec alignment.

**Study notes**
- Cross-check how `XACT3_VER` gates code paths in `xact_dll.c` and shared parent sources.
- Compare with neighboring `xactengine*` Makefiles to understand versioning pattern and deltas.

---

### `sources/gaming/wine/dlls/xactengine2_9/xactengine2_9.spec`

**Purpose**
Wine `.spec` export map defining the DLL’s exported entry points and call conventions.

**Important symbols / configuration**
Exports four COM server functions, all marked `-private`:
- `DllCanUnloadNow()`
- `DllGetClassObject(ptr ptr ptr)`
- `DllRegisterServer()`
- `DllUnregisterServer()`

`stdcall` calling convention matches Windows COM server export expectations.

**Dependencies**
Indirect COM dependency surface (implemented against `ole32`/class factory flow), consistent with Makefile imports.

**Integration role**
Provides the COM server ABI boundary: class factory retrieval, unload signaling, and registry registration/unregistration for the XACT 2.9 component.

**Risks**
- `-private` visibility means intended for internal/COM loader use, not broad public API; accidental external reliance is brittle.
- Any mismatch between `.spec` signatures and C implementations can cause hard runtime failures.
- Registration functions can be sensitive to registry/class metadata consistency from IDL-generated artifacts.

**Study notes**
- Verify exported symbol ordinals/signatures against implementation in `xact_dll.c`.
- Compare with other `xactengine` version `.spec` files to identify intended compatibility surface.

