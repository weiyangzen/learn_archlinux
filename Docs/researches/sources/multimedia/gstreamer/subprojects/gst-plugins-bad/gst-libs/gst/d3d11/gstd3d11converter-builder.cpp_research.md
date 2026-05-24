# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11converter-builder.cpp

Source group: `group-024385-2652b57918ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/d3d11-prelude.h`
- **Purpose:** Defines `GST_D3D11_API` export/import visibility macro for the D3D11 library.
- **Important symbols/config:** `BUILDING_GST_D3D11` controls `GST_API_EXPORT` vs `GST_API_IMPORT`.
- **Dependencies:** `gst/gst.h` for core GStreamer API visibility macros.
- **Integration role:** Included by public headers to keep ABI symbol visibility consistent across shared-library builds.
- **Risks:** Mis-set build define (`BUILDING_GST_D3D11`) can cause unresolved symbols or duplicate exports.
- **Study notes:** This is a standard ABI prelude pattern; check generated `config.h` and build system defines when debugging linkage issues.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11-private.h`
- **Purpose:** Internal D3D11 core definitions: format tiers/caps strings, default video-format↔DXGI mappings, color-matrix helpers, and C++ lock guards.
- **Important symbols/config:**  
  `GST_D3D11_TIER_*_FORMATS`, `_gst_d3d11_default_format_map`, `GST_D3D11_CLEAR_COM`, `GstD3D11ColorMatrix` APIs, RAII guards (`GstD3D11DeviceLockGuard`, `GstD3D11CSLockGuard`, `GstD3D11SRWLockGuard`), `GST_D3D11_CALL_ONCE_*`.
- **Dependencies:** D3D11/DXGI headers, GStreamer video APIs, `gstd3d11format.h`, `gstd3d11device.h`.
- **Integration role:** Central internal contract reused by device setup, converter logic, and resource lifecycle handling.
- **Risks:** Hardcoded format map may drift from hardware/runtime capability behavior; COM macro requires strict ownership discipline.
- **Study notes:** Start here to understand supported formats and threading primitives before reading converter/device implementations.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11.h`
- **Purpose:** Public umbrella header for the D3D11 Gst library.
- **Important symbols/config:** Emits compile-time unstable-API warning unless `GST_USE_UNSTABLE_API` is defined.
- **Dependencies:** Pulls in config, forward decls, bufferpool, compile, converter, device, format, memory, utils.
- **Integration role:** Single include for downstream users; enforces “unstable API” contract.
- **Risks:** Consumers may ignore instability warning and tie to internals that can change.
- **Study notes:** Use this include for app/plugin code; avoid cherry-picking internal headers unless required.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11_fwd.h`
- **Purpose:** Forward declarations and base D3D11 includes for type references without full definitions.
- **Important symbols/config:** Forward-declared structs for device, memory, allocators, pools, converter, fence, and `GstD3D11Format`.
- **Dependencies:** `gstd3d11config.h`, `d3d11-prelude.h`, `d3d11.h`, `dxgi.h`, optional `initguid.h`.
- **Integration role:** Reduces header coupling and compile cost across public/private headers.
- **Risks:** `INITGUID`/GUID include ordering can be fragile in Windows builds.
- **Study notes:** Include this in headers that need pointer types only.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11bufferpool.cpp`
- **Purpose:** Implements `GstD3D11BufferPool` for allocating `GstD3D11Memory` buffers.
- **Important symbols/config:** `set_config`, `alloc_buffer`, `start/stop`, `gst_d3d11_buffer_pool_fill_buffer`, config helpers for `"d3d11-allocation-params"`.
- **Dependencies:** D3D11 memory/allocator/device utils, GStreamer buffer-pool and video-meta APIs.
- **Integration role:** Core allocator path used by converter/helper and likely upstream elements producing/consuming GPU buffers.
- **Risks:**  
  Allocation stride/plane assumptions are format-sensitive; mismatched caps/allocation params can fail late.  
  Activating/deactivating per-plane allocators across state changes can expose lifecycle edge cases.
