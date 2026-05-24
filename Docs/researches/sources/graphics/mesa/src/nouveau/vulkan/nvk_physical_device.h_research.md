# Research: sources/graphics/mesa/src/nouveau/vulkan/nvk_physical_device.h

Source group: `group-021707-c2641befb5de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_physical_device.c`
- **Purpose:** Builds NVK physical-device capabilities from `nv_device_info`: Vulkan version, extension/feature/property tables, memory heaps/types, queue families, WSI hookup, shader cache UUIDs, and lifecycle (`create/destroy`).
- **Important symbols/config:** `nvk_get_vk_version`, `nvk_get_device_extensions`, `nvk_get_device_features`, `nvk_get_device_properties`, `nvk_physical_device_init_pipeline_cache`, `nvk_create_drm_physical_device`, `nvk_GetPhysicalDeviceMemoryProperties2`, `nvk_GetPhysicalDeviceQueueFamilyProperties2`, shading-rate/cooperative-matrix query entrypoints. Key gates are `cls_eng3d`, `cls_compute`, `NVK_USE_WSI_PLATFORM`, `ENABLE_SHADER_CACHE`, debug opt `NVK_I_WANT_A_BROKEN_VULKAN_DRIVER`.
- **Dependencies:** Vulkan helper layers (`vk_*`), kernel/mini-driver abstraction `nvkmd`, NAK compiler flags, descriptor/image/sampler struct sizes, OS memory/page-size helpers, BLAKE3/disk-cache.
- **Integration role:** Central capability contract for app-visible Vulkan behavior; downstream queue, shader, descriptor, query, and WSI logic assumes these advertised limits/features are accurate.
- **Risks:** Large feature matrix has drift risk (advertised feature without backend support); conservative/heuristic memory budgets can mislead apps; hardware-generation conditionals are brittle; special-case conformance bypass can expose untested paths.
- **Study notes:** Track every `cls_eng3d`/`cls_compute` threshold and keep in sync with shader lowering + command emission support; verify property limits against hardware packets and `nvk_private.h` constants.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_physical_device.h`
- **Purpose:** Defines `nvk_physical_device` state and public helpers for creation, destroy, shading-rate helper, and instance access.
- **Important symbols/config:** `struct nvk_physical_device`, `struct nvk_queue_family`, `struct nvk_memory_heap`, `nvk_min_cbuf_alignment`, `NVK_USE_WSI_PLATFORM`.
- **Dependencies:** `nvk_private.h`, `nv_device_info.h`, Mesa Vulkan physical-device base, WSI common.
- **Integration role:** Shared ABI for capability data consumed by device, queue, shader, WSI, and memory reporting code.
- **Risks:** Fixed small arrays (`mem_heaps[3]`, `mem_types[3]`, `queue_families[3]`) rely on creation code invariants; future feature growth may exceed assumptions.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_private.h`
- **Purpose:** Central NVK compile-time constants and small shared structs.
- **Important symbols/config:** Descriptor/set limits, alignment constraints (`NVK_MIN_SSBO_ALIGNMENT`, `NVK_MIN_TEXEL_BUFFER_ALIGNMENT`), push constants, sparse/buffer max sizes, multiview/discard limits, `NVK_DGC_ALIGN`.
- **Dependencies:** Used broadly across NVK modules.
- **Integration role:** Contract for limits reported in physical-device properties and enforced in shader/descriptor/memory paths.
- **Risks:** Mismatch between constants and reported Vulkan limits can cause correctness or CTS failures.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_query_pool.c`
- **Purpose:** Implements query pool lifecycle, GPU command emission for begin/end/reset/timestamp, CPU/GPU result retrieval, and meta compute shader for `CmdCopyQueryPoolResults`.
- **Important symbols/config:** Query layouts (`SEPARATE`, `ALIGNED_INTERLEAVED`, `TIMESTAMP_PACKED`), availability/report address helpers, `nvk_CmdBegin/EndQueryIndexedEXT`, `nvk_GetQueryPoolResults`, `NVK_QUERY_TIMEOUT`, MME macros (`NVK_MME_SET_STATISTICS_COUNTERS`, CS invocation handling).
- **Dependencies:** `nvkmd` mapped memory/coherency APIs, command buffer push machinery, NIR builder/meta dispatch, Vulkan query framework.
- **Integration role:** Bridges Vulkan query semantics to NV report semaphore/register protocol and synchronization behavior.
- **Risks:** Non-coherent map sync correctness is layout-sensitive; multiview query replication relies on zero-fill behavior; timeout path device-loss policy is aggressive; pipeline-stat ordering depends on sorted `nvk_3d_stat_queries`.
- **Study notes:** Audit availability write ordering and WaW hazard barriers per architecture (`HOPPER_A` path vs legacy path).

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_query_pool.h`
- **Purpose:** Declares query-pool object and memory layout enum.
- **Important symbols/config:** `enum nvk_query_pool_layout`, `struct nvk_query_pool` fields (`reports_start`, `query_stride`, `statistics_counter_mask`, `mem`).
- **Dependencies:** `vk_query_pool.h`, `nvk_private.h`.
- **Integration role:** Shared schema used by query commands and result-copy logic.
- **Risks:** Layout comments define implicit invariants used by memcpy/sync paths.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_queue.c`
- **Purpose:** Queue creation/destruction and submit execution path (bind-only vs command-buffer execution), plus dynamic queue state updates (descriptor pools, SLM bindings).
- **Important symbols/config:** `nvk_queue_state_update`, `nvk_queue_submit_bind`, `nvk_queue_submit_exec`, `nvk_queue_init_context_state`, `get_queue_global_priority`, `nvk_queue_create`.
- **Dependencies:** `nvkmd` contexts/sync/exec, descriptor tables, upload queue synchronization, push packet headers per engine class.
- **Integration role:** Runtime submission backbone coordinating waits/signals, uploads, and engine state before executing push buffers.
- **Risks:** Engine coupling is explicit (graphics/computes depend on each other in places); queue-loss escalation on submit failures may hide recoverable issues; state-dirty tracking must stay coherent with descriptor/slm allocators.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_queue.h`
- **Purpose:** Queue data structures and engine/subchannel mapping helpers.
- **Important symbols/config:** `struct nvk_queue_state`, `struct nvk_queue`, `nvk_queue_engines_from_queue_flags`, `nvk_queue_subchannels_from_engines`.
- **Dependencies:** `nvk_mem_stream`, `nvkmd`, Vulkan queue base.
- **Integration role:** Encodes policy mapping Vulkan queue capabilities to NVKMD engines and push subchannels.
- **Risks:** Current mapping includes cross-engine assumptions (compute requires 3D MME, graphics requires compute for queries) that constrain future refactors.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_sampler.c`
- **Purpose:** Converts Vulkan sampler state into packed NV hardware descriptors; handles capture/replay indices and optional extra YCbCr chroma plane sampler.
- **Important symbols/config:** Bitfield writers (`SAMP_SET_*`), conversion helpers (`vk_to_9097_*`), `nvk_sampler_get_header`, `nvk_CreateSampler`, `nvk_GetSamplerOpaqueCaptureDescriptorDataEXT`.
- **Dependencies:** Vulkan sampler/ycbcr helpers, format/sRGB utilities, descriptor table allocator, hardware class headers.
- **Integration role:** Produces descriptor-table entries consumed by shader sampling hardware.
- **Risks:** sRGB border-color/swizzle path is subtle; plane allocation pressure is high (limited sampler table entries); hardware-generation conditional fields must match class capabilities.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_sampler.h`
- **Purpose:** Sampler object/header/capture structures and handle casts.
- **Important symbols/config:** `struct nvk_sampler_header { bits[8]; }`, `NVK_MAX_SAMPLER_PLANES`, `struct nvk_sampler_capture`.
- **Dependencies:** `vk_sampler.h`, physical-device/private headers.
- **Integration role:** Shared ABI between sampler creation and descriptor serialization/capture paths.
- **Risks:** Fixed plane count requires careful fallback/copy semantics for multi-plane formats.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_shader.c`
- **Purpose:** Full shader pipeline: SPIR-V/NIR options, NIR lowering, NAK compilation, upload into shader heap, push-buffer state emission, serialization/deserialization, executable introspection.
- **Important symbols/config:** `nvk_physical_device_compiler_flags`, `nvk_get_spirv_options`, `nvk_lower_nir`, `lower_load_intrinsic`, `nvk_compile_nir`, `nvk_shader_upload`, `nvk_shader_fill_push`, `nvk_device_shader_ops`.
- **Dependencies:** NAK compiler, NIR passes, descriptor layout lowering, shader heap/upload queue, hardware packet macros, Vulkan shader framework.
- **Integration role:** Core compiler/runtime bridge from Vulkan shader objects to hardware-ready binaries + bind packets.
- **Risks:** Many architecture forks (Kepler/Maxwell/Turing/Volta/Ampere) and robustness modes; serializer compatibility depends on struct layout/versioning; push-dword sizing invariants must match emitted packets.
- **Study notes:** Follow `cbuf_map` generation and robustness address-format choices; they directly affect descriptor lowering and memory safety behavior.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_shader.h`
- **Purpose:** Shader object/types/constants and compile/lowering API surface.
- **Important symbols/config:** stage bit masks, `nvk_cbuf_type`, `nvk_cbuf_map`, `struct nvk_shader` (code/data/upload/push metadata), `nvk_nir_lower_descriptors` declaration.
- **Dependencies:** Vulkan shader/pipeline-cache headers, NAK/NIR types.
- **Integration role:** Shared contract between compiler path, pipeline creation, and runtime bind code.
- **Risks:** Tight packing requirements (`nvk_cbuf` size assertion) and multiple address semantics (`hdr_addr` relative vs absolute) are easy regression points.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_upload_queue.c`
- **Purpose:** Thread-safe async copy-engine upload/fill queue with batched push stream, flush, and sync semantics.
- **Important symbols/config:** `nvk_upload_queue_init/finish/flush/sync/upload/fill`, internal locked helpers, `last_time_point`.
- **Dependencies:** `nvkmd` copy context, `nvk_mem_stream`, mutex utilities, NV90B5 DMA packet encoding.
- **Integration role:** Shared utility for staging shader/data/descriptor uploads without blocking primary exec queues.
- **Risks:** Requires 4-byte alignment invariants; chunking limits (`NVK_MEM_STREAM_MAX_ALLOC_SIZE`, copy-engine dimension limits) must match packet constraints; flush failure handling intentionally preserves sync safety.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_upload_queue.h`
- **Purpose:** Upload queue struct/API declarations.
- **Important symbols/config:** `struct nvk_upload_queue` members (`mutex`, `ctx`, `stream`, `push`, `last_time_point`).
- **Dependencies:** mem stream + mutex headers.
- **Integration role:** Device-wide service used by queue submit and shader upload paths.
- **Risks:** Concurrency contract depends on callers always using public locked APIs.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_wsi.c`
- **Purpose:** Initializes/finalizes WSI device integration for NVK physical devices.
- **Important symbols/config:** `nvk_init_wsi`, `nvk_finish_wsi`, internal `nvk_wsi_proc_addr`.
- **Dependencies:** `wsi_device_init/finish`, DRM primary fd from `nvkmd`, instance proc-addr dispatch.
- **Integration role:** Hooks swapchain/present ecosystem into physical-device object when WSI platforms are enabled.
- **Risks:** Capability flag wiring (`supports_modifiers`) must stay aligned with extension advertisement.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_wsi.h`
- **Purpose:** WSI init/finish declarations.
- **Important symbols/config:** `nvk_init_wsi`, `nvk_finish_wsi`.
- **Dependencies:** `nvk_physical_device.h`.
- **Integration role:** Boundary between physical-device setup and platform presentation support.
- **Risks:** Minimal; mostly linkage/API consistency.

### FILE: `sources/graphics/mesa/src/nouveau/vulkan/test_nvk_mme.c`
- **Purpose:** Simple test binary invoking all MME tests across representative GPU generations (Kepler, Volta, Turing class IDs).
- **Important symbols/config:** `nvk_test_all_mmes`, local `nv_device_info` fixtures.
- **Dependencies:** MME test framework + push class headers.
- **Integration role:** Sanity coverage for macro-engine programs used by query/statistics and other command helpers.
- **Risks:** Limited generation matrix and synthetic device info may miss class-specific runtime behavior.

