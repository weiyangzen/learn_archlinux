# Research: sources/gaming/wine/dlls/d3d11/device.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/d3d11/device.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d11/device.c/chunk-62dd5a960864-00001-of-00002_research.md` |
| 2 | 262144-318253 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d11/device.c/chunk-62dd5a960864-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-62dd5a960864-00001-of-00002`

### Chunk Notes: `sources/gaming/wine/dlls/d3d11/device.c` (bytes 0–262144, partial)

#### Purpose
Implements a large part of Wine’s D3D11/D3D10 device stack: COM interface vtables, state/object lifetime, context operations, capability queries, and translation of API calls into `wined3d_*` backend calls.

#### Important Symbols / Configuration
- `d3d_array_reserve()`: shared dynamic-array growth helper used for state/device tracking arrays.
- `d3d_device_context_state_*`: `ID3DDeviceContextState` implementation, including per-device `wined3d_state` entries and swap logic.
- `d3d11_command_list_*`: deferred command list wrapper over `wined3d_command_list`.
- `d3d11_device_context_*`: core `ID3D11DeviceContext4` methods; extensive set/get wrappers for shaders/resources/samplers/RTVs/UAVs, draw/dispatch, map/unmap, copy/update, clear, command list execution.
- Vtables:
  - `d3d11_device_context_vtbl`
  - `d3d11_video_context_vtbl`
  - `d3d11_multithread_vtbl`
  - `d3d11_user_defined_annotation_vtbl`
  - `d3d11_device_vtbl`
- `d3d11_device_CheckFormatSupport()` / `CheckFeatureSupport()`: key capability mapping layer; includes multiple “fake”/partial responses via `FIXME`.
- D3D10 compatibility path (`d3d10_device_*`) mirrors many D3D11 immediate-context operations via same `wined3d` backend.
- `d3d_device_inner_QueryInterface()`: controls exposed interface set (D3D11, optional D3D10, video, dxgi parent).

#### Dependencies
- Internal header: `d3d11_private.h`.
- Heavy dependency on Wine backend APIs (`wined3d_device_context_*`, `wined3d_state_*`, `wined3d_*_get_parent`, capability queries, mutex lock/unlock).
- COM/DXGI interop for private data and interface exposure (`IDXGIDevice`, `IUnknown` aggregation pattern).

#### Integration Role
This file is the primary bridge layer from public Direct3D 11/10 COM calls to Wine’s graphics core (`wined3d`). It centralizes:
- API surface compatibility (including interface versioning up to `ID3D11Device5`/`ID3D11DeviceContext4`).
- Resource/state conversion between D3D types and backend types.
- Lifetime/refcount/state ownership rules across device, contexts, and context-state objects.

#### Risks / Gaps
- Many methods are explicit stubs (`E_NOTIMPL`/`FIXME`), especially tiled resources, fences, advanced context/device v2+ features, and most video processor/crypto/auth channel operations.
- Capability reporting includes intentionally faked values (threading/options/architecture). Good for app compatibility, but can mislead feature-dependent code paths.
- Refcount + private-refcount split for context state is subtle and easy to regress.
- Concurrency relies on correct `wined3d_mutex_lock()` usage across many getters/setters.
- Partial chunk ends mid-function (`d3d10_device_OMGetRenderTargets`), so remaining cleanup/continuations are not visible here.

#### Study Notes
- Read by clusters:
  1. Context-state and command-list lifetimes.
  2. D3D11 context set/get wrappers.
  3. Device creation/capability functions.
  4. D3D10 forwarding/compat layer.
- Track `FIXME` locations first; they define current functional boundaries.
- For behavior debugging, follow call path: `ID3D11*` method -> `unsafe_impl_from_*` cast -> `wined3d_device_context_*` backend call.

### Chunk 2: `chunk-62dd5a960864-00002-of-00002`

## `sources/gaming/wine/dlls/d3d11/device.c` (CHUNK `chunk-62dd5a960864-00002-of-00002`)

### Purpose
This chunk implements the back half of Wine’s D3D device bridge layer:
- D3D10.1 device getters/setters/resource-creation methods.
- ID3D10Multithread interface hooks.
- ID3D11VideoDevice1 interface hooks.
- DXGI device-parent glue into `wined3d`.
- Device initialization (`d3d_device_init`) and state-cache comparators.

### Important symbols and configuration
- D3D10 state/query paths:
  - `d3d10_device_OMGetBlendState`, `...OMGetDepthStencilState`, `...SOGetTargets`, `...RSGet*`.
  - `d3d10_device_Create*` family for buffers/textures/views/shaders/states/queries.
  - `d3d10_device1_vtbl` wires full ID3D10Device1 surface.
- Threading interface:
  - `d3d10_multithread_Enter/Leave` directly map to `wined3d_mutex_lock/unlock`.
  - `Set/GetMultithreadProtected` are stubs returning `TRUE`.
- Video interface:
  - `d3d11_video_device1_vtbl` is present, but most methods are `E_NOTIMPL`.
  - Implemented/partially implemented: `CreateVideoDecoder`, `CreateVideoDecoderOutputView`, decoder profile count/profile fetch.
- DXGI parent integration:
  - `dxgi_device_parent_register_swapchain_texture()` maps `wined3d_texture` -> D3D11 texture desc, handles `WINED3D_TEXTURE_CREATE_GET_DC` via `D3D11_RESOURCE_MISC_GDI_COMPATIBLE`.
- Initialization and caches:
  - `d3d_device_init()` sets all vtables, aggregation pointer (`outer_unk`), immediate context, and RB-tree caches.
  - Comparators: `d3d_*_state_compare()` use `memcmp` over full desc structs.
- Key constants/struct assumptions:
  - `WINED3D_MAX_VIEWPORTS`, `D3D10_SIMULTANEOUS_RENDER_TARGET_COUNT`.
  - Direct enum/struct casts between D3D10 and D3D11 (`(D3D11_* )` casts, memcpy-based field transfer).

### Dependencies
- Heavy reliance on `wined3d` APIs (`wined3d_device_context_get_*`, `wined3d_device_get_*`, resource/format helpers).
- Delegation to D3D11-side implementations (`d3d11_device_*`, `d3d11_device_context_*`).
- Object creation helpers (`d3d_buffer_create`, `d3d_texture*`, `d3d_*_state_create`, shader/view/query creators).
- COM identity/lifetime via `QueryInterface`, `AddRef`, `Release`, and `outer_unk` aggregation.

### Integration role
This chunk is the compatibility seam that lets D3D10.1 clients operate on a D3D11/WineD3D-backed core, while also exposing optional interfaces (multithread, video, DXGI parent). It centralizes type translation, COM surface exposure, and resource/state object construction.

### Risks and gaps
- Large `E_NOTIMPL` surface (counters, shared resources, text filter size, many video/crypto APIs) can break feature-dependent apps.
- `GetDeviceRemovedReason()` always returns `S_OK`; may hide real device-loss semantics.
- Struct-wide `memcmp` comparators can be padding-sensitive if descriptors are not fully normalized.
- Multiple direct D3D10<->D3D11 casts rely on layout compatibility; fragile if assumptions diverge.
- Some methods log `FIXME` but still return permissive values (`TRUE`), which may mislead callers about real behavior.

### Study notes
- Trace creation path from `d3d10_device_Create*` into helper constructors to understand validation and backend object ownership.
- Review first chunk for complementary setter/draw paths to complete device behavior map.
- Verify lock/lifetime patterns around `wined3d_mutex_*` and COM refcounts, especially in getter paths and swapchain texture registration.
- If auditing correctness, prioritize unimplemented APIs and descriptor-translation edge cases (SO stride rules, DSV desc packing, blend-desc expansion).
