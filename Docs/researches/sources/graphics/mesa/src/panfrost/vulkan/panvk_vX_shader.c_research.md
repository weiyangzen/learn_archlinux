# Research: sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_shader.c

Source group: `group-021751-d1962c216ee3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_shader.c`

**Purpose**
- Core PanVK shader pipeline unit for one GPU architecture family (`vX` via `PAN_ARCH`): NIR preprocessing/lowering, backend compilation, binary upload, shader object lifecycle, serialization/deserialization, executable introspection, and command-buffer shader binding.

**Important symbols / configuration**
- `FAU_WORD_COUNT` and FAU packing flow (`collect_push_constant`, `move_push_constant`, `lower_load_push_consts`): manages limited fast-access uniform space and remaps sysvals/push constants.
- System-value lowering: `panvk_lower_sysvals` plus `panvk_lower_load_vs_input`; replaces NIR intrinsics with PanVK sysval loads or immediates.
- Address format policy: `panvk_buffer_ubo_addr_format`, `panvk_buffer_ssbo_addr_format`, `panvk_get_spirv_options`; robust buffer behavior drives NIR address model.
- Main lowering pipeline: `panvk_preprocess_nir`, `panvk_lower_nir`, `panvk_lower_nir_io`; orders passes for descriptors, explicit IO, non-uniform access, shared memory, multiview, FS outputs, etc.
- Compile/upload path: `panvk_compile_shader` -> `panvk_compile_nir` -> `pan_shader_compile` -> `panvk_shader_upload`.
- Binary cache/transport: `panvk_shader_serialize`, `panvk_deserialize_shader`, variant-level desc-info (de)serialization.
- Runtime debug/executable APIs: `panvk_shader_get_executable_properties/statistics/internal_representations`.
- Global compile lock: `compiler_mutex`, gated by shader dump/NIR debug settings.
- Arch split points: many `#if PAN_ARCH < 9`, `>= 9`, `>= 10`, `>= 12` branches alter descriptor model, varying handling, non-uniform lowering, SPD/RSD programming.

**Dependencies**
- Heavy Mesa/Vulkan compiler stack: NIR (`nir_*`), SPIR-V-to-NIR, Panfrost compiler (`pan_*`, `bifrost_*`), Vulkan runtime glue (`vk_shader`, `vk_pipeline`, `vk_graphics_state`), blob serialization, mempools/descriptors.
- Relies on physical-device kernel properties (`gpu_id`, `shader_present`, `gpu_variant`) and enabled features (e.g., `nullDescriptor`).

**Integration role**
- Acts as the bridge from Vulkan shader compile requests (`vk_device_shader_ops`) to architecture-specific machine code and runtime descriptors.
- Feeds compiled shader state into command buffer binding (`panvk_cmd_bind_shaders`) and into pipeline executable tooling for diagnostics.
- Coordinates cross-stage data where possible (VS/FS varying layout reuse, static noperspective info).

**Risks / sharp edges**
- Pass ordering is critical; comments indicate known fragility (texture/descriptors/common flow duplication).
- Significant arch-conditional behavior increases regression surface across Mali generations.
- FAU budget assertions can fail with large sysval/push-constant usage.
- Multiview/non-uniform/workgroup-merging paths alter divergence assumptions and may be subtle to validate.
- Serialization compatibility depends on exact binary layout/version handling; overrun paths return incompatible-binary errors.

**Study notes**
- Trace one stage end-to-end: `compile_shaders` -> `panvk_compile_shader` -> `panvk_lower_nir` -> `panvk_compile_nir` -> `panvk_shader_upload`.
- Compare `PAN_ARCH < 9` vs `>= 9` code paths first; they split descriptor and program descriptor logic most strongly.
- Focus on push-constant/sysval remap and descriptor lowering contracts; these drive many downstream assumptions.
- Use executable IR/stat APIs as observability hooks when validating pass effects.

---

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_wsi.c`

**Purpose**
- Initializes and tears down PanVK’s WSI device integration for a physical device, and supplies proc lookup/capability callbacks used by common Mesa WSI code.

**Important symbols / configuration**
- `panvk_wsi_proc_addr`: routes function resolution through instance dispatch (`vk_instance_get_proc_addr_unchecked`).
- `panvk_can_present_on_device`: DRM-based policy for direct presentation; only `DRM_BUS_PLATFORM` is accepted, others expected to use PRIME blit path.
- `panvk_wsi_init`: calls `wsi_device_init`, enables `supports_modifiers`, installs `can_present_on_device`, wires `physical_device->vk.wsi_device`.
- `panvk_wsi_finish`: clears Vulkan-side pointer and calls `wsi_device_finish`.

**Dependencies**
- PanVK instance/physical-device types.
- Mesa WSI common layer (`wsi_common.h`) and Vulkan utility glue.
- DRM userspace API (`drmGetDevice2`, `drmFreeDevice`) for present-path gating.

**Integration role**
- Provides the per-physical-device WSI backend used by swapchain/presentation flows in the Vulkan runtime.
- Exposes platform-present policy into common WSI, affecting whether direct scanout/present is attempted.

**Risks / sharp edges**
- Presentation policy is intentionally narrow (platform-bus only); wrong assumptions about bus types can cause fallback/perf behavior differences.
- Depends on valid DRM fd and DRM query success; failure path returns non-presentable.

**Study notes**
- Check where `panvk_wsi_init/finish` are called in physical-device lifecycle.
- Validate expected behavior on PCI devices (should go through PRIME path per comment).

---

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_wsi.h`

**Purpose**
- Minimal public header for PanVK WSI lifecycle hooks.

**Important symbols / configuration**
- Declarations:
- `VkResult panvk_wsi_init(struct panvk_physical_device *physical_device);`
- `void panvk_wsi_finish(struct panvk_physical_device *physical_device);`

**Dependencies**
- Vulkan core type definitions and forward declaration of `panvk_physical_device`.

**Integration role**
- Shared contract used by physical-device init/teardown code to attach/detach WSI support.

**Risks / sharp edges**
- Very low complexity; correctness depends on matching lifecycle usage in implementation/callers.

**Study notes**
- Keep in sync with `panvk_wsi.c` signatures and physical-device lifecycle ordering.

