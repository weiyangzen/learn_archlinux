# Research: sources/gaming/wine/dlls/ntdsapi/ntdsapi.spec

Source group: `group-019266-a0f78a9eee4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/ntdsapi/Makefile.in`
- **Purpose:** Build definition for Wine’s `ntdsapi.dll` module.
- **Important config/symbols:**  
  - `MODULE = ntdsapi.dll`  
  - `IMPORTLIB = ntdsapi`  
  - `IMPORTS = user32` (needed by code paths using `wsprintfW`)  
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (biases toward native DLL when available)  
  - `SOURCES = ntdsapi.c`
- **Dependencies:** Wine build system + `user32` import linkage.
- **Integration role:** Registers this DLL as a Wine-provided implementation surface for NTDS API exports.
- **Risks:** `--prefer-native` can mask Wine implementation gaps during runtime by loading Windows native DLL instead.
- **Study notes:** Check whether downstream tests assume builtin behavior or native override behavior.

### `sources/gaming/wine/dlls/ntdsapi/ntdsapi.c`
- **Purpose:** Partial NTDS API implementation; mostly stubs plus a few SPN-related functions.
- **Important symbols/configuration:**  
  - `WINE_DEFAULT_DEBUG_CHANNEL(ntdsapi)` for trace/fixme logging.  
  - `strdupAtoW()` helper for ANSI→UTF-16 conversion.  
  - Implemented (non-stub) logic: `DsMakeSpnW`, `DsMakeSpnA`, `DsClientMakeSpnForTargetServerW`.  
  - Stubbed with `ERROR_CALL_NOT_IMPLEMENTED`: `DsBindA/W`, `DsGetSpnA`, `DsServerRegisterSpnA/W`, `DsCrackNamesA/W`.
- **Dependencies:** Win32 string/encoding APIs (`MultiByteToWideChar`, `WideCharToMultiByte`, `lstrlenW`, `wsprintfW`), IP parsing helpers (`RtlIpv4StringToAddressExW`, `RtlIpv6StringToAddressExW`), Wine debug macros.
- **Integration role:** Provides minimal compatibility for callers that only need SPN string construction; broader AD/Directory operations are not implemented.
- **Risks:**  
  - Heavy stub surface means many real-world NTDS operations will fail at runtime.  
  - `DsMakeSpnA` overflow path sets `ERROR_BUFFER_OVERFLOW` but does not clearly publish required size back in `*spn_length` for that branch.  
  - `DsMakeSpnW` assumes writable `spn` when buffer length is sufficient; caller misuse could crash.  
  - SPN construction semantics (especially `ref` suppression for IP literals) may differ from Windows edge-case behavior.
- **Study notes:**  
  - Prioritize conformance checks for `DsMakeSpnW/A` and `DsClientMakeSpnForTargetServerW` against Windows behavior.  
  - Add/inspect tests for buffer-size contracts, null handling, and IP-literal/ref interactions.

### `sources/gaming/wine/dlls/ntdsapi/ntdsapi.spec`
- **Purpose:** Export definition for `ntdsapi.dll` entry points and calling conventions.
- **Important symbols/configuration:**  
  - Large export list; majority marked `@ stub`.  
  - Implemented exports mapped as `@ stdcall`: `DsBindA/W`, `DsClientMakeSpnForTargetServerW`, `DsCrackNamesA/W`, `DsGetSpnA`, `DsMakeSpnA/W`, `DsServerRegisterSpnA/W`.
- **Dependencies:** Wine spec loader/PE export generation; signatures must match implementation prototypes.
- **Integration role:** Establishes ABI presence for applications expecting `ntdsapi.dll`, even when behavior is stubbed.
- **Risks:**  
  - Exported-but-stubbed APIs can satisfy load-time linking but fail functionally at call time.  
  - Any signature mismatch between `.spec` and C implementations would cause calling/stack issues (needs continual verification).
- **Study notes:**  
  - Cross-check `.spec` signatures with `ntdsapi.h` and function definitions.  
  - Track which stub exports are most requested by target apps to prioritize implementation.

