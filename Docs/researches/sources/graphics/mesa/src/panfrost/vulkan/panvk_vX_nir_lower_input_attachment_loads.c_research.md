# Research: sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_nir_lower_input_attachment_loads.c

Source group: `group-021750-168d2cbb61ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_cmd_meta.c`

- **Purpose:** Implements Vulkan “meta” command paths (blit/resolve/clear/copy/fill/update + attachment resolve) and wraps them with temporary compute/graphics state save/restore so helper passes do not corrupt user command-buffer state.
- **Important symbols/configuration:** `meta_compute_start/end`, `meta_gfx_start/end`; `copy_to_image_use_gfx_pipeline()` (forces graphics for AFBC or debug+small formats); `lower_copy_buffer_to_image()` and `lower_copy_image()` (depth/stencil split + barrier to avoid WAW races on interleaved DS); `panvk_per_arch(cmd_meta_resolve_attachments)`.
- **Dependencies:** `vk_meta_*` helpers, panvk descriptor/dirty-state tracking, `PAN_ARCH` branches (notably >=10 CSF instrumentation and conditional-render state handling), AFBC detection (`drm_is_afbc`), `panlib_fill*` precompiled compute fill kernels.
- **Integration role:** Sits between Vulkan entrypoints and shared `vk_meta` machinery; centralizes backend-safe state transitions for utility ops emitted during command recording.
- **Risks:** State restore correctness is critical (push sets, push constants, shader descriptors, dynamic state, occlusion, cond-render); recursion in lowering paths relies on “early out if lowered”; layout transition handler currently returns empty handler (stub behavior); barriers are narrowly targeted and correctness-sensitive.
- **Study notes:** Compare this file with command buffer dirty-bit consumers and descriptor flush timing; validate AFBC and DS interleaved cases in CTS-like transfer tests.

---

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_cmd_push_constant.c`

- **Purpose:** Packs per-stage push uniforms (sysvals + push constants + static FAU consts) into GPU memory and updates stage pointers; handles `CmdPushConstants2KHR`.
- **Important symbols/configuration:** `cmd_prepare_push_uniforms()` stage switch and dirty checks (`PUSH_UNIFORMS`, `VS_PUSH_UNIFORMS`, `FS_PUSH_UNIFORMS`); FAU packing order comment (“sysvals first, then user push constants”); `repeat_count` support for replicated uniform blocks.
- **Dependencies:** Shader metadata (`shader->fau.*`, `shader->info.*`), command allocator (`panvk_cmd_alloc_dev_mem`), device printf BO address in common sysvals.
- **Integration role:** Called during draw/dispatch preparation; translates Vulkan push-constant updates into hardware FAU layout expected by compiled shaders.
- **Risks:** Any mismatch between shader FAU encoding and runtime packing order breaks execution subtly; OOM path returns `VK_ERROR_OUT_OF_DEVICE_MEMORY`; relies on correct dirty-bit propagation from push-constant commands.
- **Study notes:** Cross-check with shader compilation FAU assignment and stage sysval structures to confirm stable ABI.

---

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_descriptor_set.c`

- **Purpose:** Implements descriptor pool/set lifecycle, descriptor writes/copies/templates, dynamic-buffer bookkeeping, inline uniform block handling, and flushing dirty descriptor memory.
- **Important symbols/configuration:** `write_*_desc()` family; `panvk_desc_pool_allocate_set()` variable descriptor count adjustments; host-only pool support (`VK_DESCRIPTOR_POOL_CREATE_HOST_ONLY_BIT_EXT`); `descriptor_set_flush()` dirty range tracking (`dirty_min/max`).
- **Dependencies:** Descriptor layout metadata (`panvk_descriptor_set_layout`), BO/vma heap allocators, architecture-specific packed descriptor formats, Vulkan template/update helpers.
- **Integration role:** Runtime descriptor backend for all pipeline/resource binding paths; feeds shader descriptor accesses lowered elsewhere.
- **Risks:** Descriptor stride/index math is correctness-critical; mutable descriptor copy rules rely on runtime type compatibility assert; dynamic buffer arrays must stay in sync with layout indices; host-only vs BO-backed pools have different flush semantics.
- **Study notes:** Trace `panvk_get_desc_stride()/panvk_get_desc_index()` usage end-to-end with NIR descriptor lowering to verify consistent addressing model.