- **Study notes:** Follow `set_config` first; it computes D3D descriptors, stride/offset tables, and final pool buffer size.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11bufferpool.h`
- **Purpose:** Public API/type declaration for `GstD3D11BufferPool`.
- **Important symbols/config:** GObject type macros, `gst_d3d11_buffer_pool_new`, config get/set helpers for `GstD3D11AllocationParams`.
- **Dependencies:** `gst/video`, forward D3D11 types.
- **Integration role:** Entry point for creating GPU buffer pools and attaching allocation params to pool config.
- **Risks:** Public struct contains `device` pointer; misuse outside API contract can break internals.
- **Study notes:** Use provided config helpers rather than setting structure fields manually.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11compile.cpp`
- **Purpose:** HLSL compile wrappers and convenience shader creation helpers.
- **Important symbols/config:** `gst_d3d11_compile_init`, `gst_d3d11_compile`, `gst_d3d11_create_pixel_shader_simple`, `gst_d3d11_create_vertex_shader_simple`.
- **Dependencies:** `gst/d3dshader` backend loader/compiler, `GstD3D11Device`, WRL `ComPtr`.
- **Integration role:** Used when runtime source compilation is needed (as opposed to precompiled shader blobs).
- **Risks:** Runtime compilation cost and failure surface; shader model target chosen only from feature level, so wrong source expectations fail at runtime.
- **Study notes:** Error blobs are logged with full source, useful for diagnosing HLSL issues quickly.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11compile.h`
- **Purpose:** Public declarations for D3D11 compile/shader-creation helpers.
- **Important symbols/config:** Exposes raw D3D compiler signature plus simplified pixel/vertex shader helpers.
- **Dependencies:** `d3dcompiler.h`, `gstd3d11_fwd.h`.
- **Integration role:** API boundary for components needing dynamic HLSL compilation.
- **Risks:** Public API exposes low-level HRESULT/COM pointers; callers must manage COM ownership correctly.
- **Study notes:** Prefer simple helpers unless custom macros/includes/targets are needed.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11config.h.meson`
- **Purpose:** Meson template for generated config header.
- **Important symbols/config:** `GST_D3D11_WINAPI_ONLY_APP`, `GST_D3D11_WINAPI_APP`.
- **Dependencies:** Meson `#mesondefine` substitution and `gst/gst.h`.
- **Integration role:** Controls WinAPI availability paths (notably debug-interface loading variants).
- **Risks:** Incorrect Meson options can disable needed runtime code paths (e.g., DXGI debug loading strategy).
- **Study notes:** Inspect generated header in build dir when behavior differs between app/container/UWP-style environments.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11converter-builder.cpp`
- **Purpose:** Builds converter shaders from precompiled d3dshader blobs.
- **Important symbols/config:** `gst_d3d11_get_converter_pixel_shader`, `gst_d3d11_get_converter_vertex_shader`, `CONVERT_TYPE` mapping.
- **Dependencies:** `gstd3d11device-private.h` shader cache/token APIs, `gst/d3dshader` blob getters.
- **Integration role:** Shader backend bootstrap for `GstD3D11Converter`.
- **Risks:** Blob lookup failure or shader creation failure aborts converter setup; feature-level split is coarse (`SM 5.0` vs `4.0`).
- **Study notes:** Token-based `device_get_vertex_shader` indicates cross-instance shader/layout caching.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11converter-builder.h`
- **Purpose:** Internal C++ declarations for converter shader construction.
- **Important symbols/config:** `CONVERT_TYPE`, `PixelShader` struct (`shader`, `num_rtv`), `PixelShaderList`.
- **Dependencies:** WRL `ComPtr`, STL containers, D3D11/GStreamer types.
- **Integration role:** Shared typed interface between converter core and builder implementation.
- **Risks:** C++ STL/ABI boundary assumptions (internal-only usage mitigates this).
- **Study notes:** `num_rtv` is critical for multi-pass/multi-render-target output handling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11converter-helper.cpp`
- **Purpose:** Pre/post-processing helper around main converter path; handles compute-shader fallback chain and CPU fallback.
- **Important symbols/config:**  
  `GstD3D11ConverterHelper` state, `preproc`, `postproc`, `upload`, `copy_buffer`, UAV/SRV allocation, CS dispatch sizing (`tg_x/tg_y`, `x_unit/y_unit`).
- **Dependencies:** Device/memory/bufferpool/shadercache/video-converter APIs.
- **Integration role:** Normalizes unsupported packed/non-native formats into shader-friendly buffers and converts back after rendering.
- **Risks:**  
  Repeated map/unmap and copy paths are error-prone under allocation/mismatch failures.  
  CS path depends on typed UAV store support; fallback behavior changes performance significantly.
- **Study notes:** Understand the decision tree: native D3D11+bind flags -> CS path -> software converter -> copy-through path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11converter-helper.h`
- **Purpose:** Opaque helper API for converter preprocessing/postprocessing.
- **Important symbols/config:** create/free/update-size + `preproc`/`postproc`.
- **Dependencies:** Gst video types, D3D11 forward decls.
- **Integration role:** Keeps large fallback/interop logic out of main converter file.
- **Risks:** Opaque lifetime must be paired correctly; size changes must call update helper to avoid stale buffers.
- **Study notes:** Treat helper as mutable stateful object tied to device and format pair.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11converter-private.h`
- **Purpose:** Private API exposing transform-application utility beyond public converter header.
- **Important symbols/config:** `gst_d3d11_converter_apply_transform(...)` with orientation + 3D transform parameters.
- **Dependencies:** converter type, video orientation enum.
- **Integration role:** Internal callers can apply computed/custom transform matrices without exposing full API publicly.
- **Risks:** Private API drift if used across modules without strict version sync.
- **Study notes:** Complements public `set_transform_matrix`; this one builds matrix from semantic params.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11converter.cpp`
- **Purpose:** Main D3D11 video conversion engine, supporting shader and video-processor backends with preprocessing/postprocessing, color transforms, gamma/primaries, HDR metadata, crop/scale/orientation, and blending.
- **Important symbols/config:**  
  `GstD3D11ConverterPrivate`, backend enums/types, property set (`src/dest rect`, alpha, blend, border, HDR strings, video-direction), conversion setup (`gst_d3d11_converter_new`), execution (`convert_buffer[_unlocked]`), matrix/LUT setup, processor-vs-shader path selection.
