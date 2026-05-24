# Research: sources/gaming/wine/dlls/query/query_main.c

Source group: `group-019364-ecb83ffe1c15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/query/Makefile.in`
- **Purpose**: Build definition for Wine’s `query.dll` module.
- **Important symbols/config**:
  - `MODULE = query.dll`
  - `IMPORTS = uuid` (links against UUID support)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (biases toward native DLL behavior/loading preference)
  - `SOURCES = query_main.c` (single C implementation unit)
- **Dependencies**: Wine build system + `uuid` import library.
- **Integration role**: Registers this DLL in Wine’s DLL build graph with minimal implementation footprint.
- **Risks**:
  - `--prefer-native` can shift runtime behavior depending on native DLL presence, potentially masking or bypassing Wine’s builtin implementation.
  - Single-source module implies very limited functionality coverage.
- **Study notes**: Use this file to confirm linkage/load policy before debugging runtime differences between builtin and native `query.dll`.

### `sources/gaming/wine/dlls/query/query.spec`
- **Purpose**: Export table contract for `query.dll` (stdcall decorations, visibility, and stub declarations).
- **Important symbols/config**:
  - Private COM entry points: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
  - Implemented (non-stub) exports listed here: `CIState`, `LoadIFilter`, `LocateCatalogsA`, `LocateCatalogsW`.
  - Large set of `@ stub ...` exports (e.g., query tree builders, cache transaction APIs, performance data hooks, service entry points).
- **Dependencies**: Wine spec/loader export mechanism; consumers expecting Windows Query/Indexing APIs.
- **Integration role**: Provides ABI compatibility surface so apps can resolve symbols even when behavior is unimplemented.
- **Risks**:
  - Many stubs mean calls may fail at runtime despite successful symbol resolution.
  - Private COM exports indicate COM activation paths are expected but likely nonfunctional due to minimal backend.
- **Study notes**: Treat this as the authoritative API coverage map; compare against `query_main.c` to separate implemented vs placeholder behavior quickly.

### `sources/gaming/wine/dlls/query/query_main.c`
- **Purpose**: Minimal implementation of selected `query.dll` exports with diagnostic logging and fallback error returns.
- **Important symbols/config**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(query)` enables targeted Wine debug logs.
  - `DllGetClassObject(...)` logs `FIXME` and returns `CLASS_E_CLASSNOTAVAILABLE`.
  - `CIState(...)` logs and returns `CI_E_NOT_RUNNING`.
  - `LocateCatalogsA/W(...)` log and return `CI_E_NOT_RUNNING`.
  - `LoadIFilter(...)` logs, sets `*ppIUnk = NULL`, returns `E_NOTIMPL`.
- **Dependencies**:
  - Windows/Wine headers: `windef.h`, `winbase.h`, `ole2.h`, `ntquery.h`, `cierror.h`, etc.
  - Wine debug helpers (`debugstr_guid`, `debugstr_w`, `debugstr_a`).
- **Integration role**: Safe stub runtime that preserves expected signatures and failure semantics for unimplemented indexing/filter services.
- **Risks**:
  - `LoadIFilter` writes through `ppIUnk` unconditionally; null `ppIUnk` from caller would crash.
  - COM class factory is unavailable (`CLASS_E_CLASSNOTAVAILABLE`), so COM-based consumers cannot instantiate expected classes.
  - Returns indicate indexing service “not running,” which may alter app feature paths (search/filter/indexing disabled).
- **Study notes**:
  - Useful for tracing app dependency on Windows Content Indexing: watch for `query` channel `FIXME` logs.
  - Behavior is intentionally skeletal; extension work would start by replacing these hardcoded failure returns with partial functional shims.

