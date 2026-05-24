# Research: sources/gaming/wine/dlls/xactengine3_2/xactengine3_2.spec

Source group: `group-019869-f662c400e492`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/xactengine3_2/Makefile.in`

**Purpose**
- Build definition for Wine’s `xactengine3_2.dll` module (XACT 3.2 variant), reusing shared implementation from a newer sibling source tree.

**Important symbols / configuration**
- `MODULE = xactengine3_2.dll`: output PE DLL name.
- `IMPORTS = $(FAUDIO_PE_LIBS) ole32 uuid`: links against FAudio-related libs plus COM support/system UUIDs.
- `EXTRAINCL = $(FAUDIO_PE_CFLAGS)`: injects FAudio include/compiler flags.
- `EXTRADEFS = -DXACT3_VER=0x0302`: compile-time version switch selecting XACT 3.2 behavior.
- `PARENTSRC = ../xactengine3_7`: source inheritance/shared code strategy; this module likely compiles common code from `xactengine3_7`.
- `SOURCES`: only `xact_classes.idl` and `xact_dll.c`, suggesting thin wrapper/COM entrypoint layer around shared core.

**Dependencies**
- Build-time/runtime dependence on FAudio toolchain variables (`FAUDIO_PE_LIBS`, `FAUDIO_PE_CFLAGS`).
- COM-related dependencies via `ole32` and `uuid`.
- Structural dependency on sibling directory `../xactengine3_7` for parent sources.

**Integration role**
- Provides version-specific DLL packaging for applications expecting `xactengine3_2.dll`, while minimizing duplication through parent-source reuse and version macro gating.

**Risks**
- Version skew risk: parent source updates (`xactengine3_7`) could regress 3.2 behavior if `XACT3_VER` conditionals are incomplete.
- Build fragility if FAudio PE vars are unset/misconfigured.
- Thin source list implies functionality concentration in shared code; debugging version-specific issues may require tracing parent implementation.

**Study notes**
- Next high-value read targets: `xact_dll.c` and shared sources under `../xactengine3_7` to map `XACT3_VER` condition branches.
- Check build system rules for how `PARENTSRC` is merged into compilation units.

---

### `sources/gaming/wine/dlls/xactengine3_2/xactengine3_2.spec`

**Purpose**
- Wine spec file exporting COM-style DLL entrypoints for `xactengine3_2.dll`.

**Important symbols / configuration**
- Exports (all `-private`):
  - `DllCanUnloadNow()`
  - `DllGetClassObject(ptr ptr ptr)`
  - `DllRegisterServer()`
  - `DllUnregisterServer()`
- `stdcall` calling convention for all entries, matching Windows COM DLL conventions.

**Dependencies**
- Runtime COM lifecycle expectations (class factory retrieval, registration/unregistration, unload checks).
- Tied to implementations in compiled C sources (likely `xact_dll.c` or parent-shared code).

**Integration role**
- Defines the externally visible ABI surface used by COM consumers/loader behavior in Wine.
- `-private` indicates these exports are not for normal app-facing API surface, but for COM/module plumbing.

**Risks**
- ABI mismatch risk if signatures or calling conventions diverge from expected Windows behavior.
- Registration path correctness depends on corresponding implementation and Wine registry handling.

**Study notes**
- Verify implementation mapping for each exported symbol and confirm registration CLSIDs/types via `xact_classes.idl`.
- Compare with other XACT version spec files to identify intentional export differences vs. shared template reuse.

