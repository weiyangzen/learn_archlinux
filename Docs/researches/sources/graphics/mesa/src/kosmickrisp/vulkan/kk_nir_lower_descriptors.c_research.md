# Research: sources/graphics/mesa/src/kosmickrisp/vulkan/kk_nir_lower_descriptors.c

Source group: `group-021590-9c35fa48e6a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_image.c`
- **Purpose:** Core Vulkan image lifecycle and capability logic: format feature exposure, `vkGetPhysicalDeviceImageFormatProperties2`, image create/destroy, memory requirements/binding, subresource layout, and host image copy paths.
- **Important symbols/config:** `kk_get_image_plane_format_features`, `kk_get_image_format_features`, `kk_GetPhysicalDeviceImageFormatProperties2`, `kk_image_init`, `kk_bind_image_memory`, `kk_CopyImageToMemory`/`kk_CopyMemoryToImage`/`kk_CopyImageToImage`; extensive gating on `VkImageCreateFlags`, tiling, YCbCr plane count, sparse flags, external memory handle type.
- **Dependencies:** `kk_image_layout_*`, `kk_format` (`kk_get_va_format`), Vulkan format helpers (`vk_format_*`), WSI swapchain helpers, Metal bridge texture creation/copy APIs.
- **Integration role:** Converts Vulkan image semantics into Metal texture objects (including 3D→2D-array compatibility handles), feeds limits/features to physical-device queries, and provides host-transfer functionality for `VK_EXT_host_image_copy`.
- **Risks:** Multiple TODOs (sample counts, blend/minmax decisions, resource-size TODO); host image-to-image copy uses temp CPU buffer and can be expensive; strict feature gating may diverge from CTS/spec edge cases if assumptions change.
- **Study notes:** Track all spec-VUID checks around sparse/disjoint/extended usage; verify memory-aspect-to-plane mapping and disjoint behavior when debugging multipane/DRM-modifier cases.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_image.h`
- **Purpose:** Image/plane data model and inline helpers.
- **Important symbols/config:** `struct kk_image_plane` (layout + Metal handles + GPU addr), `struct kk_image` (`vk_image`, `disjoint`, `plane_count`), `kk_foreach_slice`, `kk_image_aspects_to_plane`, `kk_image_memory_aspects_to_plane`.
- **Dependencies:** `kk_image_layout.h`, `vk_image.h`, Metal type headers.
- **Integration role:** Shared contract used by image creation, views, memory binding, and host copy code.
- **Risks:** Aspect mapping relies on asserts; invalid/misaligned aspect use may only fail in debug builds.
- **Study notes:** `kk_foreach_slice` macro assumes a `region` variable in scope; easy source of misuse if copied.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_image_layout.c`
- **Purpose:** Builds per-plane Metal texture layout metadata from Vulkan image info.
- **Important symbols/config:** `vk_image_to_mtl_texture_type`, `vk_image_usage_flags_to_mtl_texture_usage`, `kk_image_layout_can_optimize`, `kk_image_layout_init`; optimization disabled for host-transfer-on-uncompressed and attachment feedback loop usage.
- **Dependencies:** `kk_format` (`kk_get_va_format`), Metal bridge (`mtl_heap_texture_size_and_align_with_descriptor`), util format descriptions.
- **Integration role:** Central translation layer for width/height scaling (YCbCr), usage bits, swizzle, size/alignment, and linear strides.
- **Risks:** Linear-tiling handling is partial (`TODO` for offsets/strides); incorrect assumptions here can cascade into memory requirements and copy layout bugs.
- **Study notes:** Special-cases `PIPE_FORMAT_Z32_FLOAT_S8X24_UINT` with `PIXEL_FORMAT_VIEW` usage to satisfy Metal reinterpretation constraints.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_image_layout.h`
- **Purpose:** Layout/view-layout structs and APIs used by image/view code.
- **Important symbols/config:** `struct kk_image_layout` fields (`linear_stride_B`, `layer_stride_B`, `level_offsets_B`, `size_B`, `align_B`, `optimized_layout`), `struct kk_view_layout`, `KK_MAX_MIP_LEVELS`.
- **Dependencies:** Metal type enums, util pipe formats, Vulkan image/view types.
- **Integration role:** Canonical memory/descriptor shape for image allocation, binding, and Metal view creation.
- **Risks:** Several fields may be undefined for certain tilings; consumers must respect documented constraints.
- **Study notes:** Compare `kk_view_layout` versus `kk_image_layout` to understand where view reinterpretation is allowed/safe.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_image_view.c`
- **Purpose:** Vulkan image-view creation/destruction and per-plane Metal view derivation.
- **Important symbols/config:** `kk_image_view_init`, swizzle conversion (`vk_swizzle_to_pipe`), 1D view remap to 2D, depth/stencil swizzle fixups, separate handles for sampled/storage/input/render usage.
- **Dependencies:** `kk_image`, `kk_format`, Metal view creation helpers (`mtl_new_texture_view_with*`), util swizzle composition.
- **Integration role:** Bridges Vulkan view semantics (format reinterpretation, usage-specific constraints, 3D/2D-view-of-3D) into Metal-compatible texture views and cached GPU resource IDs.
- **Risks:** Complex branch matrix by usage/type/format; wrong handle selection can cause subtle rendering/storage mismatches.
- **Study notes:** Storage forbids cube view types (forced 2D array); input attachment path intentionally differs from sampled path.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_image_view.h`
- **Purpose:** Image-view object structure.
- **Important symbols/config:** `struct kk_image_view` with per-plane handles (`sampled`, `storage`, `render`, `input`) and cached resource IDs.
- **Dependencies:** `vk_image_view`, Metal types, pipe format enum.
- **Integration role:** Runtime container consumed by descriptor emission and render/compute binding logic.
- **Risks:** Multiple per-usage handles increase lifetime-management complexity.
- **Study notes:** `planes[3]` aligns with max multi-plane formats handled elsewhere.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_instance.c`
- **Purpose:** Vulkan instance entrypoints, extension enumeration, instance creation/destruction, proc-addr trampoline behavior.
- **Important symbols/config:** `instance_extensions` table, `kk_CreateInstance`, `kk_instance_get_proc_addr`, `vk_icdGetInstanceProcAddr`.
- **Dependencies:** vk runtime init/dispatch helpers, WSI entrypoints, build-id utilities for UUID seed, debug variable processing.
- **Integration role:** Root of driver bootstrap and loader-facing symbol resolution.
- **Risks:** Proc-addr correctness is critical for loader compatibility; build-id failures abort initialization.
- **Study notes:** Handles `NULL` instance/name cases exactly per Vulkan loader expectations.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_instance.h`
- **Purpose:** Instance object definition.
- **Important symbols/config:** `struct kk_instance { vk_instance; driver_build_sha; force_vk_vendor; }`.
- **Dependencies:** `vk_instance.h`, xmlconfig include.
- **Integration role:** Stores UUID seed and vendor override consumed by physical-device properties.
- **Risks:** Minimal; mostly data plumbing.
- **Study notes:** `driver_build_sha` is reused in pipeline cache/device UUID derivations.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_nir_lower_descriptors.c`
- **Purpose:** NIR pass lowering Vulkan descriptor/sysval intrinsics and texture/image accesses to KosmicKrisp root/per-draw descriptor model.
- **Important symbols/config:** `lower_descriptors_ctx`, `load_root`, `load_per_draw`, `load_descriptor*`, `lower_tex`, `lower_image_intrin`, SSBO special two-pass lowering (`lower_ssbo_descriptor`).
- **Dependencies:** descriptor layout structs, shader/root-table structs (`kk_root_descriptor_table`, `kk_per_draw_data`), NIR builder/intrinsics, MSL access conversion helpers.
- **Integration role:** Critical compiler bridge from abstract Vulkan descriptors to concrete pointer/resource-ID/sampler-index access patterns expected by backend.
- **Risks:** Heavy reliance on offset/stride packing conventions (including stride bits in address high bits); any ABI mismatch with runtime descriptor layout breaks shaders.
- **Study notes:** Pass order matters: first general descriptor lowering, then complex SSBO lowering inherited from NVK pattern.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_nir_lower_multiview.c`
- **Purpose:** Lowers `load_view_index` for VS/FS multiview handling against Metal layer semantics.
- **Important symbols/config:** `kk_nir_lower_vs_multiview`, `kk_nir_lower_fs_multiview`; uses amplification ID in VS for multi-view masks.
- **Dependencies:** NIR intrinsics and shader metadata/system-value bitsets.
- **Integration role:** Ensures Vulkan multiview index behavior maps to Metal layer/render-target offset behavior.
- **Risks:** Single-view special case manually writes `VARYING_SLOT_LAYER`; wrong handling can produce incorrect layer selection.
- **Study notes:** `replace_view_index_with_zero` and `replace_view_index_with_layer_id` currently both load layer ID (comment/name mismatch worth rechecking).

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_nir_lower_null_images.c`
- **Purpose:** Adds null-descriptor safety for image/texture ops by checking resource ID and returning zero when null.
- **Important symbols/config:** `get_is_null`, `tex_handle_to_resource_id`, `lower`, `kk_nir_lower_null_images`.
- **Dependencies:** NIR control-flow building and bindless image/tex instruction forms.
- **Integration role:** Implements `nullDescriptor` robustness expectations at shader level for image accesses.
- **Risks:** Assumes handle-producing instruction shape (`nir_intrinsic_load_texture_handle_kk` ancestry); unexpected IR patterns could bypass/null-check incorrectly.
- **Study notes:** Uses manual phi-source fixup after global use rewrite due NIR phi rewrite constraints.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_nir_lower_textures.c`
- **Purpose:** Normalizes texture/image operations to Metal-friendly forms (1D→2D, cube storage→2D-array, buffer texture cleanup, size/sample queries via tex ops).
- **Important symbols/config:** `lower_texture_buffer_tex_instr`, `lower_1d_image_intrin`, `lower_cube_image_intrin`, `txs_for_image`, `kk_nir_lower_textures`.
- **Dependencies:** NIR tex/intrinsics utilities, descriptor types.
- **Integration role:** Post-descriptor lowering cleanup so generated IR is valid for backend/Metal limitations.
- **Risks:** Cube and array coordinate remapping logic is sensitive; mistakes cause addressing corruption.
- **Study notes:** Explicitly documented to run after descriptor lowering.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_nir_lower_vbo.c`
- **Purpose:** Lowers vertex input loads (`load_input`) into explicit buffer-pointer loads/conversions, including format unpacking and optional robustness2 bounds handling.
- **Important symbols/config:** `kk_vbo_internal_format`, `kk_vbo_supports_format`, main `pass`, format conversion paths (`nir_format_unpack_*`, normalized/fixed/int/float conversions), instancing/divisor math.
- **Dependencies:** root descriptor table layout (`draw.attrib_base`, `draw.buffer_strides`, `draw.attrib_clamps`), NIR format convert helpers, util format descriptors.
- **Integration role:** Core vertex fetch implementation in shader IR, replacing fixed-function vertex input with explicit loads.
- **Risks:** Format-handling edge cases (RGB10A2/RG11B10/16.16 fixed); wrong conversion or swizzle yields silent rendering errors.
- **Study notes:** Tracks system-value dependencies and updates `system_values_read` bits based on actual lowering needs.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_nir_lower_vbo.h`
- **Purpose:** Public API/types for VBO lowering.
- **Important symbols/config:** `KK_MAX_ATTRIBS`, `KK_MAX_VBUFS`, `struct kk_attribute`, `kk_nir_lower_vbo`, `kk_vbo_supports_format`.
- **Dependencies:** NIR and util format headers.
- **Integration role:** Shader-key-friendly compact attribute description used at pipeline compile time.
- **Risks:** `format` stored in `uint8_t`; assumes supported pipe formats fit documented bounds.
- **Study notes:** Bitfield packing (`buf:7`, `instanced:1`) indicates tight ABI expectations.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_physical_device.c`
- **Purpose:** Physical-device enumeration/init/destruction, extension/feature/property publication, memory/queue family reporting.
- **Important symbols/config:** `kk_get_device_extensions`, `kk_get_device_features`, `kk_get_device_properties`, `kk_enumerate_physical_devices`, memory budget callbacks (`kk_get_sysmem_heap_*`).
- **Dependencies:** Metal bridge capabilities, Vulkan runtime init helpers, WSI init, sync types, image limits (`kk_image_max_dimension`), vbo constants.
- **Integration role:** Defines driver contract to apps: what Vulkan version/features/extensions/limits are exposed and how memory/queues are modeled.
- **Risks:** Large static feature/property tables require strict consistency with actual implementation; optimistic flags can cause CTS/runtime failures.
- **Study notes:** Single unified HOST_VISIBLE|DEVICE_LOCAL memory type model; budget uses system memory + Metal working set heuristics.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_physical_device.h`
- **Purpose:** Physical-device structs and helpers.
- **Important symbols/config:** `kk_physical_device` fields (Metal handle, `kk_device_info`, WSI device, heaps/types, sync types, queue families), `KK_USE_WSI_PLATFORM` conditional macro.
- **Dependencies:** vk physical-device/sync headers, WSI, Metal types.
- **Integration role:** Shared state object across device creation, queue/memory reporting, and WSI.
- **Risks:** Small fixed arrays (`mem_heaps[3]`, `mem_types[3]`, `queue_families[3]`) assume constrained topology.
- **Study notes:** `kk_min_cbuf_alignment()` fixed at 16 (vec4-sized constant buffer alignment helper).

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_private.h`
- **Purpose:** Central driver-wide constants/macros and small shared structs.
- **Important symbols/config:** descriptor/set limits, alignment constants, max samples/viewports, sparse address space, Metal resource options macro.
- **Dependencies:** Vulkan util/log headers and Metal types.
- **Integration role:** Configuration backbone used by compiler, descriptor handling, properties reporting, and resource allocation logic.
- **Risks:** Hard-coded limits must stay consistent with runtime behavior and reported Vulkan properties.
- **Study notes:** `KK_SSBO_BOUNDS_CHECK_ALIGNMENT` and descriptor size constants are key for descriptor-lowering ABI.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_query_pool.c`
- **Purpose:** Vulkan query pool implementation (creation/reset/begin/end/results/copy) for occlusion, pipeline stats, TF stream; timestamp mostly TODO.
- **Important symbols/config:** `kk_reports_per_query`, availability handling (`kk_has_available`), occlusion remap via shared query table, host and GPU reset paths, `kk_GetQueryPoolResults`.
- **Dependencies:** `kk_query_table`, BO allocation, command encoder/libkk helper kernels, sync/device status checks.
- **Integration role:** Manages query storage layout and synchronization semantics between command execution and host reads.
- **Risks:** Timestamp path unimplemented; timeout-based waits can device-loss on prolonged unavailability; mixed availability/report representation requires careful handling.
- **Study notes:** Occlusion uses global device table (`dev->occlusion_queries`) with per-pool index indirection.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_query_pool.h`
- **Purpose:** Query pool struct declaration and cast helper.
- **Important symbols/config:** `struct kk_query_pool` fields (`bo`, `query_start`, `query_stride`, `oq_queries`), `kk_pool_oq_index_ptr`.
- **Dependencies:** Vulkan runtime query pool base, private headers.
- **Integration role:** Shared internal state for query operations and command emission.
- **Risks:** `query_start` multiplexes availability/data/occlusion index regions; layout coupling is tight.
- **Study notes:** `oq_queries` indicates remapped occlusion mode versus direct report storage mode.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_query_table.c`
- **Purpose:** Thread-safe fixed-capacity query index allocator/table with BO-backed values.
- **Important symbols/config:** `kk_query_table_init`, `kk_query_table_add/insert/remove`, `in_use` bitset as source of truth, duplicate-free compaction in free table.
- **Dependencies:** BO allocation helpers, mutex/bitset utils.
- **Integration role:** Shared allocator used by occlusion query infrastructure.
- **Risks:** No resize support (`assert(table->bo == NULL)` in grow path); exhaustion returns OOM-style errors.
- **Study notes:** Free-table may contain duplicates by design; allocation correctness relies on `in_use` checks.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_query_table.h`
- **Purpose:** Query table API and struct definition.
- **Important symbols/config:** `max_alloc`, `next_query`, `free_count`, `bo`, `in_use`, `free_table`.
- **Dependencies:** BO header, bitset, mutex.
- **Integration role:** Interface contract used by query pool and device query resources.
- **Risks:** Commented invariants are important; typo (`Memoery`) only cosmetic.
- **Study notes:** Explicitly documents `in_use` as authoritative over `free_table` hints.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_queue.c`
- **Purpose:** Queue init/submit/finish implementation and submission bridging to Metal command buffers/events.
- **Important symbols/config:** `kk_queue_submit`, wait/signal timeline event encoding, command-buffer replay via `vk_cmd_queue_execute`, fence chaining through `queue->wait_fence`, global priority validation.
- **Dependencies:** encoder subsystem, command buffer resource release, sync timeline objects, Metal queue/event APIs.
- **Integration role:** Final execution path for recorded Vulkan commands onto Metal queues.
- **Risks:** TODO notes resource release timing for reused command buffers; incorrect fence chaining can break inter-submit ordering.
- **Study notes:** Uses separate `main` and `pre_gfx` queues to avoid breaking render encoders when pre-processing is needed.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_queue.h`
- **Purpose:** Queue object definition and init/finish APIs.
- **Important symbols/config:** `struct kk_queue` with `main`/`pre_gfx` Metal queues and `wait_fence`.
- **Dependencies:** `vk_queue.h`, Metal types, private constants.
- **Integration role:** Stores per-VkQueue execution resources used by submit path.
- **Risks:** Lifetime correctness of retained `wait_fence` and dual queue handles is essential.
- **Study notes:** Comment highlights design choice: one queue per command buffer flow to reduce locking.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_sampler.c`
- **Purpose:** Sampler creation/destruction plus Vulkan→Metal sampler state packing, including YCbCr multi-plane sampler handling and custom border metadata.
- **Important symbols/config:** `pack_sampler_info`, `kk_sampler_create`, `kk_CreateSampler`, `is_border_color_custom`; LOD/border info stored in descriptor-side fields (`lod_*_fp16`, `custom_border`).
- **Dependencies:** sampler heap manager (`kk_sampler_heap_add/remove`), Metal sampler descriptor APIs, Vulkan format/sampler helpers.
- **Integration role:** Allocates scarce sampler-table entries and prepares sideband data consumed by descriptor lowering/runtime sampling paths.
- **Risks:** Sampler heap pressure is explicitly noted (limited entries); border color and YCbCr filter-plane branching can desync if descriptor interpretation changes.
- **Study notes:** Unnormalized-coordinate workaround forces W-address mode to clamp-to-edge for Metal validation compliance.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_sampler.h`
- **Purpose:** Sampler object structure definition.
- **Important symbols/config:** `struct kk_sampler` (`vk_sampler`, border metadata, per-plane hw handles, fp16 LOD fields).
- **Dependencies:** device/physical/private headers, Vulkan sampler/ycbcr headers.
- **Integration role:** Runtime object consumed by descriptor writing and sampler heap lifecycle.
- **Risks:** `planes[2]` assumes at most luminance/chroma split for reconstruction-filter feature path.
- **Study notes:** `has_border` and `custom_border` are key for shader-side border emulation paths.