---

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_descriptor_set_layout.c`

- **Purpose:** Builds descriptor set layout internal representation, immutable sampler metadata, hash identity, and support queries (`GetDescriptorSetLayoutSupport`).
- **Important symbols/configuration:** `is_texture/is_sampler`, `set_immutable_sampler()` (updates per-desc texture/sampler plane counts), `PANVK_MAX_DESCS_PER_SET`, mutable descriptor type validation helpers.
- **Dependencies:** Vulkan sorted binding utilities, YCbCr conversion state, descriptor stride helpers, BLAKE3 hashing.
- **Integration role:** Canonical layout description consumed by descriptor set allocation/writes and by shader descriptor-lowering logic.
- **Risks:** Variable descriptor count math for inline uniform blocks is easy to get wrong; mutable descriptor support is intentionally filtered to a subset of types; binding flags ordering assumptions depend on sorted binding data.
- **Study notes:** Compare layout hash inputs with pipeline-layout cache key usage to ensure no missing semantic fields.

---

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_device.c`

- **Purpose:** Creates/destroys logical device and core subsystems: dispatch tables, kmod device/vm, VA heaps, memory pools, meta/precomp caches, queues, debug/utrace, and architecture-specific resources.
- **Important symbols/configuration:** `panvk_per_arch(create_device)` long init sequence + structured unwind labels; `check_global_priority()` queue-family policy; VA reservation (`PANVK_VA_RESERVE_BOTTOM`), split fixed heap for capture/replay BDA.
- **Dependencies:** pan_kmod, vk_device framework, queue backends, meta device, precompiled shader cache, u_printf, optional CSF scoreboard setup for `PAN_ARCH >= 10`.
- **Integration role:** Root wiring point that configures all runtime services used by command, descriptor, shader, and query paths.
- **Risks:** Error-path ordering and partial cleanup are complex; arch-specific code paths diverge significantly (JM vs CSF); incorrect heap split/extended-range setup can break device addresses and replay features.
- **Study notes:** Review init/teardown symmetry and queue creation failure handling; verify command dispatch override logic for `PAN_ARCH <= 9` secondary-command behavior.

---

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_image_view.c`

- **Purpose:** Creates/destroys image views and emits hardware texture/storage descriptors (plus legacy storage attribute-buffer descriptors on pre-v9).
- **Important symbols/configuration:** `prepare_tex_descs()` (format/aspect/swizzle adjustments, plane iteration, optional storage descriptors), `create_ms_views()` for multisampled-render-to-single-sampled helper views, arch-specific alignment rules.
- **Dependencies:** pan texture emitters (`pan_sampled_texture_emit`, `pan_storage_texture_emit`), image format utilities, device memory pools, image plane metadata.
- **Integration role:** Supplies descriptor payloads consumed by descriptor writes and shader sampling/storage operations.
- **Risks:** Depth/stencil and multiplane remapping logic is subtle; driver-internal view format sanitation path differs from normal Vulkan init path; recursive destruction of `ms_views` must remain acyclic.
- **Study notes:** Validate plane/aspect mapping across YCbCr and planar depth/stencil cases; inspect storage descriptor generation constraints for compressed formats.

---

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_nir_lower_descriptors.c`

- **Purpose:** NIR pass that collects descriptor usage, builds descriptor copy maps/tables, and lowers Vulkan descriptor/resource intrinsics plus tex/image deref ops into backend-specific indices/addresses.
- **Important symbols/configuration:** `lower_desc_ctx`, `record_binding()`, `create_copy_table()`, `shader_desc_idx()`; major `PAN_ARCH < 9` vs `>=9` split in address formats and table strategy; robust-bounds behavior via `add_bounds_checks`.
- **Dependencies:** NIR builder/intrinsics APIs, pipeline robustness state, descriptor set layout internals, sysval loading helpers, hash table mapping of `(set,binding,subdesc)`.
- **Integration role:** Connects Vulkan descriptor semantics to executable shader IR conventions expected by Panfrost backends.
- **Risks:** Index/stride/subdescriptor math is high-risk; variable indexing with unknown bounds can over-conservatively copy descriptors; null-descriptor handling is incomplete on older arch paths (explicit TODO/assert contexts).
- **Study notes:** Study with generated shader descriptor info structs and command-time descriptor table upload path to confirm map encoding/consumption agreement.

