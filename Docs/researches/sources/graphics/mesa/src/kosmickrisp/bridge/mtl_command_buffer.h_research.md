# Research: sources/graphics/mesa/src/kosmickrisp/bridge/mtl_command_buffer.h

Source group: `group-021583-0591d1423e4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/meson.build`
- **Purpose:** Defines `mtl_bridge` static library build inputs for the KosmicKrisp Metal bridge.
- **Key config:** Platform split on `host_machine.system() == 'darwin'`; real Objective-C `.m` sources on macOS, `stubs/*.c` elsewhere; `gnu_symbol_visibility: 'hidden'`; `build_by_default: false`.
- **Dependencies:** `idep_vulkan_lite_runtime_headers`, `idep_vulkan_util`, include dirs from Vulkan/mesa tree.
- **Integration role:** Exposes `idep_mtl_bridge` for upstream components to link bridge code without directly managing source list.
- **Risks/study notes:** Non-Darwin builds compile against stubs, so behavior differences can hide runtime issues until macOS testing.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_bridge.h`
- **Purpose:** Umbrella C API header for bridge-level Metal wrappers and common retain/release utilities.
- **Key symbols:** `mtl_drawable_get_texture`, `mtl_retain`, `mtl_release`; includes all per-object bridge headers.
- **Dependencies:** `mtl_types.h` and all bridge module headers.
- **Integration role:** Main include entry for callers that need broad bridge surface.
- **Risks/study notes:** Manual ownership contract is critical (`mtl_new_*` requires `mtl_release`); misuse can leak or over-release objects.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_bridge.m`
- **Purpose:** Implements shared bridge helpers and drawable texture extraction.
- **Key symbols/config:** `static_assert(sizeof(MTLResourceID)==sizeof(uint64_t))`; wraps Cocoa objects in `@autoreleasepool`.
- **Dependencies:** Metal, QuartzCore (`CAMetalLayer`), Vulkan header, internal `kk_image_layout.h`.
- **Integration role:** Low-level glue used by swapchain/present and generic handle lifecycle.
- **Risks/study notes:** Uses explicit Objective-C retain/release (non-ARC style); ABI assumption on `MTLResourceID` is guarded but still portability-sensitive.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_buffer.h`
- **Purpose:** Declares buffer query and linear texture-from-buffer APIs.
- **Key symbols:** `mtl_buffer_get_length`, `mtl_buffer_get_gpu_address`, `mtl_get_contents`, `mtl_new_texture_with_descriptor_linear`.
- **Dependencies:** `mtl_types.h`, forward `kk_image_layout`.
- **Integration role:** Supports memory/query paths and linear image backing.
- **Risks/study notes:** Bridge still depends on KK-private layout struct (`TODO` notes indicate planned decoupling).

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_buffer.m`
- **Purpose:** Implements buffer metadata queries and linear texture creation from `MTLBuffer`.
- **Key symbols/config:** Local `mtl_new_texture_descriptor` duplicates logic seen in other files; sets usage/format/dimensions from `kk_image_layout`.
- **Dependencies:** Metal buffer/texture APIs; `kk_image_layout.h`.
- **Integration role:** Used for buffer-backed image views and host-visible buffer introspection.
- **Risks/study notes:** Duplicate descriptor builder increases drift risk; no explicit error handling for `newTextureWithDescriptor`.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_command_buffer.h`
- **Purpose:** Declares command-buffer sync, completion callback, submit, and present wrappers.
- **Key symbols:** event signal/wait encoders, `mtl_add_completed_handler`, `mtl_command_buffer_commit`, `mtl_present_drawable`.
- **Dependencies:** `mtl_types.h`, integer types.
- **Integration role:** Submission boundary between higher-level Vulkan-like command flow and Metal queue execution.
- **Risks/study notes:** Completion callback only receives user data, not command status/error context.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_command_buffer.m`
- **Purpose:** Implements command buffer sync primitives, completion handler registration, commit, and drawable present.
- **Key symbols/config:** Uses Objective-C block for completion; `presentDrawable` takes autoreleased drawable pointer.
- **Dependencies:** `MTLCommandBuffer`, `CAMetalDrawable`.
- **Integration role:** Core submit/present bridge path.
- **Risks/study notes:** Ownership of `drawable_ptr` is subtle (`autorelease` cast during present); caller ownership expectations must match.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_command_queue.h`
- **Purpose:** Declares queue creation and command-buffer allocation APIs.
- **Key symbols:** `mtl_new_command_queue`, `mtl_new_command_buffer`.
- **Dependencies:** `mtl_types.h`.
- **Integration role:** Entry point for command submission objects.
- **Risks/study notes:** `cmd_buffer_count` passed directly to Metal max count; no guard for invalid/zero values.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_command_queue.m`
- **Purpose:** Implements queue creation and command buffer retrieval.
- **Key symbols/config:** `newCommandQueueWithMaxCommandBufferCount`; command buffer returned as retained object.
- **Dependencies:** `MTLDevice`, `MTLCommandQueue`.
- **Integration role:** Allocates submission infrastructure for all encoding modules.
- **Risks/study notes:** Returning retained `commandBuffer` enforces explicit release discipline.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_compute_state.h`
- **Purpose:** Declares compute pipeline state creation wrapper.
- **Key symbols:** `mtl_new_compute_pipeline_state`.
- **Dependencies:** `mtl_types.h`.
- **Integration role:** Compute pipeline creation hook used by compute encoder path.
- **Risks/study notes:** API exposes only `max_total_threads_per_threadgroup`; no flags/options/reflection control.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_compute_state.m`
- **Purpose:** Builds `MTLComputePipelineDescriptor` and creates pipeline state.
- **Key symbols/config:** Sets compute function and max threads per threadgroup; `TODO` for error checking.
- **Dependencies:** `MTLComputePipeline`.
- **Integration role:** Converts precompiled/library function into executable compute pipeline.
- **Risks/study notes:** `NSError` captured but not handled; failed creation may propagate `NULL` with poor diagnostics.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_device.h`
- **Purpose:** Declares device lifecycle, feature queries, capture controls, timestamp, and heap size/alignment helpers.
- **Key symbols:** `mtl_device_create`, multiple `mtl_device_get_*`, `mtl_heap_*_size_and_align_*`.
- **Dependencies:** `mtl_types.h`; temporary dependency on `kk_image_layout`.
- **Integration role:** Central capability and allocation parameter source for bridge consumers.
- **Risks/study notes:** Mixed concerns (device selection, capture, allocation math) in one API surface.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_device.m`
- **Purpose:** Implements device selection and metadata/resource queries.
- **Key symbols/config:** Picks first Metal3-capable device; GPU capture setup with optional `.gputrace` path; timestamp via `sampleTimestamps`.
- **Dependencies:** `MTLDevice`, `MTLCaptureManager`, internal `kk_private.h` and `kk_image_layout.h`.
- **Integration role:** Hardware capability gate and allocator sizing authority.
- **Risks/study notes:** Hard requirement for `MTLGPUFamilyMetal3` may exclude otherwise usable devices; duplicated texture descriptor helper; some TODOs indicate transitional design debt.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_encoder.h`
- **Purpose:** Large wrapper API for blit/compute/render command encoders.
- **Key symbols:** encoder creation/end, copy ops, dispatch, render state binding, draw calls, resource/heaps usage.
- **Dependencies:** `mtl_types.h` and bridge structs/enums.
- **Integration role:** Main command recording facade.
- **Risks/study notes:** Signature anomaly: `mtl_render_use_resource` takes `mtl_compute_encoder *` in header but is render-specific; potential type confusion for callers.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_encoder.m`
- **Purpose:** Implements all encoder commands for blit/compute/render stages.
- **Key symbols/config:** Heavy use of direct enum casts, Metal copy/draw APIs, per-call `@autoreleasepool`; loops around `useResources` due to null-handling comment.
- **Dependencies:** `MTLBlitCommandEncoder`, `MTLComputeCommandEncoder`, `MTLRenderCommandEncoder`.
- **Integration role:** Execution-critical translation layer from bridge structs/enums to real Metal commands.
- **Risks/study notes:** Fixed local array `MTLVertexAmplificationViewMapping mappings[32]` can overflow if `id_count > 32`; header/type mismatch for `mtl_render_use_resource`; TODO around nonuniform threadgroup support and null-resource batching.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_format.h`
- **Purpose:** Defines bridge pixel format enum mirroring Metal `MTLPixelFormat` numeric values.
- **Key symbols/config:** Large `enum mtl_pixel_format` with explicit IDs; includes compressed/depth/stencil/YUV/HDR ASTC formats.
- **Dependencies:** None directly.
- **Integration role:** Stable ABI for format passing from C side into Objective-C casts.
- **Risks/study notes:** Numeric parity with Metal is assumed; drift with future SDK changes can cause silent misformat mapping.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_heap.h`
- **Purpose:** Declares heap creation/query and heap-backed buffer/texture allocation.
- **Key symbols:** `mtl_new_heap`, `mtl_heap_get_size`, `mtl_new_buffer_with_length`, `mtl_new_texture_with_descriptor`.
- **Dependencies:** `mtl_types.h`; forward `kk_image_layout`.
- **Integration role:** Placement allocation path for explicit resource management.
- **Risks/study notes:** API still tied to KK layout internals; resource options must be consistent with caller allocation strategy.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_heap.m`
- **Purpose:** Implements placement heap creation and heap-based resource creation.
- **Key symbols/config:** Uses `MTLHeapTypePlacement`, `sparsePageSize = MTLSparsePageSize16`; duplicate texture descriptor helper.
- **Dependencies:** `MTLHeap`, `kk_private.h`, `kk_image_layout.h`.
- **Integration role:** Backing store allocator for textures/buffers with explicit offsets.
- **Risks/study notes:** Assumes sparse page size/support availability; no runtime capability checks around heap descriptor choices.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_library.h`
- **Purpose:** Declares Metal shader library/function creation from source and entry-point name.
- **Key symbols:** `mtl_new_library`, `mtl_new_function_with_name`.
- **Dependencies:** `mtl_types.h`.
- **Integration role:** Shader compilation and function lookup boundary.
- **Risks/study notes:** Source-based compile path may be expensive at runtime unless higher-level caching exists.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_library.m`
- **Purpose:** Implements runtime shader library compilation and function extraction.
- **Key symbols/config:** `MTLLanguageVersion3_2`, safe/precise math options; logs compile failures to stderr.
- **Dependencies:** `MTLDevice`.
- **Integration role:** Feeds compute/render pipeline creation with `MTLFunction` handles.
- **Risks/study notes:** ASCII string conversion can break non-ASCII source; no compile-options reuse/cache object.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_render_state.h`
- **Purpose:** Declares render pass/pipeline and depth-stencil descriptor/state APIs.
- **Key symbols:** render pass attachment setters, pipeline descriptor setters, stencil/depth wrappers.
- **Dependencies:** `mtl_types.h`, `mtl_format` enum, temporary Vulkan enums.
- **Integration role:** State object/configuration builder for render encoder use.
- **Risks/study notes:** Several pipeline descriptor setter signatures use `mtl_render_pass_descriptor *` parameter name/type, but implementation treats as pipeline descriptor; confusing API surface and potential misuse.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_render_state.m`
- **Purpose:** Implements render pass setup, render pipeline creation, and stencil/depth mapping.
- **Key symbols/config:** Explicit Vulkan-to-Metal stencil compare/op mapping; sets store action options to `None`.
- **Dependencies:** Metal render/depth headers, `mtl_format.h`, `vk_to_mtl_map.h`, Vulkan headers.
- **Integration role:** Converts Vulkan-like state into Metal descriptors/pipeline objects.
- **Risks/study notes:** `mtl_new_stencil_descriptor` and `mtl_new_depth_stencil_descriptor` use `[[... new] init]` pattern (double-init smell); error log message in pipeline creation says “Failed to create MTLLibrary” (wrong subsystem); relies on Vulkan enums inside bridge despite TODO to remove.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_residency_set.h`
- **Purpose:** Declares residency set management for allocation residency lifecycle.
- **Key symbols:** create/add/remove/commit/request/end functions.
- **Dependencies:** `mtl_types.h`.
- **Integration role:** Supports explicit residency control for modern Metal memory models.
- **Risks/study notes:** API does not expose capacity management beyond hardcoded default in implementation.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_residency_set.m`
- **Purpose:** Implements `MTLResidencySet` lifecycle wrappers.
- **Key symbols/config:** descriptor `initialCapacity = 100`; stderr logging on creation failure.
- **Dependencies:** `MTLDevice`, `MTLResidencySet`.
- **Integration role:** Tracks and toggles residency of `MTLAllocation` objects.
- **Risks/study notes:** Fixed initial capacity may be suboptimal; no dynamic diagnostics for residency thrash or failures after creation.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_sampler.h`
- **Purpose:** Declares sampler descriptor mutation APIs and sampler creation/query.
- **Key symbols:** descriptor setters for coordinates/address/filter/lod/anisotropy/compare; `mtl_sampler_get_gpu_resource_id`.
- **Dependencies:** `mtl_types.h`.
- **Integration role:** Sampler state construction for shader binding.
- **Risks/study notes:** Thin API maps directly to Metal; unsupported features must be handled by higher layers.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_sampler.m`
- **Purpose:** Implements sampler descriptor setup and sampler creation.
- **Key symbols/config:** defaults `lodAverage=false`, `supportArgumentBuffers=true`; anisotropy clamped to minimum 1.
- **Dependencies:** `MTLSampler`.
- **Integration role:** Produces `MTLSamplerState` objects and exposes GPU resource IDs for descriptor plumbing.
- **Risks/study notes:** Hardcoded defaults may not fit all pipelines; no validation of max anisotropy against device limits.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_sync.h`
- **Purpose:** Declares fence/event/shared-event synchronization APIs.
- **Key symbols:** `mtl_new_fence`, `mtl_new_event`, shared-event wait/get/set signaled value.
- **Dependencies:** `mtl_types.h`.
- **Integration role:** Cross-queue and CPU/GPU synchronization primitives.
- **Risks/study notes:** Wait API returns raw int without richer status taxonomy.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_sync.m`
- **Purpose:** Implements synchronization object creation and shared event operations.
- **Key symbols/config:** `waitUntilSignaledValue:timeoutMS:` wrapper; direct property access to `signaledValue`.
- **Dependencies:** `MTLEvent`.
- **Integration role:** Used by command buffer event signal/wait and host synchronization.
- **Risks/study notes:** Timeout semantics delegated entirely to Metal API; caller must interpret return code correctly.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_texture.h`
- **Purpose:** Declares texture GPU ID query, texture view creation, and CPU copy in/out helpers.
- **Key symbols:** `mtl_new_texture_view_with(_no_swizzle)`, `mtl_texture_get_bytes`, `mtl_texture_replace_region`.
- **Dependencies:** `mtl_types.h`, forward `kk_view_layout`.
- **Integration role:** Image view/materialization and host transfer bridge.
- **Risks/study notes:** Still depends on KK-specific view layout (`TODO` to migrate into bridge).

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_texture.m`
- **Purpose:** Implements texture view/type mapping and texture memory copy wrappers.
- **Key symbols/config:** Vulkan view-type to `MTLTextureType` mapping; swizzle mapping via `pipe_swizzle`; direct Metal region copy APIs.
- **Dependencies:** `MTLTexture`, Vulkan header, `kk_image_layout.h`.
- **Integration role:** Central for image view creation compatibility between Vulkan-like model and Metal capabilities.
- **Risks/study notes:** Unsupported view type triggers assert; swizzle map assumes valid enum index; includes TODOs to remove Vulkan/private dependencies.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/mtl_types.h`
- **Purpose:** Defines bridge ABI types: opaque handles, mirrored enums, and C structs matching Metal data shapes.
- **Key symbols/config:** Opaque `typedef void` handles; many enum values intended as 1:1 with Metal; utility structs (`mtl_size`, `mtl_viewport`, copy structs).
- **Dependencies:** `stddef.h`.
- **Integration role:** Fundamental contract shared by all bridge headers and mapping code.
- **Risks/study notes:** Typos like `MTL_HAZARD_TRACKING_MODE_DFEAULT` and hex literal style inconsistencies are harmless if values match but can confuse maintenance; correctness relies on strict enum-value parity with Apple SDK.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/vk_to_mtl_map.c`
- **Purpose:** Converts Vulkan enums/structs to bridge/Metal equivalents.
- **Key symbols/config:** topology/load-store/sampler/compare/frontface/cull/index-size mappers; handles Mesa extension `VK_PRIMITIVE_TOPOLOGY_META_RECT_LIST_MESA`.
- **Dependencies:** `vk_to_mtl_map.h`, `mtl_types.h`, Vulkan headers, Mesa `vk_meta.h`, `u_format.h` (currently unused in shown code).
- **Integration role:** Core semantic translation layer used by render-state and encoder setup paths.
- **Risks/study notes:** Many defaults are `assert`/`UNREACHABLE`; unsupported runtime inputs can crash in debug or be undefined in release if assumptions break.

### FILE: `sources/graphics/mesa/src/kosmickrisp/bridge/vk_to_mtl_map.h`
- **Purpose:** Declares Vulkan-to-bridge mapping API and forward declarations.
- **Key symbols:** struct converters and enum mapper function prototypes.
- **Dependencies:** Forward-declared Vulkan/bridge types only (lightweight include strategy).
- **Integration role:** Public interface for translation layer consumed across bridge modules.
- **Risks/study notes:** Header guard name (`KK_MTL_TO_VK_MAP_H`) is opposite semantic direction but functionally fine; keep consistent to avoid confusion in future refactors.

