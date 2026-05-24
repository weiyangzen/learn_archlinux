# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11memory-private.h

Source group: `group-024386-fa92b9e2b858`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstd3d11format.cpp`
- **Purpose:** Core bridge between DXGI/D3D11 format/color-space semantics and GStreamer `GstVideo*` semantics, including size math, format mapping, DXGI color-space conversion, and 3x3 color-matrix utilities.
- **Important symbols/config:**
  - Type/flags registration: `gst_d3d11_format_support_get_type()`.
  - Format helpers: `gst_d3d11_dxgi_format_get_size()`, `gst_d3d11_dxgi_format_to_gst()`, `gst_d3d11_dxgi_format_get_resource_format()`, `gst_d3d11_dxgi_format_to_string()`.
  - Color-space mapping: `gst_video_info_to_dxgi_color_space()`, `gst_video_info_apply_dxgi_color_space()`, internal `rgb_to_colorspace()/yuv_to_colorspace()`.
  - Matrix math: `gst_d3d11_color_range_adjust_matrix_unorm()`, `gst_d3d11_yuv_to_rgb_matrix_unorm()`, `gst_d3d11_rgb_to_yuv_matrix_unorm()`, `gst_d3d11_color_primaries_matrix_unorm()`, plus invert/multiply/identity helpers.
  - Uses private map `_gst_d3d11_default_format_map` from internal headers.
- **Dependencies:** GLib/GObject/GStreamer video API, DXGI/D3D11 enums/types, internal d3d11 private tables/macros.
- **Integration role:** Foundational conversion/matrix logic consumed by allocators, converters, shader paths, and any element that must map caps/video info to D3D11 resources and sampling/rendering views.
- **Risks/edge cases:**
  - Many mappings collapse unsupported/unknown cases to defaults; lossy mapping is intentional but can hide metadata mismatch.
  - Several string labels in flag registration have typos (e.g., “BLANDABLE”, “gether/comparision”); mostly introspection/debug quality risk.
  - Multiple min/max assignments in range/matrix functions appear suspicious (e.g., repeated index writes and offset index reuse), worth validating against expected YUV chroma limits.
  - `det == 0` exact float compare in matrix inversion can be numerically brittle.
- **Study notes:** Cross-check all color-space/matrix outputs with known BT.601/709/2020 test vectors and HDR/HLG fixtures; verify chroma-site handling for 4:2:0 vs 4:2:2.

## `gstd3d11format.h`
- **Purpose:** Public API surface for D3D11 format abstraction and DXGI↔GStreamer conversion helpers.
- **Important symbols/config:**
  - `struct _GstD3D11Format` holds `dxgi_format`, per-plane `resource_format`, support flags.
  - Public functions for size/mapping/color-space conversion declared here.
- **Dependencies:** `gst/video`, d3d11 forward headers, DXGI types.
- **Integration role:** Contract used by device/memory/converter code to query format capability and translate metadata.
- **Risks:** Header marks some fields “unused” (`uav_format`, `format_support2`), so downstream assumptions about those may drift.
- **Study notes:** Follow call graph from `gst_d3d11_device_get_format()` to see how this struct is populated per adapter/driver.

## `gstd3d11memory-private.h`
- **Purpose:** Internal allocation parameter payload shared by allocator/pool internals.
- **Important symbols/config:** `_GstD3D11AllocationParams` includes original/aligned `GstVideoInfo`, chosen `GstD3D11Format`, bind/misc flags, array/MSAA settings.
- **Dependencies:** `gstd3d11format.h`, `gstd3d11memory.h`, GStreamer video types.
- **Integration role:** Encapsulates per-allocation texture creation parameters and alignment adjustments.
- **Risks:** Internal-only struct; ABI-safe externally, but internal field changes must stay synchronized with copy/compare logic in `.cpp`.
- **Study notes:** Check who mutates `aligned_info` and whether all alloc paths respect it.

## `gstd3d11memory.cpp`
- **Purpose:** Implements D3D11 memory objects, mapping/unmapping, view creation, allocator, wrapped allocations, and pool allocator lifecycle.
- **Important symbols/config:**
  - GTypes: allocation flags, transfer flags, native type enums.
  - `GstD3D11MemoryPrivate`: texture/buffer handles, keyed mutex, staging resource, map state, SRV/RTV/video views, token map, NT shared handle.
  - CPU/GPU map flow: `gst_d3d11_memory_map_full()` / `gst_d3d11_memory_unmap_full()`.
  - Transfer flags: `GST_D3D11_MEMORY_TRANSFER_NEED_UPLOAD/DOWNLOAD`.
  - Lazy per-plane views: SRV/RTV and video decoder/processor views with bind-flag gating.
  - Allocators: `GstD3D11Allocator`, `GstD3D11PoolAllocator`.
- **Dependencies:** D3D11/DXGI COM interfaces, device helper APIs, format helpers (`gst_d3d11_dxgi_format_get_size/resource_format`), GLib/GStreamer allocator and miniobject semantics.
- **Integration role:** Central memory backend for D3D11-capable elements and buffer pools; provides interop handles/views used by converters/decoders/processors.
- **Risks/edge cases:**
  - `mem_share` is TODO (`NULL`) so sub-buffer sharing is unsupported.
  - Keyed mutex acquire uses `INFINITE`; potential hard stall under sync bugs.
  - Staging-only assumptions for CPU access and buffer allocation can limit compatibility.
  - `gst_d3d11_allocation_params_compare()` is pointer-identity only (no deep compare).
  - In `gst_d3d11_memory_copy()`, transfer flag is set on source `mem` (not copy), worth re-checking intent.
- **Study notes:** Validate map/unmap flag transitions under concurrent CPU/GPU access; inspect pool flushing/outstanding sequencing for shutdown races.

## `gstd3d11memory.h`
- **Purpose:** Public declarations for D3D11 memory types, allocators, pool allocator, flags, and helper APIs.
- **Important symbols/config:**
  - Memory/caps constants: `GST_D3D11_MEMORY_NAME`, `GST_CAPS_FEATURE_MEMORY_D3D11_MEMORY`, `GST_MAP_D3D11`.
  - Public enums and opaque structs for allocation/memory/allocators.
  - APIs for descriptor/view/native handle/token access and pool acquisition.
- **Dependencies:** GStreamer core/video, d3d11 format types, D3D11 interfaces.
- **Integration role:** Main external contract for plugin elements and downstream users integrating D3D11-backed buffers.
- **Risks:** API consumers must respect map mode and ownership rules (e.g., returned COM pointers are non-owning unless documented otherwise).
- **Study notes:** Pair each public getter with corresponding lazy-init path in `.cpp` to understand side effects (view creation, sync behavior).

## `gstd3d11shadercache.cpp`
- **Purpose:** Process-local compiled shader blob cache (pixel/vertex/compute) keyed by caller-provided token.
- **Important symbols/config:**
  - Global caches: `ps_blob_`, `vs_blob_`, `cs_blob_`, guarded by `cache_lock_`.
  - APIs: `gst_d3d11_shader_cache_get_*_shader_blob()`.
  - Compile targets: `ps_4_0`, `vs_4_0`, `cs_5_0`.
- **Dependencies:** `gst_d3d11_compile()` compiler wrapper, D3D blob COM lifetime management.
- **Integration role:** Avoids repeated shader compilation in converter/effects pipelines by stable token reuse.
- **Risks:** No eviction policy; unbounded cache growth if tokens are not reused. Token collisions return wrong shader silently.
- **Study notes:** Trace token generation strategy in callers; ensure token includes macro/entry-point/source identity.

## `gstd3d11shadercache.h`
- **Purpose:** Public/internal declarations for shader blob cache getters.
- **Important symbols/config:** Function signatures expose token-based lookup and optional preprocessor defines.
- **Dependencies:** GStreamer types + d3d11 forward declarations.
- **Integration role:** Thin interface layer used by shader-consuming modules.
- **Risks:** Contract relies on caller correctness for unique token design.
- **Study notes:** Document token composition convention near call sites to prevent accidental collisions.

## `gstd3d11utils.cpp`
- **Purpose:** Utility layer for D3D11 context negotiation in GStreamer graphs, HRESULT diagnostics, adapter LUID conversion, and user token generation.
- **Important symbols/config:**
  - Context helpers: `gst_d3d11_handle_set_context*`, `gst_d3d11_handle_context_query()`, `gst_d3d11_ensure_element_data*()`, `gst_d3d11_context_new()`.
  - Query flow: downstream then upstream context query, then `NEED_CONTEXT` message fallback.
  - Result helper: `_gst_d3d11_result()` (logs + optional D3D11/DXGI debug-layer dumps + device-removed check).
  - Token helper: `gst_d3d11_create_user_token()` using atomic counter.
- **Dependencies:** GStreamer context/query/message APIs, device APIs, Windows types (`LUID`, `LARGE_INTEGER`), optional debug headers.
- **Integration role:** Shared glue used by elements to discover or create a consistent `GstD3D11Device` and report D3D call failures uniformly.
- **Risks/edge cases:** Global recursive mutex serializes context negotiation; avoids races but may constrain parallel init.
- **Study notes:** Verify adapter index semantics (`adapter > 0` path means adapter 0 is treated as default) against expected behavior.

## `gstd3d11utils.h`
- **Purpose:** Public declarations/macros for context handling, device setup helpers, token creation, and HRESULT checking.
- **Important symbols/config:** `gst_d3d11_result` macro wraps `_gst_d3d11_result` with file/function/line and category.
- **Dependencies:** GStreamer + d3d11 forward declarations.
- **Integration role:** Shared API used across d3d11 library sources for consistent error/context handling.
- **Risks:** Macro depends on `GST_CAT_DEFAULT` availability in translation units for rich logging.
- **Study notes:** Confirm all call sites use `gst_d3d11_result()` rather than raw HRESULT checks for uniform diagnostics.

## `meson.build` (d3d11 subdir)
- **Purpose:** Build orchestration for `gstd3d11` library: platform gating, dependency checks, feature probes, compiler flags, GIR/pkg-config generation, install rules.
- **Important symbols/config:**
  - Source/header lists include format/memory/shadercache/utils modules.
  - Hard gates: Windows host, `d3d11` option, `d3d11`/`dxgi` libs, SDK headers.
  - Optional gates: WinRT path, DirectXMath fallback, debug-layer header probes.
  - Defines: `GST_D3D11_WINAPI_ONLY_APP`, `GST_D3D11_WINAPI_APP`, optional `HAVE_*`.
- **Dependencies:** `d3d11`, `dxgi`, optional `d3dcompiler`, `runtimeobject`, DirectXMath, core GStreamer deps, `gstd3dshader_dep`.
- **Integration role:** Controls when D3D11 stack is compiled and which capabilities are enabled at compile time.
- **Risks:**
  - Potential variable typo: uses `d3d11_option.enabled()` while earlier variable is `d3d11_opt`; may break explicit-enable error path.
  - Feature matrix is complex; subtle env/toolchain differences can silently `subdir_done()`.
- **Study notes:** For reproducible CI, log probe outcomes (desktop/app/debug/directxmath) and validate intended codepaths per toolchain.

