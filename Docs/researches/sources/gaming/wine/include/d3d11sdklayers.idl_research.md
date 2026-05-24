# Research: sources/gaming/wine/include/d3d11sdklayers.idl

Source group: `group-019919-33a6aef09967`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/d3d11.idl`
- **Purpose:** Primary D3D11 IDL contract for Wine: core enums/constants, resource/view/state descriptors, COM interfaces (`ID3D11Device`, `ID3D11DeviceContext`, resource/view/state objects), video decode/process APIs, and public creation entry points.
- **Important symbols/configuration:**
  - Large constants surface (`D3D11_*`) defining limits/defaults/capabilities.
  - Descriptor families: buffer/texture/view/blend/depth/rasterizer/sampler/query structs.
  - Core interfaces: `ID3D11Device`, `ID3D11DeviceContext`, plus video interfaces (`ID3D11VideoDevice`, `ID3D11VideoContext`, etc.).
  - C++ helper wrappers via `cpp_quote` (`CD3D11_*`) and filter encode/decode macros.
  - Export/API typedefs: `PFN_D3D11_CREATE_DEVICE`, `D3D11CreateDevice`, `D3D11CreateDeviceAndSwapChain`.
- **Dependencies:** Imports `oaidl.idl`, `ocidl.idl`, `dxgi.idl`, `d3dcommon.idl`; C++ quoted includes pull D3D10/11 layer headers.
- **Integration role:** Foundational ABI layer that later files (`d3d11_1+`) extend; used by widl-generated headers/proxies and Wine’s D3D11 runtime implementation.
- **Risks:**
  - Very large ABI surface; signature/order/type drift breaks compatibility.
  - Several helper constructors marked `/* FIXME: implement */` indicate partial helper coverage.
  - Typo-sensitive identifiers (e.g., `D3D11_AUTHENTICATED_QUERY_ACESSIBILITY_OUTPUT` vs `...ACCESSIBILITY...`) can create confusion if mirrored inconsistently.
- **Study notes:** Treat this as canonical baseline; when researching behavior, map every `Create*`/`Set*`/`Get*` interface call to its descriptor/enum pair and versioned extensions in later IDLs.

## `sources/gaming/wine/include/d3d11_1.idl`
- **Purpose:** D3D11.1 incremental API extension over `d3d11.idl`, mainly context-state features, logic-op blending, rasterizer v1, and expanded video/crypto capabilities.
- **Important symbols/configuration:**
  - New enums: `D3D11_LOGIC_OP`, `D3D11_COPY_FLAGS`, decoder/processor behavior enums.
  - New desc structs: `D3D11_BLEND_DESC1`, `D3D11_RASTERIZER_DESC1`, decoder buffer/session structs.
  - Interfaces: `ID3D11DeviceContext1`, `ID3D11Device1`, `ID3D11VideoContext1`, `ID3D11VideoDevice1`, `ID3D11BlendState1`, `ID3D11RasterizerState1`, `ID3DUserDefinedAnnotation`.
- **Dependencies:** Imports `dxgi1_2.idl`, `d3d11.idl`, `d3dcommon.idl`.
- **Integration role:** Adds opt-in 11.1 functionality while preserving base COM inheritance; consumers query upgraded interfaces from base device/context.
- **Risks:**
  - Constant-buffer range APIs (`*SetConstantBuffers1`) add offset/count semantics that are easy to mis-handle.
  - Video path introduces more state dimensions (color space, mirror, downsampling), increasing validation complexity.
- **Study notes:** Track inheritance chain (`ID3D11DeviceContext -> ...1`) and note which methods are functional supersets vs entirely new features.

## `sources/gaming/wine/include/d3d11_2.idl`
- **Purpose:** D3D11.2 tiling/tiled-resource era additions.
- **Important symbols/configuration:**
  - Tile constants/flags (`D3D11_PACKED_TILE`, mapping/range/copy flags).
  - Tiling structs (`D3D11_TILED_RESOURCE_COORDINATE`, `D3D11_TILE_REGION_SIZE`, `D3D11_SUBRESOURCE_TILING`, etc.).
  - Interfaces: `ID3D11DeviceContext2` (tile mapping/copy/update, barriers, annotation methods) and `ID3D11Device2` (resource tiling query, multisample check v1).
- **Dependencies:** Imports `dxgi1_3.idl`, `d3d11_1.idl`.
- **Integration role:** Extends device/context for sparse/tiled resource management without replacing prior API levels.
- **Risks:**
  - Tile APIs combine multiple parallel arrays (`range_flags`, offsets, counts); mismatch bugs are likely.
  - Barrier semantics (`TiledResourceBarrier`) depend on strict ordering expectations.
- **Study notes:** Build a parameter map per tile API call; many failures come from range-count/region-count coupling, not individual values.

## `sources/gaming/wine/include/d3d11_3.idl`
- **Purpose:** D3D11.3 feature expansion (plane-slice views, context typing, fences/synchronization, texture layout, conservative rasterization).
- **Important symbols/configuration:**
  - Enums: `D3D11_CONTEXT_TYPE`, `D3D11_TEXTURE_LAYOUT`, `D3D11_FENCE_FLAG`, conservative rasterization mode.
  - New descriptors with plane slices/layout: `D3D11_*_DESC1` variants and `D3D11_QUERY_DESC1`.
  - Interfaces: `ID3D11Device3`, `ID3D11DeviceContext3/4`, `ID3D11Fence`, and v1 resource/view/query interfaces (`ID3D11Texture2D1`, `ID3D11ShaderResourceView1`, etc.).
- **Dependencies:** Imports `d3d11_2.idl` and `dxgi1_3.idl`.
- **Integration role:** Bridges toward modern synchronization/resource model while preserving COM layering.
- **Risks:**
  - Fence flags/handle sharing introduce cross-process/device sync hazards.
  - Plane-slice descriptors are format-dependent; misuse can produce subtle rendering/copy errors.
- **Study notes:** Separate “descriptor shape changes” (plane slices/layout) from “execution/sync changes” (fence/signal/wait) when auditing implementation.

## `sources/gaming/wine/include/d3d11_4.idl`
- **Purpose:** D3D11.4/11.5-era add-ons: device-removed event registration, fence creation/open APIs, multithread helper interface, and HDR metadata controls for video context.
- **Important symbols/configuration:**
  - `D3D11_FEATURE_DATA_D3D11_OPTIONS4`.
  - `ID3D11Device4`/`ID3D11Device5` for removal notifications and fence interop.
  - `ID3D11Multithread` lock/protection controls.
  - `ID3D11VideoContext2` HDR metadata set/get for output and per-stream.
- **Dependencies:** Imports `dxgi1_5.idl`, `d3d11_3.idl`.
- **Integration role:** Thin versioned layer atop 11.3 focusing on reliability/sync and HDR video pipeline metadata.
- **Risks:**
  - Event/cookie lifecycle must be exact (`RegisterDeviceRemovedEvent`/`UnregisterDeviceRemoved`).
  - HDR metadata size/type mismatch can cause silent bad video output paths.
- **Study notes:** Treat this file as targeted extensions, not a broad surface increase; most complexity comes from interop correctness.

## `sources/gaming/wine/include/d3d11on12.idl`
- **Purpose:** D3D11-on-D3D12 interop contract.
- **Important symbols/configuration:**
  - `D3D11_RESOURCE_FLAGS` for wrapped resource behavior.
  - Interfaces `ID3D11On12Device`, `...Device1`, `...Device2` for wrap/unwrap/acquire/release and D3D12 device/resource retrieval.
  - Factory entry `D3D11On12CreateDevice` and function-pointer typedef.
- **Dependencies:** Imports `d3d11.idl` and `d3d12.idl`.
- **Integration role:** Adapter layer enabling D3D11 API usage over D3D12 objects/queues with explicit state transition ownership.
- **Risks:**
  - Incorrect acquire/release or unwrap/return ordering can desynchronize ownership/state between APIs.
  - Sync arrays in `ReturnUnderlyingResource` (`signal_values`, `fences`) are easy to misalign.
- **Study notes:** Model this as ownership protocol API; correctness depends more on sequencing than on individual struct values.

## `sources/gaming/wine/include/d3d11sdklayers.idl`
- **Purpose:** Debug-layer API and diagnostics taxonomy for D3D11.
- **Important symbols/configuration:**
  - Debug feature flags (`D3D11_DEBUG_FEATURE_*`), `DXGI_DEBUG_D3D11` GUID.
  - Massive `D3D11_MESSAGE_ID` enum spanning D3D10, D3D10L9, D3D11, D3D11.1 diagnostics.
  - Message/filter structs (`D3D11_MESSAGE`, `D3D11_INFO_QUEUE_FILTER*`).
  - Interfaces: `ID3D11Debug`, `ID3D11SwitchToRef`, `ID3D11InfoQueue`.
- **Dependencies:** Imports `d3d11.idl` and OLE IDLs.
- **Integration role:** Provides runtime validation/reporting hooks used by tooling and debug builds; not render-path logic itself.
- **Risks:**
  - Enum completeness/order is compatibility-critical for tooling and message filtering behavior.
  - Filter APIs require caller-managed memory sizing (`GetMessage`, `Get*Filter` with size params), common source of misuse.
- **Study notes:** Use this as the reference map for runtime warnings/errors while auditing behavior in the core/runtime IDLs.

