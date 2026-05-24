# Research: sources/gaming/wine/dlls/dxcore/Makefile.in

Source group: `group-018811-6f27ef407b37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dxcore/Makefile.in`
- **Purpose**: Build definition for Wine’s `dxcore.dll`.
- **Important configuration**:
  - `MODULE = dxcore.dll`
  - `IMPORTS = wined3d` (links against Wine’s D3D backend layer)
  - `SOURCES = dxcore.c` (single implementation file)
- **Dependencies**: Hard dependency on `wined3d` for adapter enumeration/metadata.
- **Integration role**: Connects this DLL into Wine’s build system as a thin DXCore façade over `wined3d`.
- **Risks**: Single-source module means most behavior concentration in one file; no separation between COM plumbing and backend logic.
- **Study notes**: Start here to confirm linkage assumptions before tracing runtime behavior in `dxcore.c`.

### `sources/gaming/wine/dlls/dxcore/dxcore.c`
- **Purpose**: Partial DXCore COM implementation (`IDXCoreAdapterFactory`, `IDXCoreAdapterList`, `IDXCoreAdapter`) backed by `wined3d` adapters.
- **Important symbols / behavior**:
  - Export target implementation: `DXCoreCreateAdapterFactory()`.
  - COM objects:
    - `dxcore_adapter` with adapter identifier data from `wined3d_adapter_get_identifier()`.
    - `dxcore_adapter_list` storing array of adapter objects.
    - `dxcore_adapter_factory` as a static singleton-like global object.
  - Implemented adapter properties:
    - `InstanceLuid`, `DriverVersion`, `HardwareID`, `IsHardware`, `DriverDescription`.
  - Key helper flow:
    - `get_adapters()` -> creates `wined3d` instance, enumerates adapters, wraps each in `dxcore_adapter`.
    - `GetAdapterByLuid()` -> linear scan over `wined3d` adapters by LUID.
- **Dependencies**:
  - `dxcore.h` for DXCore interfaces/types.
  - `wine/wined3d.h` for adapter discovery and identifiers.
  - Wine COM/debug infrastructure (`IUnknown`, `TRACE`, `FIXME`, `Interlocked*`).
- **Integration role**:
  - Provides ABI-visible DXCore entrypoint and enough adapter/property surface for apps expecting basic DXCore enumeration.
  - Bridges Windows DXCore calls into Wine GPU adapter metadata.
- **Risks / gaps**:
  - Many methods are stubs (`E_NOTIMPL`/`FALSE`), including state queries, notifications, sorting, factory retrieval.
  - `IsPropertySupported()` currently returns `FALSE` unconditionally, despite some properties being implemented; possible contract mismatch for callers that gate on support checks.
  - `CreateAdapterList()` enforces non-empty attribute filter but does not actually apply filtering (`semi-stub`).
  - `IsValid()` always `FALSE`, which may cause clients to reject otherwise usable adapters.
  - Static factory refcount is mutable but object lifetime is process-static; behavior relies on non-freeing singleton semantics.
- **Study notes**:
  - Treat this as a compatibility scaffold, not full DXCore.
  - When debugging app behavior, check whether app relies on unimplemented support-check/state APIs rather than only `GetAdapterByLuid`/basic properties.

### `sources/gaming/wine/dlls/dxcore/dxcore.spec`
- **Purpose**: Declares DLL export table entry for Wine loader.
- **Important symbols/configuration**:
  - `@ stdcall DXCoreCreateAdapterFactory(ptr ptr)`
- **Dependencies**: Must match function signature/ABI in `dxcore.c`.
- **Integration role**: Exposes the canonical DXCore factory creation entrypoint to callers.
- **Risks**: Any signature/calling-convention mismatch here would break dynamic linking/calls.
- **Study notes**: Use this as the authoritative exported API surface for this module (currently one exported function).

