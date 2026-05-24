# Research: sources/gaming/wine/dlls/sfc_os/Makefile.in

Source group: `group-019430-798a3b22d608`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/sfc_os/Makefile.in`

**Purpose**
Build definition for Wine’s `sfc_os.dll` module (System File Checker / Windows File Protection surface).

**Important symbols/config**
- `MODULE = sfc_os.dll`: names the produced DLL.
- `IMPORTLIB = sfc_os`: generates import library for link-time symbol resolution.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: marks this builtin DLL as preferring a native Windows replacement when available.
- `SOURCES = sfc_os.c`: single implementation unit.

**Dependencies**
- Wine build system (`Makefile.in` conventions, `-Wb` winebuild flags).
- Export contract is completed via `sfc_os.spec`.

**Integration role**
- Minimal glue that wires one C source + spec exports into a loadable DLL.
- `--prefer-native` signals compatibility strategy: builtin fallback, native-first behavior.

**Risks**
- Native-preferred setting can hide/bypass builtin behavior during testing if native DLL exists.
- Single-source stub implementation means broad API surface but shallow functionality.

**Study notes**
- To understand runtime API behavior, read `sfc_os.c` and `sfc_os.spec` together; Makefile mostly states linkage policy.

---

### FILE: `sources/gaming/wine/dlls/sfc_os/sfc_os.c`

**Purpose**
Stub implementation of SFC/WFP and system restore related APIs exported by `sfc_os.dll`.

**Important symbols/config**
- Debug channel: `WINE_DEFAULT_DEBUG_CHANNEL(sfc)`.
- Implemented exported entry points:
  - `SfcGetNextProtectedFile` → always `FALSE`, sets `ERROR_NO_MORE_FILES`.
  - `SfcIsFileProtected` → always “not protected”: `FALSE`, sets `ERROR_FILE_NOT_FOUND`; one-time `FIXME`, then `TRACE`.
  - `SfcIsKeyProtected` → validates `hKey`; if null sets `ERROR_INVALID_HANDLE`, else returns not protected (`ERROR_FILE_NOT_FOUND`).
  - `SfcConnectToServer` → logs `FIXME`, returns `0`.
  - `SfpVerifyFile` → `FALSE`, `ERROR_CALL_NOT_IMPLEMENTED`.
  - `SRSetRestorePointA/W` → sets `status->nStatus = ERROR_SUCCESS`, but returns `FALSE`.
- Includes indicate API domains:
  - Win32 base/error/registry types (`windef.h`, `winbase.h`, `winerror.h`, `winreg.h`)
  - SFC/restore interfaces (`sfc.h`, `srrestoreptapi.h`).

**Dependencies**
- Wine debug/logging macros (`wine/debug.h`).
- Windows-compatible type system and error semantics.
- Export wiring expected from `sfc_os.spec`.

**Integration role**
- Provides linker/runtime satisfaction for apps expecting `sfc_os` symbols.
- Emulates “non-protected / unimplemented” outcomes rather than real SFC behavior.
- Keeps caller flows alive where hard failure would break startup, but may alter logic paths.

**Risks**
- Behavioral divergence from Windows:
  - Protection checks always negative.
  - Restore-point APIs return `FALSE` even when status is set to success (potentially inconsistent for callers).
- Potential null-deref in `SRSetRestorePointA/W` if `status == NULL` (no guard before write).
- `SfcConnectToServer` return meaning is unclear without real protocol/state handling.

**Study notes**
- This file is intentionally skeletal; useful for compatibility scaffolding, not feature correctness.
- Error-code choices (`ERROR_FILE_NOT_FOUND`, `ERROR_CALL_NOT_IMPLEMENTED`) are key to caller behavior and should be regression-tested if changed.

---

### FILE: `sources/gaming/wine/dlls/sfc_os/sfc_os.spec`

**Purpose**
Defines exported symbols/ordinals/calling conventions for `sfc_os.dll`.

**Important symbols/config**
- Mix of `@ stub` and `@ stdcall` entries.
- Implemented via C file (`stdcall` mapped functions):
  - `SRSetRestorePointA/W`
  - `SfcConnectToServer`
  - `SfcGetNextProtectedFile`
  - `SfcIsFileProtected`
  - `SfcIsKeyProtected`
  - `SfpVerifyFile`
- Unimplemented stubs include:
  - `BeginFileMapEnumeration`, `CloseFileMapEnumeration`, `GetNextFileMapContent`
  - `SfcClose`, `SfcFileException`, `SfcInitProt`, `SfcInitiateScan`, `SfcInstallProtectedFiles`, `SfcTerminateWatcherThread`
  - `SfpDeleteCatalog`, `SfpInstallCatalog`

**Dependencies**
- Wine spec tooling (`winebuild`) and ABI conformance for Win32 callers.
- Signature correctness between `.spec` and `sfc_os.c`.

**Integration role**
- Establishes DLL ABI contract even when functions are stubs.
- Controls what applications can dynamically resolve and call.

**Risks**
- Large stubbed surface can satisfy imports but fail at runtime functionality.
- Any signature mismatch between spec and C impl would be high-impact ABI breakage.

**Study notes**
- Use this file as the authoritative export map; compare against `sfc_os.c` to identify implemented vs placeholder behavior quickly.

