# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12stagingbufferpool.cpp

Source group: `group-024389-69f1f332741d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstd3d12stagingbufferpool.cpp`
- **Purpose:** Implements `GstD3D12StagingBufferPool` (`GstBufferPool` subclass) that allocates buffers backed by `GstD3D12StagingMemory`, with per-plane layout/stride/offset metadata for video frames.
- **Important symbols/config:**
  - Private state: `GstVideoInfo info`, `D3D12_PLACED_SUBRESOURCE_FOOTPRINT layout[]`, `stride[]`, `offset[]`, `total_mem_size`, `layout_count`.
  - Pool vfuncs: `get_options`, `set_config`, `alloc_buffer`.
  - `set_config()` computes copyable footprints using `GetCopyableFootprints`; handles both single `dxgi_format` and per-plane `resource_format[]` cases; aligns width/height via `D3D12_PROPERTY_LAYOUT_FORMAT_TABLE`.
  - `alloc_buffer()` allocates staging memory via `gst_d3d12_staging_allocator_alloc()` and adds `GstVideoMeta` with computed offsets/strides.
- **Dependencies:** GStreamer core/video buffer pool APIs, D3D12 device/format helpers (`gst_d3d12_device_get_format`, `D3D12GetFormatPlaneCount`), staging allocator implementation.
- **Integration role:** Bridge between negotiated video caps and CPU-visible D3D12 staging resources used for upload/download/copy paths.
- **Risks/edge cases:**
  - Uses `GST_VIDEO_MAX_PLANES` fixed arrays; correctness depends on format-plane mapping not exceeding limits.
  - Copyability relies on device format mapping; unsupported formats fail pool configuration.
  - Comment notes “d3d12 memory does not support alignment” in pool options (allocator-level alignment constraints may surprise generic pool users).
- **Study notes:** Compare logic with `gst_d3d12_get_copyable_footprints()` in utils; both implement similar footprint calculations and alignment policy.

### `gstd3d12stagingbufferpool.h`
- **Purpose:** Public type/API declaration for staging buffer pool.
- **Important symbols/config:**
  - Type/macros: `GST_TYPE_D3D12_STAGING_BUFFER_POOL`, cast/check helpers.
  - Struct contains `GstBufferPool parent`, `GstD3D12Device *device`, private pointer.
  - API: `gst_d3d12_staging_buffer_pool_get_type()`, `gst_d3d12_staging_buffer_pool_new()`.
- **Dependencies:** `gst/gst.h`, `gst/video/video.h`, D3D12 forward declarations.
- **Integration role:** Exported ABI surface for components needing a dedicated staging pool.
- **Risks:** Public struct exposes `device` pointer field (not fully opaque), so ABI discipline is important.
- **Study notes:** Since annotated “Since: 1.28”, check consumers for conditional compilation against older plugin-bad versions.

### `gstd3d12stagingmemory.cpp`
- **Purpose:** Implements custom `GstAllocator`/`GstMemory` for D3D12 staging resources in CPU-write-back heap, including fence tracking and map/unmap semantics.
- **Important symbols/config:**
  - `GstD3D12StagingMemoryPrivate`: `ID3D12Resource`, per-plane layouts, mutex, fence+value, `cpu_write_count`; `SetFence()` optionally waits on prior fence.
  - Public helpers: `gst_is_d3d12_staging_memory`, `gst_d3d12_staging_memory_sync`, `get_layout`, `set_fence`, `get_fence`.
  - Map behavior:
    - `GST_MAP_D3D12` returns raw `ID3D12Resource*` unless CPU write maps are active.
    - CPU map waits for pending GPU fence then uses `ID3D12Resource::Map/Unmap`; tracks write-map nesting count.
  - Allocator registration is lazy singleton (`_d3d12_memory_allocator`) via `gst_allocator_register`.
  - Allocation path creates committed buffer resource with `D3D12_CPU_PAGE_PROPERTY_WRITE_BACK` + `D3D12_MEMORY_POOL_L0`, optional `D3D12_HEAP_FLAG_CREATE_NOT_ZEROED`.
- **Dependencies:** D3D12 COM APIs, `Microsoft::WRL::ComPtr`, GStreamer allocator/memory APIs, internal D3D12 device helpers.
- **Integration role:** Core memory primitive used by staging pool and copy utilities to move data between GPU textures and CPU-visible buffers with explicit synchronization.
- **Risks/edge cases:**
  - `mem_share` unimplemented (`nullptr`), so subregion sharing is unsupported.
  - Fence waiting uses `SetEventOnCompletion(..., nullptr)` pattern; behavior depends on platform/runtime support for null event waits.
  - `GST_MAP_D3D12` path rejects when CPU write-mapped, preventing unsafe concurrent access but can cause surprising map failures.
- **Study notes:** Synchronization contract is central: writers should call `gst_d3d12_staging_memory_set_fence` after GPU ops, readers should sync/map accordingly.

### `gstd3d12stagingmemory.h`
- **Purpose:** Public declarations for staging memory/allocator types and API.
- **Important symbols/config:**
  - Memory type name: `GST_D3D12_STAGING_MEMORY_NAME`.
  - Opaque-ish structs: `GstD3D12StagingMemory`, `GstD3D12StagingAllocator` with reserved padding for ABI.
  - APIs for type checks, sync, layout query, fence set/get, allocator type, and allocation.