- **Dependencies:** Device private cache APIs, helper/builder modules, D3D shader blobs, DirectXMath, GStreamer video colorimetry APIs.
- **Integration role:** Central runtime conversion component used by higher-level D3D11 elements.
- **Risks:**  
  Very high complexity and many path branches (processor/shader/compute/software fallback).  
  Property-driven mutable state requires careful locking; wrong lock usage can race conversion updates.  
  HDR metadata update block appears to use source strings for destination metadata as well, which looks like a likely bug-risk area.
- **Study notes:** Read in this order: constructor backend selection -> `convert_buffer_internal` routing -> shader path (`convert_internal`) -> processor path (`do_processor_blt`) -> property update helpers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11converter.h`
- **Purpose:** Public API for converter creation, conversion calls, backend/filter/alpha configuration keys, and transform matrix setter.
- **Important symbols/config:**  
  `GstD3D11ConverterBackend`, option keys (`...backend`, `...gamma-mode`, `...primaries-mode`, `...sampler-filter`, alpha mode keys), convert APIs.
- **Dependencies:** GstObject/GstVideo + D3D11 forward types.
- **Integration role:** User-facing contract for configuring conversion behavior from pipeline elements/apps.
- **Risks:** Misconfigured config structure silently reduces capability (backend fallback differences).
- **Study notes:** Config keys map directly to constructor parsing in `gstd3d11converter.cpp`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11device-private.h`
- **Purpose:** Internal device-side utilities for shader-token generation, resource cache retrieval, sampler/rasterizer retrieval, device-removal checks, and D3D12 import capability query.
- **Important symbols/config:** `*_token_new`, `gst_d3d11_device_get_{pixel,vertex}_shader`, sampler/rasterizer getters, `gst_d3d11_device_check_device_removed`.
- **Dependencies:** `gst/d3dshader` bytecode types and D3D11 device type.
- **Integration role:** Shared private backend for converter and other D3D11 modules to avoid duplicate resource creation.
- **Risks:** Token uniqueness/caller discipline is required for correct cache behavior.
- **Study notes:** Pair with `gstd3d11device.cpp` implementations to understand cache lifetime and lock scope.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11device.cpp`
- **Purpose:** Implements `GstD3D11Device`: creation/wrapping, adapter selection, feature-level/debug setup, format support table, locking API, video interfaces, shader/sampler/rasterizer caches, device-removed monitoring, and fence abstraction.
- **Important symbols/config:**  
  `gst_d3d11_device_new[_for_adapter_luid|_wrapped]`, `gst_d3d11_device_get_*_handle`, `gst_d3d11_device_lock/unlock`, `gst_d3d11_device_get_format`, fence APIs, debug-layer hooks, format-table setup from `_gst_d3d11_default_format_map`.
- **Dependencies:** Windows/DXGI/D3D11 COM APIs, glib threading/events, internal format/shader helpers.
- **Integration role:** Foundational shared device/context owner and capability authority for all d3d11 media components.
- **Risks:**  
  Threading correctness is critical (`extern_lock` for context/DXGI access + `resource_lock` for caches).  
  Runtime behavior varies by OS/debug DLL availability; fallback logic is extensive.
- **Study notes:** Focus on `gst_d3d11_device_new_internal` and `gst_d3d11_device_setup_format_table` first, then cache/fence APIs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d11/gstd3d11device.h`
- **Purpose:** Public API/type declarations for D3D11 device and fence.
- **Important symbols/config:** type macros, context type string `GST_D3D11_DEVICE_HANDLE_CONTEXT_TYPE`, device creation/getter/lock APIs, fence API and inline unref helpers.
- **Dependencies:** Gst core/video and forward D3D11 types.
- **Integration role:** Stable entry point for acquiring D3D11 device handles and synchronization primitives in pipeline code.
- **Risks:** Caller must follow lock contract for `ID3D11DeviceContext` usage; misuse can cause subtle GPU/context races.
- **Study notes:** Treat returned COM pointers as borrowed; lifecycle remains owned by `GstD3D11Device`.

