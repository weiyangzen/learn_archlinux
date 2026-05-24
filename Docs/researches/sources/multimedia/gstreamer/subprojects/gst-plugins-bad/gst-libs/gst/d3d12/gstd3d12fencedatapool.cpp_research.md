# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12fencedatapool.cpp

Source group: `group-024388-531ec562da74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12device.cpp`
- **Purpose:** Core D3D12 device runtime for GStreamer: adapter selection, device creation/caching, queue/pool setup, format capability probing, debug hooks, fence/command helpers, interop helpers, and shared utility resources (gamma LUTs, mipmap cache, samplers).
- **Important symbols/config:** `DeviceInner`, `DeviceCacheManager`, `gst_d3d12_device_new[_for_adapter_luid]`, queue access/submit/wait APIs, `gst_d3d12_device_copy_texture_region`, `gst_d3d12_device_get_converter_resources`, env toggles `GST_ENABLE_D3D12_DEBUG`, `GST_ENABLE_D3D12_DEBUG_GPU_VALIDATION`, `GST_ENABLE_D3D12_DXGI_DEBUG`.
- **Dependencies:** DXGI/D3D12/D3D11On12/DRED/DXGI debug interfaces; GStreamer object model; internal cmd queue/list/alloc pools, fence-data pool, descriptor-heap pool, shader cache helpers.
- **Integration role:** Central backend service object used by memory/frame/converter/mipgen paths; provides synchronization, resource submission, and cross-module hardware capability decisions.
- **Risks:** Complex lifetime/concurrency (shared `inner`, client list, async device-removed callback); platform/driver-specific behavior (Intel decoder race workaround); heavy debug paths may affect performance; cache invalidation correctness (gamma LUT and mipmap weak cache).
- **Study notes:** Trace lifecycle from `gst_d3d12_device_new_internal()` to queue/pool creation, then inspect `DeviceCacheManager::OnDeviceRemoved()` and fence notification flow for failure handling semantics.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12device.h`
- **Purpose:** Public API contract for `GstD3D12Device`.
- **Important symbols/config:** Type macros, constructors by adapter index/LUID, raw handle getters, queue/fence/format helpers, submit/wait helpers, equality check.
- **Dependencies:** GObject/GstObject, `gstd3d12_fwd.h`, D3D12/DXGI types.
- **Integration role:** Stable entry point for plugins/elements to acquire and use a shared D3D12 device abstraction.
- **Risks:** Public surface only exposes a subset of `.cpp` utilities; consumers may still depend on private headers for advanced operations.
- **Study notes:** Compare exported symbols here vs internal helpers in `.cpp` to see intended public/private boundaries.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12fencedatapool.cpp`
- **Purpose:** Reusable pool for `GstD3D12FenceData` mini-objects carrying deferred cleanup callbacks triggered after GPU fence completion.
- **Important symbols/config:** `_GstD3D12FenceData` (deque of `NotifyData`), pool acquire/release, custom mini-object `dispose` that returns objects to pool.
- **Dependencies:** GstMiniObject/GstObject, `gst_vec_deque`, C++ mutex/queue.
- **Integration role:** Shared by device/frame/memory command submission paths to safely free objects/resources after GPU completion.
- **Risks:** Correctness relies on fence callback scheduling; wrong ref/dispose handling can leak or double-release deferred resources.
- **Study notes:** Follow `gst_d3d12_fence_data_push()` usage sites to understand ownership transfer and cleanup timing.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12fencedatapool.h`
- **Purpose:** Public declarations for fence-data pool and fence-data mini-object helpers.
- **Important symbols/config:** `gst_d3d12_fence_data_pool_new/acquire`, `gst_d3d12_fence_data_push/ref/unref`, type macros.
- **Dependencies:** GStreamer base/video and D3D12 forward types.
- **Integration role:** Enables other modules to allocate deferred fence payload containers without depending on implementation.
- **Risks:** API is low-level; callers must consistently push valid `(user_data, notify)` pairs.
- **Study notes:** Treat as synchronization utility API; verify all call sites pair acquire with eventual unref.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12format-private.h`
- **Purpose:** Private color-math and format mapping utility declarations.
- **Important symbols/config:** `GstD3D12ColorMatrix`, matrix init/dump/transform functions, `gst_d3d12_get_format`, `gst_d3d12_dxgi_format_get_resource_format`.
- **Dependencies:** GstVideo info/colorimetry types; `GstD3D12Format`.
- **Integration role:** Used by device setup and color conversion code for capability mapping and matrix generation.
- **Risks:** Math APIs assume normalized spaces and correct caller-provided color metadata.
- **Study notes:** Keep this header aligned with `gstd3d12format.cpp` behavior; it is private but widely reused internally.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12format.cpp`
- **Purpose:** Implements static GstVideoFormat↔D3D12 format map and color/range/primaries matrix computations.
- **Important symbols/config:** `FormatBuilder`, `g_format_map`, `gst_d3d12_get_format`, `gst_d3d12_dxgi_format_to_gst`, matrix ops (`yuv_to_rgb`, `rgb_to_yuv`, primaries conversion).
- **Dependencies:** GStreamer video colorimetry helpers; D3D12 DXGI enums.
- **Integration role:** Feeds device format table validation and shader/converter pipelines requiring plane formats and color transforms.
- **Risks:** Large static map is maintenance-sensitive; unsupported/big-endian formats intentionally excluded; color conversion accuracy depends on input color metadata.
- **Study notes:** Cross-check formats requiring UAV/packed handling and fallback-to-buffer behavior in device setup.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12format.h`
- **Purpose:** Public format structure and flags definition for D3D12 video interop.
- **Important symbols/config:** `GstD3D12Format`, `GstD3D12FormatFlags` (`OUTPUT_UAV`), `gst_d3d12_dxgi_format_to_gst`.
- **Dependencies:** GstVideo, DXGI/D3D12 enums.
- **Integration role:** Public data shape consumed by allocators/devices/pipeline elements to reason about resource/view compatibility.
- **Risks:** `uav_format` marked “unused” in comment; potential drift between comment and future behavior.
- **Study notes:** Use alongside private `gst_d3d12_get_format` for full mapping behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12frame.cpp`
- **Purpose:** Frame-level helper to map GstBuffer D3D12 memories, expose per-plane resource metadata, copy frames/planes, and synchronize via fences.
- **Important symbols/config:** `gst_d3d12_frame_map/unmap`, `gst_d3d12_frame_copy[_full]`, `gst_d3d12_frame_copy_plane[_full]`, `gst_d3d12_frame_fence_gpu_wait`, `gst_d3d12_frame_fence_cpu_wait`, map flags SRV/UAV/RTV.
- **Dependencies:** `gstd3d12memory`, `gstd3d12device`, cmd queue/fence APIs, DirectX descriptor-handle helpers.
- **Integration role:** Convenience layer for elements doing GPU frame processing/copy while preserving fence safety and per-plane descriptors.
- **Risks:** Strict single-device assumption (no cross-device copy); partial unmap loop returns early on first unmapped slot (depends on contiguous maps); descriptor requirements can fail at runtime if resource flags mismatch.
- **Study notes:** Follow fence propagation from mapped source/dest into `gst_d3d12_device_copy_texture_region` to understand hazard avoidance.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12frame.h`
- **Purpose:** Public frame mapping/copy/sync API for D3D12-backed GstBuffers.
- **Important symbols/config:** `GstD3D12Frame`, `GstD3D12FrameFence`, `GstD3D12FrameMapFlags`, copy and fence wait APIs.
- **Dependencies:** GstVideo structures, D3D12 resource/fence/descriptor types.
- **Integration role:** Shared struct/API used by downstream filters/converters for zero-copy GPU workflows.
- **Risks:** Caller must always pair map/unmap; struct contains raw COM pointers/handles with manual lifetime expectations.
- **Study notes:** Treat this as a transient “view” over buffer memory, not ownership of underlying GPU resources.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12memory-private.h`
- **Purpose:** Private allocation parameter struct and internal unsafe fence setter declaration.
- **Important symbols/config:** `_GstD3D12AllocationParams` fields (video info, aligned info, format, flags, heap/resource flags, array size, mip levels), `gst_d3d12_memory_set_fence_unchecked`.
- **Dependencies:** D3D12 format/memory public headers.
- **Integration role:** Internal contract between allocator, pool allocator, and memory implementation.
- **Risks:** `set_fence_unchecked` bypasses writability guard; must be used only in controlled internals.
- **Study notes:** Understand this before modifying allocator/resource creation behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12memory.cpp`
- **Purpose:** Implements D3D12 memory object, staging upload/download mapping path, descriptor heap lazy creation, fence/token/interop helpers, and allocator/pool-allocator classes.
- **Important symbols/config:** `GstD3D12MemoryPrivate`, map/unmap full (`GST_MAP_D3D12` vs CPU staging), `gst_d3d12_allocator_alloc[_wrapped]`, `gst_d3d12_pool_allocator_*`, token map, NT handle export, D3D11 interop.
- **Dependencies:** D3D12/D3D11 COM APIs, device copy/fence APIs, format helpers, GStreamer allocator/miniobject infrastructure.
- **Integration role:** Core memory backend for `memory:D3D12Memory` caps feature and buffer pool integration.
- **Risks:** Concurrency/lifetime complexity (locks + outstanding pool refs); fallback copy path may hide performance issues; array textures only via pool allocator path; typoed virtual hook name `set_actvie` is intentional ABI but fragile.
- **Study notes:** Start from `gst_d3d12_allocator_alloc_internal()` and `gst_d3d12_memory_map_full()` to understand dataflow between GPU resource, staging buffer, and fence state.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12memory.h`
- **Purpose:** Public API for D3D12 memory types, allocation params, allocator classes, and pool allocator.
- **Important symbols/config:** memory type/caps names, `GST_MAP_D3D12` flag aliases, `GstD3D12MemoryTransfer`, allocation param mutators, resource/descriptor/fence/interop getters, allocator APIs.
- **Dependencies:** Gst allocator/video APIs and D3D12 types.
- **Integration role:** Main external contract for D3D12 resource allocation and synchronization in plugins/elements.
- **Risks:** API exposes low-level primitives requiring careful fence/handle ownership discipline; typo `set_actvie` in class vfunc is part of API surface.
- **Study notes:** Pair with `.cpp` to see behavior behind each getter/setter and pool activation semantics.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12mipgen-private.h`
- **Purpose:** Private declaration of mipmap generation helper object and execution entry points.
- **Important symbols/config:** `GstD3D12MipGen`, `gst_d3d12_mip_gen_new`, `gst_d3d12_mip_gen_execute[_full]`.
- **Dependencies:** D3D12 forward types, shader plugin enum `GstD3DPluginCS`, fence-data API.
- **Integration role:** Internal utility for compute-shader mip chain generation with fence-aware descriptor lifetime.
- **Risks:** Private API; callers must provide valid command list state management.
- **Study notes:** Use `_full` variant when caller needs explicit state transition target after generation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12mipgen.cpp`
- **Purpose:** Compute-based mipmap generation implementation (inspired by LearningDirectX12), including root signature/PSO setup and per-pass UAV/SRV dispatch logic.
- **Important symbols/config:** `GenerateMipsCB`, `get_mipgen_rs_blob`, `gst_d3d12_mip_gen_execute_internal`, descriptor heap pool size 5 (1 SRV + up to 4 UAVs), 8x8 threadgroup dispatch.
- **Dependencies:** D3D12 root signature/PSO/descriptor APIs, shader blob provider (`gst_d3d_plugin_shader_get_cs_blob`), fence-data pool for deferred descriptor cleanup.
- **Integration role:** Used by texture processing paths needing generated mip levels on GPU.
- **Risks:** Requires UAV+SRV-capable resources; state transitions are partially managed and caller must ensure initial compatibility; AYUV view-format remap special case could need maintenance for other packed formats.
- **Study notes:** Key algorithm detail is “up to 4 mips per pass” using dimension parity and bit scan; verify resource barrier behavior when integrating with external command recording.

