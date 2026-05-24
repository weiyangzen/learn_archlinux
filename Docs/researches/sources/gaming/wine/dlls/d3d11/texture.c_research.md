# Research: sources/gaming/wine/dlls/d3d11/texture.c

Source group: `group-018608-8dd1faaf8d9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3d11/texture.c`

- **Purpose:** Implements D3D11/D3D10 COM wrappers for `Texture1D/2D/3D`, including object creation, descriptor handling, map/unmap (D3D10 path), and DXGI resource bridging to WineD3D.
- **Important symbols/config:**
  - Dual-interface vtables per texture type (`ID3D11*` + `ID3D10*`) with shared refcount/object.
  - `d3d_texture{1,2,3}d_create()` and `d3d_texture3d_init()` translate D3D descs into `wined3d_resource_desc`.
  - `d3d_device_create_dxgi_resource()` requires `IWineDXGIDevice` and creates `dxgi_resource` wrappers (`needs_surface` heuristic: single mip + single layer).
  - Validation logic exists mainly for 2D (`validate_texture2d_desc()`), plus limited 3D mip-gen constraint checks.
- **Dependencies:** `d3d11_private.h`, WineD3D texture/resource APIs, DXGI resource interfaces, D3D10/11 flag conversion helpers from `utils.c`, global `wined3d_mutex`.
- **Integration role:** Core resource bridge between high-level D3D API objects and backend WineD3D allocations, plus compatibility layer exposing D3D10 interfaces from D3D11-native objects.
- **Risks/limitations:**
  - Eviction priority methods are stubs for all texture types.
  - D3D10 `Map` ignores `map_flags` (logs `FIXME`), so behavior may diverge for flags-dependent apps.
  - Error mapping from WineD3D to HRESULT is partial (`NOTAVAILABLE/INVALIDCALL -> E_INVALIDARG` in some paths only).
  - 1D/3D creation has less explicit descriptor validation than 2D.
- **Study notes:** Track lifetime coupling carefully: COM refcount, backend `wined3d_texture` refcount, device refcount, and `wined3d_parent_ops` free callback together define destruction order.

---

## `sources/gaming/wine/dlls/d3d11/utils.c`

- **Purpose:** Central conversion/validation utility layer between D3D10/D3D11/DXGI enums and WineD3D internal types; also shared private-data store helpers.
- **Important symbols/config:**
  - Massive bidirectional format maps: `dxgi_format_from_wined3dformat()` and `wined3dformat_from_dxgi_format()`.
  - Topology and map flag conversion helpers.
  - Access policy validator: `validate_d3d11_resource_access_flags()`.
  - Resource unwrapping helpers: `wined3d_resource_from_d3d11_resource()` / `_from_d3d10_resource()`.
  - Private metadata helpers: `d3d_get_private_data()`, `d3d_set_private_data()`, `d3d_set_private_data_interface()`.
- **Dependencies:** Wine debug/log macros, WineD3D mutex/store APIs, D3D10/11/DXGI enum definitions, unsafe impl-cast helpers from resource/view modules.
- **Integration role:** Shared correctness choke-point used by resource/view creation and descriptor translation throughout `dlls/d3d11`.
- **Risks/limitations:**
  - Many `FIXME` fallbacks for unhandled flags/formats/usages; unknown values often coerce to defaults.
  - `wined3d_access_from_d3d11()` mutates local `cpu_access` in-condition (`if (cpu_access &= ...)`), intentional but easy to misread/re-break.
  - Validation rules encode policy assumptions; caller paths that skip this can create inconsistent behavior.
- **Study notes:** If debugging API mismatch, start here first; most cross-version and backend translation semantics are centralized in this file.

---

## `sources/gaming/wine/dlls/d3d11/view.c`

- **Purpose:** Implements D3D11/D3D10 view objects (DSV, RTV, SRV, UAV, and video decoder output view), including default-desc synthesis, descriptor normalization, and WineD3D view creation.
- **Important symbols/config:**
  - Per-view pipelines follow a pattern: `set_*_desc_from_resource()` -> `normalize_*_desc()` -> `wined3d_*_desc_from_d3d11()` -> `wined3d_*_view_create()`.
  - `get_resource_properties()` is a shared helper for dimension/format/mip/layer extraction.
  - Private data is per-view via `wined3d_private_store_*` and surfaced through `Get/SetPrivateData`.
  - D3D10 compatibility is provided for DSV/RTV/SRV via parallel vtables and `QueryInterface` routing.
- **Dependencies:** Texture unsafe-cast helpers from `texture.c`, resource conversion helpers from `utils.c`, WineD3D view creation APIs, device COM interfaces, mutex/private-store infra.
- **Integration role:** Binding-layer glue for pipeline-visible subresource views; converts D3D descriptor semantics into WineD3D’s view model.
- **Risks/limitations:**
  - Descriptor normalization relies heavily on `~0u` expansion; bounds mistakes can leak through until backend creation.
  - `normalize_srv_desc()` has a suspicious check using `FirstArraySlice < miplevel_count` (likely should compare to layer count) before computing array size.
  - Many unsupported combinations return `E_INVALIDARG`; app compatibility depends on complete dimension/flag coverage.
  - UAV/Buffer handling accepts only specific structured/raw paths and logs `FIXME` on extra flags.
- **Study notes:** The file is repetitive by design; compare DSV/RTV/SRV/UAV normalization side-by-side to spot subtle divergence and potential copy/paste bugs quickly.

