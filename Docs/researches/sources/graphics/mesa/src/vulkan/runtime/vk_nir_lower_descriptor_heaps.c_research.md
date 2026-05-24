# Research: sources/graphics/mesa/src/vulkan/runtime/vk_nir_lower_descriptor_heaps.c

Source group: `group-021830-e608be43ab6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_meta_draw_rects.c`
- **Purpose:** Meta-path helper for drawing screen-space rectangles/volumes in Vulkan runtime; defines fixed pipeline states, builds tiny NIR VS/GS, sets viewport/scissor, builds transient vertex buffers, and issues `CmdDraw`.
- **Important symbols/config:** `vk_meta_draw_rects_vi_state`, `vk_meta_draw_rects_ia_state` (`VK_PRIMITIVE_TOPOLOGY_META_RECT_LIST_MESA`), `vk_meta_draw_rects_vs_state`; `vk_meta_draw_rects_vs_nir()` and `vk_meta_draw_rects_gs_nir()`; `setup_viewport_scissor()`, `create_vertex_buffer()`, `vk_meta_draw_volume()`, `vk_meta_draw_rects()`.
- **Dependencies:** `vk_meta_private.h`, command buffer/pool/device runtime types, Vulkan dispatch table calls (`CmdSetViewport`, `CmdSetScissor`, `CmdBindVertexBuffers`, `CmdDraw`), NIR builder APIs.
- **Integration role:** Core utility used by other meta operations that need rectangle fills/layered draws without full app pipelines.
- **Risks:** `zmax` accumulation uses `fminf` (same as `zmin`) which looks suspicious for min/max tracking; local `rect_vb_size_B` in `vk_meta_draw_rects()` (`6*3*sizeof(float)`) disagrees with actual vertex layout (`6*4*sizeof(float)`), so batching limit can be overestimated; error handling is TODO-only (silent early return on allocation/map failure).
- **Study notes:** Track the coordinate normalization path (`pixel -> scale -> NDC`) and the `layer = instance_id + per-vertex layer` convention; verify whether GS path is required only for drivers lacking direct layer export from VS.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_meta_object_list.c`
- **Purpose:** Small ownership container for Vulkan meta-created objects; supports init/reset/finish and centralized destruction by object type.
- **Important symbols/config:** `vk_meta_destroy_object()` switch over `VkObjectType`; `vk_meta_object_list_init/reset/finish`.
- **Dependencies:** `vk_device` dispatch table destroy entrypoints, `util_dynarray`.
- **Integration role:** Lets meta code register temporary objects and tear all of them down safely in one place.
- **Risks:** Unsupported object types hit `UNREACHABLE`; duplicates/stale pointers in the list would cause double-destroy/UAF behavior.
- **Study notes:** Destruction is dispatched through core table, so this is driver-agnostic as long as object type coverage stays in sync with objects meta code may allocate.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_meta_object_list.h`
- **Purpose:** Public interface for the meta object list utility.
- **Important symbols/config:** `struct vk_meta_object_list { util_dynarray arr; }`; inline add helpers `vk_meta_object_list_add_obj()` and `vk_meta_object_list_add_handle()`.
- **Dependencies:** `vk_object.h` handle-to-base conversion, `util/u_dynarray.h`.
- **Integration role:** Included by meta subsystems that need scoped cleanup of Vulkan objects.
- **Risks:** `vk_meta_object_list_add_handle()` trusts incoming `obj_type`/handle pairing (debug assertions catch mismatches only in assert builds).
- **Study notes:** API is minimal by design: append + reset/finish, no deduplication or thread-safety semantics.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_meta_private.h`
- **Purpose:** Internal meta-runtime declarations and inline helpers shared across meta source files.
- **Important symbols/config:** External draw-rect pipeline state declarations; NIR shader builders; `vk_meta_rendering_info_copy()`; view-type helpers `vk_image_sampled_view_type()`, `vk_image_render_view_type()`, `vk_image_storage_view_type()`.
- **Dependencies:** `vk_image.h`, `vk_meta.h`, GLSL type headers.
- **Integration role:** Centralizes common meta behavior (especially image view typing and rendering-info copying).
- **Risks:** Helper behavior is policy-sensitive (notably 3D image render view mapping to 2D/2D array); callers must pass coherent layer counts/image types.
- **Study notes:** Useful anchor for understanding how meta code interprets image dimensionality differently for sampled/render/storage usage.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_nir.c`
- **Purpose:** Vulkan SPIR-V → NIR front-end pipeline plus cleanup/normalization passes before backend compilation.
- **Important symbols/config:** `vk_spirv_version()`, `spirv_nir_debug()` logging callback, `nir_vk_is_not_xfb_output()` dead-var filter, `vk_spirv_to_nir()` main conversion path.
- **Dependencies:** SPIR-V/NIR compiler components (`spirv_to_nir`, NIR passes), `vk_physical_device_get_spirv_capabilities()`, descriptor size/alignment properties from physical device, Vulkan logging helpers.
- **Integration role:** Common compilation entry used by runtime pipeline creation; shapes IR into expected form for later Vulkan/NIR lowering passes.
- **Risks:** XFB filtering logic is nuanced and easy to regress for array-of-block outputs; debug private-data type assumptions rely on runtime object layout conventions.
- **Study notes:** The pass order is intentional (initializer lowering, inlining, dead-var cleanup, clip/cull merge, XFB gather). Preserve order when modifying.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_nir.h`
- **Purpose:** Header for Vulkan NIR conversion helpers.
- **Important symbols/config:** Decls for `vk_spirv_version`, `nir_vk_is_not_xfb_output`, `vk_spirv_to_nir`.
- **Dependencies:** NIR/Vulkan core types, shader stage enums.
- **Integration role:** Shared API consumed by runtime compilation code.
- **Risks:** Callers must provide coherent `spirv_options`/`nir_options` and stage/entrypoint pairing; interface does not enforce this.
- **Study notes:** Good starting point to locate all callsites feeding SPIR-V into Mesa Vulkan runtime.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_nir_convert_ycbcr.c`
- **Purpose:** NIR lowering for Vulkan YCbCr sampling: per-plane sampling, coordinate adjustment, swizzle/mapping, and optional YCbCr→RGB conversion.
- **Important symbols/config:** `nir_convert_ycbcr_to_rgb()`, `lower_ycbcr_tex_instr()`, `nir_vk_lower_ycbcr_tex()`; helpers for range/model matrices, implicit chroma downsample coords, plane tex instruction cloning.
- **Dependencies:** `vk_format` + YCbCr metadata, conversion state (`vk_ycbcr_conversion_state`), NIR builder/tex IR, `util/u_ycbcr.h` coefficient helpers.
- **Integration role:** Shader-lowering stage that implements Vulkan sampler-YCbCr semantics in IR rather than fixed-function hardware assumptions.
- **Risks:** If descriptor deref array index is non-constant in certain paths, lowering may bail out; correctness depends on format plane metadata and swizzle tables; TODO notes texture-size fetch could be optimized.
- **Study notes:** Component order is intentionally remapped (`Cr-Y-Cb` intermediate) before final conversion/mapping; verify this against Vulkan spec language when debugging color errors.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_nir_convert_ycbcr.h`
- **Purpose:** API contract for YCbCr NIR conversion/lowering.
- **Important symbols/config:** `VK_NIR_YCBCR_SET_IMMUTABLE_SAMPLERS` sentinel, callback typedef `nir_vk_ycbcr_conversion_lookup_cb`, `nir_vk_lower_ycbcr_tex()`.
- **Dependencies:** NIR defs, Vulkan core enums.
- **Integration role:** Lets frontends provide descriptor-to-conversion lookup logic while reusing common lowering implementation.
- **Risks:** Callback must be consistent with descriptor indexing model; wrong set/binding interpretation yields silent sampling/conversion bugs.
- **Study notes:** Header documents embedded-sampler path explicitly; important for immutable sampler handling.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_nir_lower_descriptor_heaps.c`
- **Purpose:** Major lowering pass that rewrites descriptor accesses to descriptor-heap based addressing/offsets (including push/indirect/shader-record sources), and gathers embedded sampler states.
- **Important symbols/config:** `vk_hash_descriptor_heap_mappings()` (BLAKE3 cache key materialization); `vk_build_descriptor_heap_offset()` and `vk_build_descriptor_heap_address()`; `lower_heaps_tex/image/intrin`; top-level `vk_nir_lower_descriptor_heaps()`.
- **Dependencies:** NIR IR mutation APIs, Vulkan `VkDescriptorSetAndBindingMapping*EXT` structs, `vk_sampler_state_init`, hash table + ralloc utilities.
- **Integration role:** Bridges high-level descriptor derefs and VK_EXT descriptor mapping model to backend-friendly heap offsets/addresses.
- **Risks:** Many source-specific offset/stride calculations are correctness-critical; partial-lowering fallbacks depend on IR shape assumptions; embedded sampler output allocation lacks explicit OOM handling; non-uniform propagation is opt-in for shader-record-index edge case only.
- **Study notes:** Distinguish three classes: descriptor-offset mappings, direct address mappings, and push/resource-heap data special-cases. The pass rewrites both texture/image instructions and descriptor intrinsics.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_nir_lower_descriptor_heaps.h`
- **Purpose:** Public helpers/options for descriptor-heap lowering and mapping lookup.
- **Important symbols/config:** `vk_descriptor_heap_mapping()` linear search matcher; `vk_descriptor_heap_embedded_sampler()`; `struct vk_sampler_state_array`; options bit `lower_shader_record_index_to_non_uniform`; `vk_nir_lower_descriptor_heaps()`.
- **Dependencies:** NIR types, Vulkan core, BLAKE3 utility.
- **Integration role:** Shared interface between pipeline compilation code and lowering implementation.
- **Risks:** Mapping lookup is O(mappingCount) per query; correctness depends on non-overlapping/consistent mapping ranges and `resourceMask` flags.
- **Study notes:** `end_binding` overflow guard is explicit; good detail to preserve when refactoring range math.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_object.c`
- **Purpose:** Core Vulkan object-base lifecycle/allocation utilities, private-data-slot implementation, and common entrypoints for `VK_EXT_private_data`.
- **Important symbols/config:** `vk_object_base_init/finish/recycle`, object alloc/free helpers, `vk_private_data_slot_create/destroy`, `vk_object_base_set/get_private_data`, common entrypoint wrappers, `vk_object_base_name()`.
- **Dependencies:** alloc helpers (`vk_alloc2`, `vk_free2`), sparse arrays, hash tables/ralloc, instance/device structs, Vulkan entrypoint glue.
- **Integration role:** Foundational runtime layer used by nearly all object types; standardizes handle bookkeeping and private data storage.
- **Risks:** Swapchain/surface private-data workaround relies on handle-as-pointer assumptions; `vk_object_base_recycle()` is device-oriented (not instance-oriented); lazy `object_name` creation has no synchronization.
- **Study notes:** Private data for swapchain/surface is special-cased due ownership outside driver; this is a key portability workaround path.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_object.h`
- **Purpose:** Defines `vk_object_base`, handle-cast macros, and object/private-data APIs.
- **Important symbols/config:** `struct vk_object_base` fields (`type`, `client_visible`, parent pointers, sparse private data, debug name); `VK_DEFINE_HANDLE_CASTS`, `VK_DEFINE_NONDISP_HANDLE_CASTS`, `VK_FROM_HANDLE`.
- **Dependencies:** Vulkan ICD headers, sparse array utility, C11 threads/types.
- **Integration role:** Type-safety and lifecycle contract layer for Vulkan handles across runtime.
- **Risks:** Safety checks are mostly assert-based; misuse in release builds can still corrupt state.
- **Study notes:** Macros enforce base-at-offsetof-0 layout, which many runtime patterns depend on.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_physical_device.c`
- **Purpose:** Common physical-device initialization and compatibility implementations for legacy Vulkan query entrypoints via `...2` dispatch methods.
- **Important symbols/config:** `vk_physical_device_init/finish`; common wrappers for features/properties/memory/format/image format/sparse format/queue family queries; time domains; descriptor size query.
- **Dependencies:** physical-device dispatch table, extension/property tables, `vk_outarray`, stack-array macros, timestamp helper.
- **Integration role:** Shared runtime scaffolding so drivers only need to provide core `...2` dispatch behavior plus supported tables.
- **Risks:** Some wrappers copy output structs regardless of downstream error paths (caller-visible undefined contents possible if underlying call fails); device layers enumeration behavior is intentionally minimal.
- **Study notes:** Good reference for how Mesa normalizes old Vulkan 1.0 entrypoints onto modern `Vk*2` APIs.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_physical_device.h`
- **Purpose:** Base struct and API for Mesa Vulkan physical-device objects.
- **Important symbols/config:** `struct vk_physical_device` (supported extensions/features/properties, dispatch table, disk cache, WSI, sync-type list, pipeline-cache import ops); init/finish declarations; SPIR-V capability query.
- **Dependencies:** dispatch/extensions/object/feature/property headers, SPIR-V capability types, util list.
- **Integration role:** Central contract between instance-level enumeration and device creation/pipeline compilation paths.
- **Risks:** Several fields are driver-populated and nullable; misuse without null checks can propagate runtime faults.
- **Study notes:** The sync-type and pipeline-cache import ops arrays encode policy order, not just capability presence; ordering matters for behavior.