- **Dependencies:** GStreamer core/video + D3D12 forward types (`ID3D12Fence`, `D3D12_PLACED_SUBRESOURCE_FOOTPRINT`).
- **Integration role:** ABI-facing contract for staging-memory users (elements/utilities).
- **Risks:** Macros for allocator casts reference `GstD3D12Allocator` naming; verify typedef compatibility in broader headers to avoid confusion.
- **Study notes:** This header defines the interop surface needed by copy helpers in utils and by pool allocator call sites.

### `gstd3d12utils.cpp`
- **Purpose:** Utility layer for D3D12 context negotiation, buffer copy paths (GPU/staging/fallback), footprint calculation, and HRESULT diagnostics.
- **Important symbols/config:**
  - Context helpers: `gst_d3d12_handle_set_context*`, `gst_d3d12_handle_context_query`, `gst_d3d12_ensure_element_data*`, `gst_d3d12_context_new`.
  - Global `context_lock_` (`recursive_mutex`) serializes device discovery/creation.
  - Copy APIs: `gst_d3d12_buffer_copy_into`, `_full`; specialized fast paths:
    - D3D12 texture -> staging (`try_d3d12_to_staging_copy`)
    - staging -> D3D12 texture (`try_staging_to_d3d12_copy`)
    - fallback to CPU frame map/copy.
  - Fence propagation: acquires fence data, waits on source fences, submits copy, then sets fence on destination/staging memory.
  - Footprint utility: `gst_d3d12_get_copyable_footprints()` with format-aware per-plane handling and alignment.
  - Error wrapper: `_gst_d3d12_result()` logs HRESULT and triggers device-removed checks.
- **Dependencies:** GStreamer element/query/context/video-frame APIs, D3D12 device/frame/memory internals, DirectX helper types (`CD3DX12_*`), C++ STL (`vector`, mutex, atomic).
- **Integration role:** Central glue for pipeline-wide D3D12 device context propagation and safe/efficient data movement between memory domains.
- **Risks/edge cases:**
  - `gst_d3d12_ensure_element_data` uses `if (adapter_index > 0)` (not `>=0`), potentially skipping explicit adapter `0` intent.
  - Copy path assumptions: staging buffers must be single-memory buffers; mixed-memory buffers fall back.
  - `get_device_from_buffer()` returns null on first non-D3D12 memory, forcing fallback even for partially compatible buffers.
- **Study notes:** This file is high-value for understanding synchronization and cross-element device sharing behavior in D3D12 pipelines.

### `gstd3d12utils.h`
- **Purpose:** Declares public utility APIs for context handling, buffer copy/fencing, footprint queries, and result checking macro.
- **Important symbols/config:**
  - Context/device lifecycle APIs and `gst_d3d12_create_user_token`.
  - Copy/fence APIs: `gst_d3d12_buffer_copy_into(_full)`, `gst_d3d12_buffer_set_fence`.
  - Footprint API: `gst_d3d12_get_copyable_footprints`.
  - Debug macro `gst_d3d12_result` wraps `_gst_d3d12_result` with file/function/line and category when debug enabled.
- **Dependencies:** GStreamer core/video, D3D12 forward declarations/types.
- **Integration role:** External contract consumed by D3D12-capable elements and helper modules.
- **Risks:** API consumers must use valid `D3D12_COMMAND_LIST_TYPE` subset (DIRECT/COMPUTE/COPY) for `_full` copy function.
- **Study notes:** Header cleanly mirrors implementation boundaries; good index for discovering D3D12 helper surface area.

### `meson.build` (d3d12 library subdir)
- **Purpose:** Build definition for `gstd3d12` library in `gst-plugins-bad`, including source lists, dependency probes, feature gating, and GIR/pkg-config export.
- **Important symbols/config:**
  - Source/header lists include new staging components (`gstd3d12stagingbufferpool.*`, `gstd3d12stagingmemory.*`, `gstd3d12utils.*`).
  - Enabled only on Windows and when `-Dd3d12` not disabled.
  - Required deps: `d3d12`, `dxgi`, `DirectX-Headers >= 1.611`, `gstd3dshader`.
  - Additional compile checks for SDK headers (`dxgi1_6.h`, `d3d11_1.h`, `d3d11on12.h`) and `DirectXMath`; fallback dep if missing.
  - Warning suppressions tuned for MSVC/MinGW/DirectX-Headers noise.
  - Library built with `cpp_std=c++14`; installs headers; declares/overrides `gstreamer-d3d12-${api_version}` dependency.
- **Dependencies:** Meson compiler checks, Windows SDK, DirectX headers/libs, GStreamer base/video deps.
- **Integration role:** Governs whether D3D12 subsystem is compiled/packaged and how downstream components consume it.
- **Risks/edge cases:**
  - Strict dependency matrix can silently `subdir_done()` when optional, leading to missing D3D12 features unless build logs are monitored.
  - Toolchain-specific warning suppressions may hide real issues if diagnostics overlap with project code.
- **Study notes:** For portability/debugging build failures, start with this file’s feature gates and `cc.compiles/has_header` checks.

