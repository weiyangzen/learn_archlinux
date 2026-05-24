# Research: sources/gaming/wine/dlls/xactengine2_4/xactengine2_4.spec

Source group: `group-019864-cd52b9dc5db5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/xactengine2_4/Makefile.in`

**Purpose**
- Defines how Wine builds the `xactengine2_4.dll` module (XACT 2.4 variant), reusing shared implementation from `../xactengine3_7`.

**Important symbols / configuration**
- `MODULE = xactengine2_4.dll`: output DLL name.
- `EXTRADEFS = -DXACT3_VER=0x0204`: compile-time version selector; likely gates version-specific behavior in shared source.
- `PARENTSRC = ../xactengine3_7`: pulls source/layout from the 3.7 tree, indicating code sharing/backporting.
- `SOURCES`:
  - `xact_classes.idl` (COM/interface/type metadata input)
  - `xact_dll.c` (DLL entry/COM exports implementation glue)

**Dependencies**
- `IMPORTS = $(FAUDIO_PE_LIBS) ole32 uuid`
  - FAudio PE libs for audio/XACT backend functionality.
  - `ole32`, `uuid` for COM plumbing and GUID handling.
- `EXTRAINCL = $(FAUDIO_PE_CFLAGS)` injects FAudio-related include/compile flags.

**Integration role**
- Acts as a versioned wrapper/build target within Wine’s multiple `xactengine*` DLL family, with behavior controlled by `XACT3_VER` while sharing parent codebase.

**Risks**
- Heavy reliance on shared parent source can introduce subtle regressions if parent code changes and `XACT3_VER=0x0204` paths are incomplete.
- Build/runtime coupling to FAudio flags/libs can break if PE/non-PE or flag expectations drift.

**Study notes**
- Next verification points: inspect parent source conditionals keyed by `XACT3_VER`, and confirm `xact_classes.idl` outputs match expected COM registration/class IDs for 2.4.

---

### FILE: `sources/gaming/wine/dlls/xactengine2_4/xactengine2_4.spec`

**Purpose**
- Declares exported entry points for the DLL in Wine’s `.spec` format.

**Important symbols / configuration**
- Exports four COM server-standard functions, all marked `-private`:
  - `DllCanUnloadNow()`
  - `DllGetClassObject(ptr ptr ptr)`
  - `DllRegisterServer()`
  - `DllUnregisterServer()`

**Dependencies**
- Implicit COM dependency (consistent with `ole32` import in Makefile) for class object and registration flows.

**Integration role**
- Defines external ABI surface expected by loader/COM infrastructure for this module; likely implemented in `xact_dll.c`/shared parent code.

**Risks**
- `-private` visibility means intentionally non-public API surface beyond COM lifecycle exports; mismatch between `.spec` declarations and implementation signatures would cause load-time/export issues.
- No other exports: if callers expect additional XACT-specific exported functions (instead of COM activation), compatibility depends entirely on COM class activation paths.

**Study notes**
- Cross-check actual exported ordinals/signatures against native behavior for XACT 2.4 and confirm registration paths map to CLSIDs/interfaces emitted from `xact_classes.idl`.

