# Research: sources/gaming/wine/dlls/dsquery/dsquery.spec

Source group: `group-018793-8420c3cdce6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dsquery/Makefile.in`

- **Purpose**: Build definition for Wine’s `dsquery.dll` module.
- **Important configuration/symbols**:
  - `MODULE = dsquery.dll`
  - `IMPORTS = uuid` (links against UUID/GUID support)
  - `SOURCES = dsquery.idl main.c`
- **Dependencies**:
  - Build-time: Wine build system rules for DLLs and IDL processing.
  - Runtime linkage implication: UUID infrastructure for COM class/interface identifiers.
- **Integration role**:
  - Wires IDL + C implementation into a loadable COM-style DLL within Wine.
- **Risks**:
  - Minimal in this file; risk is mostly indirect (if `uuid` import or source list diverges from implementation/exports).
- **Study notes**:
  - Keep this in sync with `.spec` exports and any new COM classes/interfaces introduced in IDL/C.

## `sources/gaming/wine/dlls/dsquery/dsquery.idl`

- **Purpose**: IDL entry point for dsquery-related COM registration/type generation.
- **Important configuration/symbols**:
  - `#pragma makedep register` indicates registration-related build dependency behavior in Wine.
  - `#include "cmnquery.idl"` pulls actual interface/class definitions (not defined locally here).
- **Dependencies**:
  - `cmnquery.idl` is the key source of COM contract data.
- **Integration role**:
  - Acts as a thin wrapper so dsquery participates in COM proxy/stub/type metadata generation via shared common-query definitions.
- **Risks**:
  - Hidden coupling: most semantic changes happen in `cmnquery.idl`; this file can look stable while behavior/contracts shift.
- **Study notes**:
  - To understand interface layout/CLSIDs/IIDs fully, inspect `cmnquery.idl` and generated headers.

## `sources/gaming/wine/dlls/dsquery/dsquery.spec`

- **Purpose**: Export table declaration for `dsquery.dll` in Wine.
- **Important configuration/symbols**:
  - Public ordinal stubs: `OpenSavedDsQuery`, `OpenSavedDsQueryW`, `OpenQueryWindow` (all stubbed).
  - Placeholder ordinal stubs `512`–`521`.
  - Private COM DLL entry points:
    - `DllCanUnloadNow` (declared private stdcall)
    - `DllGetClassObject` (private stdcall, implemented)
    - `DllRegisterServer` / `DllUnregisterServer` (private stdcall)
    - `DllInstall` (stub)
- **Dependencies**:
  - Must match function implementations in `main.c` (or elsewhere) and Wine loader expectations.
- **Integration role**:
  - Defines ABI surface exposed to Windows applications and COM runtime.
- **Risks**:
  - Many stubs indicate incomplete functionality; callers may encounter `E_NOTIMPL`/stub behavior.
  - Ordinal placeholders can create compatibility ambiguity if apps rely on undocumented ordinals.
- **Study notes**:
  - Cross-check which exports are actually implemented vs. stubbed to estimate app compatibility.

## `sources/gaming/wine/dlls/dsquery/main.c`

- **Purpose**: Core COM implementation for dsquery, currently centered on class factory + `ICommonQuery` skeleton.
- **Important symbols/configuration**:
  - Debug channel: `WINE_DEFAULT_DEBUG_CHANNEL(dsquery)`.
  - `struct query_class_factory` with function pointer `pfnCreateInstance`.
  - `query_class_factory_vtbl`: standard `IClassFactory` methods implemented.
  - `struct common_query` and `CommonQuery_vtbl` implementing `ICommonQuery`.
  - `CommonQuery_OpenQueryWindow(...)` currently stubbed (`E_NOTIMPL`).
  - `CommonQuery_create(...)` enforces non-aggregation (`CLASS_E_NOAGGREGATION`).
  - `DllGetClassObject(...)` returns class factory only for `CLSID_CommonQuery`.
- **Dependencies**:
  - COM/Win32 headers: `objbase.h`, `rpcproxy.h`, `cmnquery.h`, etc.
  - GUIDs/interfaces from `cmnquery` definitions.
  - Wine debug/logging and heap/refcount primitives.
- **Integration role**:
  - Entry point used by COM activation in Wine: class requests for `CLSID_CommonQuery` are routed to `CommonQuery_create`.
  - Serves as compatibility scaffold so apps can instantiate/query interfaces even though core feature methods are unimplemented.
- **Risks**:
  - `CommonQuery_create` does not set an explicit initial `ref` before `QueryInterface`; relies on `HEAP_ZERO_MEMORY` + `AddRef` side effect. Works, but fragile pattern if code changes.
  - `DllGetClassObject` allocates factory per call and returns raw struct pointer as `void*`; relies on ABI layout (`IClassFactory` as first field), which is valid but easy to misuse in future edits.
  - `ClassFactory_LockServer` is a no-op (`S_OK` + FIXME), so unload/lifetime semantics may be incomplete.
  - Main functionality (`OpenQueryWindow`) unimplemented; behavior gap likely visible to consumers.
- **Study notes**:
  - This is mostly infrastructure, not full feature logic.
  - Next research target should be how `cmnquery` contracts are expected to behave on native Windows, to map missing methods and expected data-object behavior.