---

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_nir_lower_input_attachment_loads.c`

- **Purpose:** Rewrites subpass input attachment loads into tile-buffer/local-read operations when possible, tracks input attachments read mask, then lowers remaining cases via generic NIR pass.
- **Important symbols/configuration:** `readonly_color_mask()` (detects read-only color attachments by comparing input map vs fragment outputs), `lower_input_attachment_load()` (color vs depth/stencil split, coherent flag propagation, fallback clone of original image load).
- **Dependencies:** NIR control-flow builders, pan tile intrinsics (`nir_load_tile_*_pan`), graphics pipeline state maps (`ial`/`cal`).
- **Integration role:** Optimizes fragment input attachment access toward tile memory paths, reducing general image-load overhead and enabling local-read behavior.
- **Risks:** Correctness depends on attachment index mapping and readonly detection; stencil path has arch-specific conversion handling; variable array ranges use conservative bitmasking logic.
- **Study notes:** Cross-check with dynamic rendering/local read feature behavior and fb-fetch semantics for coherent access.

---

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_physical_device.c`

- **Purpose:** Advertises device extensions, features, API version, and property limits/capabilities derived from architecture and kernel-reported hardware properties.
- **Important symbols/configuration:** `get_physical_device_extensions()`, `get_physical_device_features()`, `get_physical_device_properties()`; many `PAN_ARCH`-gated capabilities; compression capability probes; reserved descriptor/UBO constants.
- **Dependencies:** Vulkan common helpers, pan hardware property queries (`pan_props`, compression format query, subgroup size), instance flags, WSI conditionals.
- **Integration role:** Public capability contract for Vulkan app compatibility, CTS behavior, and feature gating in higher layers.
- **Risks:** Large capability matrix can drift from real backend support; duplicated/overlapping property assignments exist (e.g., some fields set twice) and should be kept intentional; incorrect gating can cause CTS regressions or app misbehavior.
- **Study notes:** Audit extension-feature-property consistency triad (if extension exposed, required feature/property fields should align) especially around descriptor indexing, robustness2, and Vulkan 1.4 claims.

---

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_precomp_cache.c`

- **Purpose:** Initializes/owns cache of built-in precompiled compute shaders and lazily materializes them into `panvk_shader` objects with thread-safe one-time upload.
- **Important symbols/configuration:** `precomp_cache_init/cleanup`, `precomp_cache_get()`, `panvk_get_precompiled_locked()` with atomic fast-path + mutex slow-path.
- **Dependencies:** bundled `libpan_shaders_default` binaries, shader-from-binary creation path, Vulkan shader object destruction.
- **Integration role:** Shared utility cache used by command meta/precomp helper paths to avoid repeated compile/upload overhead.
- **Risks:** Must only publish shader pointer after successful construction (`p_atomic_set` ordering assumption); cleanup must destroy only created entries.
- **Study notes:** Check callers for guaranteed valid `program` indices and fallback behavior if shader creation fails.

---

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_query_pool.c`

- **Purpose:** Implements query pool creation/reset/destroy and CPU-side result retrieval for occlusion, timestamp (arch>=10), and primitives-generated (arch>=10).
- **Important symbols/configuration:** `reports_per_query` per type/arch, dual memory allocations (`mem` for reports, `available_mem` for availability objects), timeout-based wait (`PANVK_QUERY_TIMEOUT`), result packing helpers for 32/64-bit and availability bit.
- **Dependencies:** device memory pools, query report structs/helpers, device status checking, timestamp metadata decode helpers.
- **Integration role:** Bridges GPU query writes with Vulkan `GetQueryPoolResults`, including wait/partial semantics.
- **Risks:** Busy-wait timeout policy can trigger device lost on long stalls; timestamp reduction logic depends on metadata encoding in last report slot; dataSize/stride assumptions rely on caller validity.
- **Study notes:** Validate query availability signaling differences between architectures and interaction with queue submission synchronization.

---

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_sampler.c`

- **Purpose:** Creates/destroys samplers and translates Vulkan sampler state into Mali packed descriptors, including YCbCr multi-plane sampler variants.
- **Important symbols/configuration:** translation helpers for mipmap/address/compare/reduction modes; `panvk_sampler_fill_desc()` with precision note about `round_to_nearest_even` and CTS issue; optional second descriptor plane for separate chroma filter reconstruction.
- **Dependencies:** pan encoder/format helpers, Vulkan sampler + YCbCr conversion metadata, arch-specific AFBC border-color reswizzle on v7.
- **Integration role:** Produces immutable runtime sampler descriptors consumed by descriptor-set writes and texture operations.
- **Risks:** Border-color and swizzle correctness is format-sensitive; YCbCr plane descriptor count must match descriptor layout expectations; anisotropy and reduction mode mapping must track hardware semantics.
- **Study notes:** Pair with descriptor-set layout `samplers_per_desc` logic and image-view plane handling to verify combined-image-sampler plane alignment.

