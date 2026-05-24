# Research: sources/gaming/wine/dlls/qdvd/qdvd_classes.idl

Source group: `group-019346-be6e6fb13374`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/qdvd/Makefile.in`
- **Purpose**: Build definition for Wine’s `qdvd.dll` (DirectShow DVD support module).
- **Important configuration**:
  - `MODULE = qdvd.dll`
  - `IMPORTS = strmbase strmiids uuid ole32 msvcrt` (core DirectShow base classes + COM/runtime deps)
  - `VER_PRODUCTVERSION = 6,5,1,904` (Windows-version compatibility metadata)
  - `SOURCES`: `graph.c`, `navigator.c`, `qdvd_classes.idl`, `qdvd_main.c`
- **Dependencies**: Strong coupling to Wine DirectShow (`strmbase`, `strmiids`) and COM (`ole32`, `uuid`).
- **Integration role**: Declares link-time/module-level wiring; determines which COM classes/entrypoints land in the DLL.
- **Risks**: Missing source or import mismatch will fail build/link; version metadata may affect app compatibility heuristics.
- **Study notes**: Treat this as the module manifest; correlate with `qdvd.spec` exports and IDL registration artifacts.

## `sources/gaming/wine/dlls/qdvd/graph.c`
- **Purpose**: Implements COM object for `IDvdGraphBuilder` (DVD graph builder class).
- **Important symbols**:
  - `struct graph_builder` with `IUnknown_inner`, `IDvdGraphBuilder_iface`, `outer_unk`, `refcount`
  - COM methods: `inner_QueryInterface/AddRef/Release` for inner unknown
  - `graph_builder_*` methods forwarding to `outer_unk` (aggregation-aware)
  - `graph_builder_create()` constructor
- **Behavior/status**:
  - COM lifetime/aggregation infrastructure is implemented.
  - Functional APIs (`GetFiltergraph`, `GetDvdInterface`, `RenderDvdVideoVolume`) are stubs returning `E_NOTIMPL`.
- **Dependencies**: `qdvd_private.h`, Wine debug macros, COM helpers (`IsEqualGUID`, `IUnknown_*`), CRT alloc/free.
- **Integration role**: Instantiated via class factory in `qdvd_main.c` for `CLSID_DvdGraphBuilder`.
- **Risks**: Feature-level non-functionality despite class availability; clients may succeed at object creation then fail at runtime calls.
- **Study notes**: Good reference for Wine’s COM aggregation pattern (inner unknown + outer forwarding).

## `sources/gaming/wine/dlls/qdvd/navigator.c`
- **Purpose**: Implements DVD Navigator DirectShow filter shell exposing `IDvdControl2` and `IDvdInfo2`.
- **Important symbols**:
  - `struct navigator` embeds `strmbase_filter` and two COM interfaces.
  - `filter_ops` (`navigator_query_interface`, `navigator_get_pin`, `navigator_destroy`)
  - Full vtables `dvd_control2_vtbl` and `dvd_info2_vtbl`
  - `navigator_create()` constructor with `strmbase_filter_init(..., &CLSID_DVDNavigator, ...)`
- **Behavior/status**:
  - Object creation, interface exposure, refcount forwarding, and destruction are implemented.
  - `navigator_get_pin()` returns `NULL` (no pins exposed).
  - Almost all `IDvdControl2` / `IDvdInfo2` methods are `FIXME` stubs returning `E_NOTIMPL`.
- **Dependencies**: `qdvd_private.h`, `wine/strmbase.h`, DirectShow/DVD types from `dshow.h`.
- **Integration role**: Registers runtime class behavior for `CLSID_DVDNavigator`; intended to participate in filter graphs.
- **Risks**:
  - No pins means no media flow integration currently.
  - Broad API surface stubbed: high compatibility gap for DVD playback/control apps.
- **Study notes**: This file is mostly interface scaffolding; implementation work should likely start with pin model + minimum control/info methods used by common players.

## `sources/gaming/wine/dlls/qdvd/qdvd.spec`
- **Purpose**: Wine spec export table for DLL entrypoints.
- **Important exports**:
  - `DllCanUnloadNow`
  - `DllGetClassObject`
  - `DllRegisterServer`
  - `DllUnregisterServer`
  - All marked `-private` (internal Wine export classification)
- **Dependencies**: Requires corresponding implementations (some may come from shared Wine COM/RPC support, not shown in provided files).
- **Integration role**: Enables COM activation and registration lifecycle.
- **Risks**: Export/implementation mismatch would break COM registration or activation paths.
- **Study notes**: Cross-check with actual symbol definitions in this module tree when validating link completeness.

## `sources/gaming/wine/dlls/qdvd/qdvd_classes.idl`
- **Purpose**: COM class registration metadata for DVD-related coclasses.
- **Important symbols/config**:
  - `coclass DvdGraphBuilder` UUID `fcc152b7-f372-11d0-8e00-00c04fd7c08b`
  - `coclass DVDNavigator` UUID `9b8c4620-2c1a-11d0-8493-00a02438ad48`
  - `threading(both)` for both classes
  - `#pragma makedep register` indicates registration artifact generation dependency.
- **Dependencies**: MIDL/IDL toolchain and Wine registration pipeline.
- **Integration role**: Supplies CLSID/type registration inputs that align with runtime class factories in `qdvd_main.c`.
- **Risks**: UUID/threading mismatch against implementation would cause COM behavior inconsistencies.
- **Study notes**: Use this as source of truth for CLSIDs; confirm one-to-one mapping with `DllGetClassObject` branches.

## `sources/gaming/wine/dlls/qdvd/qdvd_main.c`
- **Purpose**: COM class-factory/activation hub for `qdvd.dll`.
- **Important symbols**:
  - `struct class_factory` with function pointer `create_instance`
  - `class_factory_*` methods implementing `IClassFactory`
  - Static factories: `graph_builder_cf`, `navigator_cf`
  - `DllGetClassObject()` dispatches by CLSID
- **Behavior/status**:
  - `CreateInstance` correctly handles COM aggregation rule (`outer` + non-`IUnknown` => `E_NOINTERFACE`).
  - `AddRef/Release` are non-counting constants (typical static factory pattern).
  - `LockServer` is stub-ish (`FIXME`) but returns `S_OK`.
- **Dependencies**: `qdvd_private.h`, `rpcproxy.h`, COM APIs/types.
- **Integration role**: Central runtime bridge from CLSID to constructors (`graph_builder_create`, `navigator_create`).
- **Risks**: If constructors remain mostly stubs, activation succeeds but functionality is minimal; can mislead capability detection.
- **Study notes**: This is the first file to inspect when COM activation fails (`CLASS_E_CLASSNOTAVAILABLE` path).

## `sources/gaming/wine/dlls/qdvd/qdvd_private.h`
- **Purpose**: Internal shared header for qdvd module.
- **Important symbols/config**:
  - Includes `dshow.h`, `wine/debug.h`
  - `#define COBJMACROS` for COM macro-style method calls
  - Constructor declarations:
    - `HRESULT graph_builder_create(IUnknown *outer, IUnknown **out);`
    - `HRESULT navigator_create(IUnknown *outer, IUnknown **out);`
- **Dependencies**: DirectShow SDK-like headers and Wine debug infrastructure.
- **Integration role**: Minimal internal contract binding `qdvd_main.c`, `graph.c`, `navigator.c`.
- **Risks**: Thin interface means hidden coupling lives in source files; changes to constructors/interfaces can ripple quickly.
- **Study notes**: Stable seam for extending module classes; keep constructor signatures COM-aggregation-safe.

