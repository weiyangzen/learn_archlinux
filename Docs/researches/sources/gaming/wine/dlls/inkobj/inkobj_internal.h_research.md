# Research: sources/gaming/wine/dlls/inkobj/inkobj_internal.h

Source group: `group-018919-7fd1c7fddef4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/inkobj/Makefile.in`

**Purpose**
- Defines build metadata for Wine’s `inkobj.dll` module.

**Important symbols / configuration**
- `MODULE = inkobj.dll`: names the produced DLL.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: requests native DLL preference behavior in Wine’s build/wrapper tooling.
- `SOURCES = inkobj.c`: only one C source is compiled into this DLL.

**Dependencies**
- Build-system level dependency on Wine make infrastructure and toolchain flags (`-Wb,...` is Wine-specific build usage).

**Integration role**
- Establishes this as a minimal/stub DLL target in the Wine tree with a single implementation file.

**Risks**
- Native-preference flag can mask incomplete builtin implementation by preferring native where available; behavior differences may be environment-dependent.
- Single-source composition suggests very limited feature coverage.

**Study notes**
- Check other Wine DLL `Makefile.in` files with similar `--prefer-native` usage to understand intended fallback policy.

---

## `sources/gaming/wine/dlls/inkobj/inkobj.c`

**Purpose**
- Provides runtime entrypoint implementation(s) for `inkobj.dll`; currently only `DllGetClassObject` is implemented as a stub.

**Important symbols / configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(inkobj)`: routes debug output under `inkobj` channel.
- `HRESULT WINAPI DllGetClassObject(...)`: COM class factory entrypoint.
- Current behavior:
  - Emits `FIXME` with requested CLSID (`debugstr_guid(rclsid)`).
  - Returns `CLASS_E_CLASSNOTAVAILABLE`.

**Dependencies**
- Internal header `inkobj_internal.h`.
- Wine debug macros/runtime (`FIXME`, `debugstr_guid`).
- COM and Win32 types (`REFCLSID`, `REFIID`, `HRESULT`, `CLASS_E_CLASSNOTAVAILABLE`).

**Integration role**
- Acts as a non-functional placeholder so callers can link/load symbol, but no COM class can be instantiated from this module.

**Risks**
- Any consumer expecting InkObj COM classes will fail at activation time.
- Stub behavior may lead to silent feature gaps unless debug logs are monitored.
- Only one exported function is implemented in C, while spec lists additional exports (likely unresolved/stubbed elsewhere by build stubs or missing behavior).

**Study notes**
- Next step for functional support is implementing class-factory dispatch in `DllGetClassObject` and matching CLSID→factory mappings.

---

## `sources/gaming/wine/dlls/inkobj/inkobj.spec`

**Purpose**
- Declares DLL export table/signatures for Wine’s `inkobj.dll`.

**Important symbols / configuration**
- Private stdcall exports:
  - `DllCanUnloadNow()`
  - `DllGetClassObject(ptr ptr ptr)`
  - `DllRegisterServer()`
  - `DllUnregisterServer()`
- `-private` indicates non-public/internal export handling in Wine spec context.

**Dependencies**
- Depends on matching implementations or generated stubs during Wine build.
- COM registration/unregistration conventions implied by exported names.

**Integration role**
- Defines ABI surface expected by COM loader/registration flows even if implementation is partial.

**Risks**
- Exported API promises more than current C file visibly implements; unresolved or stubbed behavior can break COM registration/activation scenarios.
- Signature mismatch risks if implementation diverges from spec declarations.

**Study notes**
- Verify where `DllCanUnloadNow`, `DllRegisterServer`, and `DllUnregisterServer` are provided (generated stubs vs additional source not in this work item).

---

## `sources/gaming/wine/dlls/inkobj/inkobj_internal.h`

**Purpose**
- Central internal include header for `inkobj` module; aggregates required Win32/COM and Wine debug headers.

**Important symbols / configuration**
- Include guard: `INKOBJ_INTERNAL_H`.
- `#define COBJMACROS`: enables COM interface macro-style calls.
- Includes:
  - Core Win headers: `windef.h`, `winbase.h`, `winerror.h`, `winuser.h`
  - COM/OLE: `ole2.h`
  - Ink automation API: `msinkaut.h`
  - Wine logging: `wine/debug.h`

**Dependencies**
- Strong dependency on Wine’s Windows compatibility headers and COM type system.
- `msinkaut.h` indicates intended interoperability with Microsoft Ink Automation interfaces.

**Integration role**
- Provides consistent compile environment and API surface for `inkobj.c` and future module sources.

**Risks**
- Broad header inclusion can hide minimal dependency boundaries and increase compile coupling.
- `msinkaut.h` inclusion without implementation may signal planned-but-unfinished feature area.

**Study notes**
- Presence of `msinkaut.h` is the key clue for future class/interface work: identify Ink COM interfaces and CLSIDs expected by `DllGetClassObject`.

