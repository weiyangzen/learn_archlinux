# Research: sources/gaming/wine/dlls/wimgapi/wimgapi.spec

Source group: `group-019628-d83b7161aab1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wimgapi/Makefile.in`

**Purpose**
- Declares the Wine module build unit for `wimgapi.dll` and its source list.

**Important symbols/configuration**
- `MODULE = wimgapi.dll`: names the produced DLL.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: marks this DLL as preferring native Windows implementation when available.
- `SOURCES = main.c`: only one C translation unit is compiled.

**Dependencies**
- Build-time dependency on Wine’s make/build infrastructure and `main.c`.

**Integration role**
- Connects this DLL into Wine’s loader/export system; works together with `wimgapi.spec` to define ABI-visible exports.

**Risks**
- Single-source/stub-only implementation means ABI exists but functionality is mostly absent.
- `--prefer-native` can hide Wine-side behavior gaps in environments with native DLLs, making test coverage uneven.

**Study notes**
- Track how `--prefer-native` affects module resolution in your Wine setup.
- Compare with richer Wine DLL Makefiles to see when extra sources/tests are usually added.

---

## FILE: `sources/gaming/wine/dlls/wimgapi/main.c`

**Purpose**
- Minimal implementation file for `wimgapi`; currently provides a few exported entrypoints as stubs.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(wimgapi)`: enables categorized debug logging.
- Implemented functions:
  - `WIMRegisterMessageCallback(...)` → logs `FIXME`, returns `0`.
  - `WIMGetMountedImages(...)` → logs `FIXME`, sets `ERROR_CALL_NOT_IMPLEMENTED`, returns `0` (`FALSE`).
  - `WIMCreateFile(...)` → logs `FIXME`, sets `ERROR_CALL_NOT_IMPLEMENTED`, returns `NULL`.

**Dependencies**
- Windows/Wine headers: `windef.h`, `winbase.h`, `wimgapi.h`, `wine/debug.h`.
- Runtime dependency on Win32 error handling (`SetLastError`) and Wine debug helpers (`FIXME`, `debugstr_w`).

**Integration role**
- Supplies concrete implementations for a small subset of exports declared in `wimgapi.spec`.
- Acts as a placeholder ABI surface so programs can link/load without full WIM functionality.

**Risks**
- Behavior mismatch: `WIMRegisterMessageCallback` returns `0` without setting `LastError`, unlike other stubs.
- Stub success/failure semantics may confuse callers that only check handle/return values.
- No actual WIM file/mount operations; any consumer needing real imaging APIs will fail or degrade.

**Study notes**
- Verify expected return/error contracts against Microsoft WIMGAPI docs before implementing.
- Prioritize consistent error signaling across stubs as a low-risk correctness improvement.

---

## FILE: `sources/gaming/wine/dlls/wimgapi/wimgapi.spec`

**Purpose**
- Defines exported symbols and calling conventions for `wimgapi.dll` in Wine.

**Important symbols/configuration**
- Private COM-style/loader exports:
  - `DllCanUnloadNow`, `DllMain` marked `-private`.
- Implemented exports wired to C code:
  - `WIMCreateFile(wstr long long long long ptr)`
  - `WIMGetMountedImages(ptr ptr)`
  - `WIMRegisterMessageCallback(long ptr ptr)`
- Most other WIMGAPI APIs are `@ stub`, signaling unimplemented exports with stable ABI presence.

**Dependencies**
- Must stay synchronized with function signatures in `main.c` and declarations in `wimgapi.h`.
- Relies on Wine spec tooling to generate entrypoint thunks.

**Integration role**
- Primary ABI contract for applications importing `wimgapi.dll`.
- Enables partial compatibility by exposing function names/ordinals even when implementations are missing.

**Risks**
- Signature drift between `.spec` and C prototypes can cause stack/call corruption.
- Large stub surface means high functional gap for deployment/imaging tools.
- Private `DllMain`/`DllCanUnloadNow` presence suggests COM/loader compatibility expectations not covered here.

**Study notes**
- Audit implemented-vs-stubbed export coverage regularly.
- When adding implementations, start with high-usage APIs from this spec and validate calling convention/type exactness first.

