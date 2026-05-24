# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12device-converter-private.h

Source group: `group-024387-6d8a9bc720c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/d3d12-prelude.h`
- **Purpose:** Export/import prelude for the D3D12 library ABI.
- **Important symbols/config:** `GST_D3D12_API` switches between `GST_API_EXPORT` and `GST_API_IMPORT` based on `BUILDING_GST_D3D12`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Included by public headers to keep symbol visibility consistent across shared/static builds.
- **Risks/study notes:** Build-system macro mismatch can silently break symbol visibility.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12-private.h`
- **Purpose:** Internal umbrella/private helpers and D3D12 format policy constants.
- **Important symbols/config:** Tiered format lists (`GST_D3D12_TIER_*`), `GST_D3D12_CALL_ONCE_*`, RAII lock guards for 11on12 and decoder locks, fence notify helpers.
- **Dependencies:** Internal private headers (`device`, `format`, `converter`, `cmdqueue`, `mipgen`) and C++ `<mutex>`.
- **Integration role:** Shared private contract for internal modules and synchronization/fence cleanup patterns.
- **Risks/study notes:** Format-order macros encode behavior preferences; changing order may affect caps negotiation and performance characteristics.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12.h`
- **Purpose:** Public aggregate header for the D3D12 API surface.
- **Important symbols/config:** Unstable API warning via `GST_USE_UNSTABLE_API`; includes all major D3D12 components.
- **Dependencies:** All public per-module headers.
- **Integration role:** Single include entry point for users.
- **Risks/study notes:** Being in `gst-plugins-bad`, API churn is expected.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12_fwd.h`
- **Purpose:** Forward declarations + DirectX header-selection bridge.
- **Important symbols/config:** `BUILDING_GST_D3D12` / `GST_D3D12_USE_DIRECTX_HEADERS` decide include path (`directx/...` vs platform headers).
- **Dependencies:** D3D12/DXGI/D3D11 headers, `initguid.h`.
- **Integration role:** Minimizes include coupling and centralizes ABI-visible type declarations.
- **Risks/study notes:** Header-path branching is portability-critical (MSVC/MinGW/cross builds).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12bufferpool.cpp`
- **Purpose:** `GstBufferPool` implementation producing `GstD3D12Memory`-backed buffers.
- **Important symbols/config:** `gst_d3d12_buffer_pool_set_config`, per-plane allocator array, D3D12 footprint-based `stride/offset`, optional `d3d12-allocation-params`.
- **Dependencies:** D3D12 resource descriptors, pool allocator, video info/caps parsing.
- **Integration role:** Core GPU memory allocation path used by higher-level converter/processing components.
- **Risks/study notes:** Alignment/footprint logic is subtle; incorrect row pitch/offset propagation breaks plane mapping. Array-size forcing `max_buffers` impacts pool behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12bufferpool.h`
- **Purpose:** Public API for D3D12 buffer pool and config param accessors.
- **Important symbols/config:** `gst_d3d12_buffer_pool_new`, `gst_buffer_pool_config_{get,set}_d3d12_allocation_params`.
- **Dependencies:** GStreamer core/video and forward declarations.
- **Integration role:** API hook for callers to inject custom allocation semantics.
- **Risks/study notes:** Caller ownership/transfer conventions for allocation params are important to avoid leaks/dangling use.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12cmdallocpool.cpp`
- **Purpose:** Reusable pool for `ID3D12CommandAllocator` wrapped in `GstMiniObject`.
- **Important symbols/config:** `GstD3D12CmdAlloc`, queue + mutex pool, custom `dispose` returning objects to pool.
- **Dependencies:** WRL `ComPtr`, GStreamer miniobject lifecycle.
- **Integration role:** Reduces allocator creation overhead for frequent command recording.
- **Risks/study notes:** Correct `dispose`/refcount flow is critical; this file intentionally uses non-finalizing dispose to recycle objects.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12cmdallocpool.h`
- **Purpose:** Public declarations for command allocator pool + miniobject helpers.
- **Important symbols/config:** acquire/ref/unref/clear/get-handle API.
- **Dependencies:** D3D12 forward types and GObject/GstObject macros.
- **Integration role:** External modules acquire allocators without knowing pool internals.
- **Risks/study notes:** API exposes raw `ID3D12CommandAllocator*`; lifetime remains tied to miniobject.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12cmdlistpool.cpp`
- **Purpose:** Reusable pool for `ID3D12CommandList` wrappers.
- **Important symbols/config:** `gst_d3d12_cmd_list_pool_acquire` resets allocator/list and either reuses or creates list.
- **Dependencies:** WRL `ComPtr`, D3D12 command list reset semantics.
- **Integration role:** Command recording throughput optimization.
- **Risks/study notes:** Allocator reset failure short-circuits execution path; command list type restrictions enforced (`DIRECT/COMPUTE/COPY` only).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12cmdlistpool.h`
- **Purpose:** Public API for command list pool.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, acquire/ref/unref/get-handle.
- **Dependencies:** D3D12 forward types.
- **Integration role:** Consumers obtain reusable command lists bound to allocators.
- **Risks/study notes:** Caller must provide compatible allocator type.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12cmdqueue-private.h`
- **Purpose:** Internal-only extension API for swapchain idling.
- **Important symbols/config:** `gst_d3d12_cmd_queue_idle_for_swapchain`.
- **Dependencies:** Public cmd queue type.
- **Integration role:** Internal synchronization primitive likely used by presentation path.
- **Risks/study notes:** Private API; behavior can change without ABI guarantees.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12cmdqueue.cpp`
- **Purpose:** D3D12 command queue wrapper with fence signaling, waits, and deferred GC callbacks.
- **Important symbols/config:** `execute_lock`, fence counter `fence_val`, `gst_d3d12_cmd_queue_set_notify`, GC thread with priority queue keyed by fence value.
- **Dependencies:** D3D12 queue/fence APIs, C++ threading primitives, GThread.
- **Integration role:** Central submission/synchronization hub used by converter and other GPU operations.
- **Risks/study notes:** Destruction path and wait semantics are synchronization-sensitive; review destructor fence wait (`SetEventOnCompletion(completed, nullptr)`) for intent correctness under pending work.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12cmdqueue.h`
- **Purpose:** Public command queue API surface.
- **Important symbols/config:** execute variants, wait/drain/notify, accessors for queue/fence handles.
- **Dependencies:** D3D12 interfaces and forward declarations.
- **Integration role:** Primary user-facing synchronization/submit contract.
- **Risks/study notes:** `set_notify` ties resource lifetime to fence completion; misuse can leak or free too early.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12compat.h`
- **Purpose:** C++ template shims for API shape differences across toolchains/headers.
- **Important symbols/config:** wrappers for descriptor-handle getters, `GetDesc`, `GetAdapterLuid`.
- **Dependencies:** C++ templates + D3D12 interfaces.
- **Integration role:** Keeps call sites uniform between MSVC and non-MSVC/alternate headers.
- **Risks/study notes:** Header-ABI differences can silently break portability without these wrappers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12converter-builder.cpp`
- **Purpose:** Builds converter shader artifacts and root-signature metadata.
- **Important symbols/config:** `CONVERT_TYPE` to shader-type mapping, vertex layout, `ConverterRootSignature` construction (SRV/sampler/const/CBV slots), optional LUT SRVs.
- **Dependencies:** `gst-d3dshader` bytecode providers, `d3dx12` helper structs, root-signature feature probing.
- **Integration role:** Decouples shader/root-signature creation logic from runtime conversion execution.
- **Risks/study notes:** Root parameter index conventions are contract-critical with execution code.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12converter-builder.h`
- **Purpose:** Declarations/types for converter shader and root-signature building.
- **Important symbols/config:** `CONVERT_TYPE`, `PixelShaderBlob`, `ConverterRootSignature` accessor API.
- **Dependencies:** D3D12 shader/root-signature types, WRL.
- **Integration role:** Shared builder interface used by converter core.
- **Risks/study notes:** `GetBlob` returns AddRef’d pointer; caller must release.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12converter-pack.cpp`
- **Purpose:** Post-processing pack stage converting intermediate formats back to target packed output when needed.
- **Important symbols/config:** format remap decision table, compute PSO/root signature for SRV->UAV conversion, descriptor pool and render-target pool management.
- **Dependencies:** D3D12 compute pipeline, buffer pools, frame mapping, fence-data lifetime tracking.
- **Integration role:** Tail stage in converter pipeline after main rendering path.
- **Risks/study notes:** Resource-state transition assumptions (`RENDER_TARGET -> NON_PIXEL_SHADER_RESOURCE`) must match upstream usage.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12converter-pack.h`
- **Purpose:** API for pack helper object.
- **Important symbols/config:** create/get-info/acquire-render-target/execute entry points.
- **Dependencies:** GstBuffer, video info, fence data, graphics command list.
- **Integration role:** Encapsulates format-specific packing details from converter core.
- **Risks/study notes:** Callers must pass valid fence data so temporary descriptors/buffers stay alive.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12converter-private.h`
- **Purpose:** Internal converter helper API not exposed as stable public surface.
- **Important symbols/config:** transform API, color-balance check, remap setup, viewport update, UV-remap conversion path.
- **Dependencies:** Converter object, D3D12 resources, video orientation/rect types.
- **Integration role:** Allows cross-file converter implementation split without public ABI expansion.
- **Risks/study notes:** Private ABI can change; external consumers should not rely on it.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12converter-unpack.cpp`
- **Purpose:** Pre-processing unpack stage for inputs requiring upload or format expansion before main conversion.
- **Important symbols/config:** upload fallback path, dynamic pool resize on resolution changes, compute SRV->UAV conversion for unpacking.
- **Dependencies:** D3D12 frame mapping/copy helpers, descriptor pool, shader bytecode.
- **Integration role:** Front stage of converter pipeline; normalizes input into converter-friendly format.
- **Risks/study notes:** Notable likely typo: `priv->y_unit = bytecode.x_unit` (should probably use `bytecode.y_unit`), affecting dispatch dimensions on non-square threadgroup shaders.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12converter-unpack.h`
- **Purpose:** API for unpack helper object.
- **Important symbols/config:** create/get-output-info/execute.
- **Dependencies:** GStreamer buffer/video and D3D12 command list/fence data.
- **Integration role:** Hides upload/compat logic from converter core.
- **Risks/study notes:** Execute may return original ref or new buffer depending on processing path.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12converter.cpp`
- **Purpose:** Main D3D12 video converter engine (color conversion, scaling, orientation, blending, optional mipgen and UV-remap).
- **Important symbols/config:** large private state (`GstD3D12ConverterPrivate`), GObject properties (src/dst rect, alpha, border, direction, filter, HSV, mip), pipeline setup/update routines, mipmap fast path, per-fence resource retention.
- **Dependencies:** unpack/pack helpers, shader builder, command queue, descriptor pools, mipgen, DirectXMath, color-matrix helpers.
- **Integration role:** Core high-level conversion primitive used by D3D12-based elements.
- **Risks/study notes:** Highly stateful and lock-sensitive (`prop_lock` + GPU resource updates). Study execution path in order: unpack -> optional mipgen prepass -> main draw -> pack -> optional waits. Border color and planar format handling are correctness hotspots.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12converter.h`
- **Purpose:** Public converter API and option keys.
- **Important symbols/config:** config keys for gamma/primaries/filter/alpha/sample-desc/color-balance/mip-gen; enum registration APIs; `gst_d3d12_converter_new`, `convert_buffer`, `update_blend_state`.
- **Dependencies:** video/color enums and D3D12 types.
- **Integration role:** Public control plane for converter behavior.
- **Risks/study notes:** Option keys are string-based; typo in client config means silent defaulting.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12descheappool.cpp`
- **Purpose:** Reusable pool for `ID3D12DescriptorHeap` wrappers as `GstMiniObject`.
- **Important symbols/config:** pooled acquire/release via custom miniobject dispose, heap descriptor captured at pool creation.
- **Dependencies:** D3D12 descriptor heap creation, WRL, mutex/queue.
- **Integration role:** Shared allocator for transient SRV/UAV/RTV heaps in converter/pack/unpack.
- **Risks/study notes:** Descriptor heap type/flags must match call-site expectations; pooling wrong type can create hard-to-debug GPU errors.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12descheappool.h`
- **Purpose:** Public API for descriptor heap pool and wrapper objects.
- **Important symbols/config:** pool creation/acquire and heap ref/unref/get-handle APIs.
- **Dependencies:** D3D12 forward declarations.
- **Integration role:** Standard descriptor heap lifecycle interface across modules.
- **Risks/study notes:** Raw handle access requires external synchronization discipline.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12device-converter-private.h`
- **Purpose:** Internal device-side helpers specifically for converter resource provisioning.
- **Important symbols/config:** sampler-state cache API, converter resource upload/init API, shared mipmap texture acquisition (`GstD3D12TextureEntryPtr`).
- **Dependencies:** WRL `ComPtr`, video transfer enums, D3D12 resource/fence types.
- **Integration role:** Backend utilities used by converter setup and mipmap fast path.
- **Risks/study notes:** These functions encapsulate async GPU setup contracts; fence output must be honored by callers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3d12/gstd3d12device-private.h`
- **Purpose:** Internal device operations and synchronization/copy utilities.
- **Important symbols/config:** `GstD3D12WAFlags`, batched `copy_texture_region`, fence-data acquisition, 11on12 lock/unlock, decoder queue/lock, capability queries (`non_zeroed_supported`, `is_uma`).
- **Dependencies:** D3D12 queue/fence/resource types and GStreamer memory types.
- **Integration role:** Foundational private services consumed by higher-level modules (converter, decoder, memory ops).
- **Risks/study notes:** Private API spans concurrency, debug, and memory semantics; misuse can cause device-removed failures or race conditions.

