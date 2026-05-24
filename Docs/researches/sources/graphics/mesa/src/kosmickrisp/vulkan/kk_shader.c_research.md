# Research: sources/graphics/mesa/src/kosmickrisp/vulkan/kk_shader.c

Source group: `group-021591-0b45af32278b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/graphics/mesa/src/kosmickrisp/vulkan/kk_shader.c

- **Purpose**: Central shader pipeline for Kosmickrisp Vulkan-on-Metal path: SPIR-V/NIR option setup, NIR lowering, MSL generation, Metal pipeline creation (compute/graphics), shader cache serialization/deserialization, and command-buffer shader binding.
- **Important symbols/configuration**:
  - Device shader ops: `kk_device_shader_ops` wires `get_nir_options`, `get_spirv_options`, `preprocess_nir`, `hash_state`, `compile`, `deserialize`, bind hooks.
  - Robustness: `rs_all_supported`, `rs_none`, `kk_buffer_addr_format(...)`, `KK_DEBUG(FORCE_ROBUSTNESS)`.
  - Key lowering functions: `kk_lower_nir`, `kk_lower_vs_vbo`, `kk_lower_vs`, `kk_lower_fs`, `kk_lower_fs_blend`.
  - Pipeline-state hashing: `kk_hash_graphics_state` with VS/FS keys and `nullDescriptor`.
  - Serialization: `kk_shader_serialize`, `kk_deserialize_shader`.
  - Metal compilation: `kk_compile_compute_pipeline`, `kk_compile_graphics_pipeline`, plus DS state via `kk_compile_ds_state`.
- **Dependencies**:
  - Heavy NIR/Mesa Vulkan stack (`nir_*`, `vk_*`, blend/format helpers).
  - Kosmickrisp translators/lowerings (`kk_nir_lower_*`, `nir_to_msl`, `mtl_bridge`).
  - Vulkan graphics pipeline state and descriptor layout structures.
- **Integration role**:
  - Acts as the bridge from Vulkan shader IR/state to executable Metal pipeline objects.
  - Couples shader compilation with render-pass/sample/depth-stencil metadata required later by command encoding.
  - Provides cacheable binary representation for pipeline cache flows.
- **Risks / fragility**:
  - Strict pass ordering requirements (comments mark load-bearing sequencing); reordering can silently break correctness.
  - Workaround-gated behavior (`disabled_workarounds` bits 4/5/7) may vary per device and is hard to validate.
  - Null fragment shader synthesis and VS-owned graphics metadata are nonstandard and easy to regress.
  - Manual string/memory ownership (ralloc/steal/free) and dual-stage serialization increase lifetime/overrun risk.
- **Study notes**:
  - Trace lifecycle: `compile` -> `kk_compile_shaders` -> per-stage `kk_compile_shader` -> Metal pipeline compile -> bind path.
  - Verify how dynamic depth/stencil switching in `kk_cmd_bind_graphics_shader` interacts with static DS in pipeline.
  - Cross-read `kk_nir_lower_descriptors.c`, `kk_nir_lower_textures.c`, `kk_nir_lower_multiview.c` for lowering contracts.

## sources/graphics/mesa/src/kosmickrisp/vulkan/kk_shader.h

- **Purpose**: Public/internal interface for shader objects and shader-related metadata consumed across compile/bind/cache paths.
- **Important symbols/configuration**:
  - `struct kk_shader_info`:
    - VS branch stores render-pipeline metadata, DS/stencil params, MSAA flags, and copied fragment MSL for graphics pipeline reconstruction.
    - CS branch stores local size.
  - `struct kk_pipeline_handles` wraps Metal handles (`gfx.handle`, `gfx.ds_handle`, or `cs`).
  - `struct kk_shader` combines `vk_shader` base + handles + info + MSL strings.
  - `kk_buffer_addr_format(...)` maps Vulkan robustness policy to NIR address formats.
- **Dependencies**:
  - Vulkan shader/pipeline cache interfaces.
  - Metal bridge types (`mtl_format`, `mtl_types` transitively).
- **Integration role**:
  - Defines binary-serialized shader metadata contract used by `kk_shader.c`.
  - Provides declarations for NIR lowering entry points used during compile.
- **Risks / fragility**:
  - `kk_shader_info` layout is serialization-sensitive; field changes require coordinated binary/version handling.
  - VS union member carrying fragment code is an architectural shortcut that can confuse ownership and stage separation.
- **Study notes**:
  - Treat this header as ABI-like for local shader cache.
  - Check where `binary_version` is managed to ensure forward-compat safety when struct evolves.

## sources/graphics/mesa/src/kosmickrisp/vulkan/kk_sync.c

- **Purpose**: Timeline sync implementation backed by Metal shared events, exposed through Mesa’s `vk_sync_type`.
- **Important symbols/configuration**:
  - Core ops: `kk_timeline_init/finish/signal/get_value/wait`.
  - Wait conversion logic: Vulkan absolute timeout nanoseconds -> relative milliseconds for Metal API.
  - `kk_sync_type` advertises timeline + CPU/GPU wait/signal capabilities.
- **Dependencies**:
  - `mtl_bridge` shared-event APIs.
  - Mesa `vk_sync` framework and `os_time_get_nano`.
- **Integration role**:
  - Provides synchronization primitive used by queue/device paths needing Vulkan timeline semantics on Metal.
- **Risks / fragility**:
  - Timeout rounding (`+1 ms` for remainder) may slightly overshoot caller expectations.
  - No explicit error handling for shared event allocation failure shown in init path.
  - `wait_many`, import/export sync FD/Win32 unsupported (NULL): feature surface intentionally limited.
- **Study notes**:
  - Compare behavior to other drivers (e.g., dzn-style timeout conversion noted in comments) for conformance expectations.

## sources/graphics/mesa/src/kosmickrisp/vulkan/kk_sync.h

- **Purpose**: Declares Kosmickrisp timeline sync object and exported sync type.
- **Important symbols/configuration**:
  - `struct kk_sync_timeline { struct vk_sync base; mtl_shared_event *mtl_handle; }`
  - `extern const struct vk_sync_type kk_sync_type;`
- **Dependencies**:
  - Metal type declarations and Vulkan sync framework headers.
- **Integration role**:
  - Shared type contract used by device/sync creation code to allocate and dispatch sync operations.
- **Risks / fragility**:
  - Header guard name (`KK_SYNC_TYPES_H`) differs from filename convention; harmless but easy to mismatch in refactors.
- **Study notes**:
  - Keep struct minimal; lifecycle and behavior are entirely in `kk_sync.c`.

## sources/graphics/mesa/src/kosmickrisp/vulkan/kk_wsi.c

- **Purpose**: WSI integration for Metal path: initializes Mesa WSI device hooks, resolves proc addresses, binds Metal drawables to Vulkan images, and sets present encoding callback.
- **Important symbols/configuration**:
  - Proc resolver chain: `kk_instance_get_proc_addr_unchecked` and `kk_wsi_proc_addr`.
  - Metal swapchain hooks:
    - `kk_bind_drawable_to_vkimage` assigns drawable texture to `kk_image` plane handle/resource ID.
    - `kk_encode_drawable_present` stores retained drawable on command buffer.
  - Queue hook: `kk_get_blit_queue` returns sole queue.
  - Init/teardown: `kk_init_wsi`, `kk_finish_wsi`.
- **Dependencies**:
  - Mesa WSI common (`wsi_device_init/finish`) and dispatch trampolines.
  - Internal image/cmd/device structures.
  - `mtl_bridge` drawable/texture APIs.
- **Integration role**:
  - Connects platform presentation objects to driver image resources and command submission flow.
  - Registers this driver as WSI backend through `pdev->vk.wsi_device`.
- **Risks / fragility**:
  - Assumes single-plane swapchain images (`assert(image->plane_count == 1)`).
  - Drawable lifetime correctness depends on retain/release discipline across encode/submit paths.
  - Single-queue assumption in `kk_get_blit_queue`.
- **Study notes**:
  - Follow drawable ownership from bind/present to command buffer completion to confirm no leaks/use-after-free.

## sources/graphics/mesa/src/kosmickrisp/vulkan/kk_wsi.h

- **Purpose**: Small WSI API surface for physical-device init/cleanup.
- **Important symbols/configuration**:
  - `VkResult kk_init_wsi(struct kk_physical_device *pdev);`
  - `void kk_finish_wsi(struct kk_physical_device *pdev);`
- **Dependencies**:
  - `kk_physical_device.h`.
- **Integration role**:
  - Entry points used during physical-device bring-up/shutdown.
- **Risks / fragility**:
  - Minimal; main risk sits in implementation and call ordering.
- **Study notes**:
  - Confirm init/finish symmetry at device lifecycle callsites.

## sources/graphics/mesa/src/kosmickrisp/vulkan/meson.build

- **Purpose**: Build graph for Kosmickrisp Vulkan driver libraries, generated entrypoints, and ICD manifests.
- **Important symbols/configuration**:
  - `libkk_device_dispatch_table` static lib + `link_whole` dependency (`idep_kk_device_dispatch_table`) to preserve weak overload resolution.
  - `kk_files` source list includes shader/sync/wsi units and all core driver modules.
  - `kk_entrypoints` custom target generates `kk_entrypoints.[hc]` from Vulkan XML.
  - `libkk` static library and `libvulkan_kosmickrisp` shared ICD library.
  - macOS link workaround: `-Wl,-undefined,dynamic_lookup`.
  - ICD JSON generation targets (`kosmickrisp_mesa_icd`, `kosmickrisp_mesa_devenv_icd`) and `VK_DRIVER_FILES` devenv export.
- **Dependencies**:
  - NIR, Mesa util/runtime, Vulkan runtime/util/wsi, Metal bridge, MSL/NIR tooling, shader header dep.
- **Integration role**:
  - Defines packaging and linkage strategy enabling runtime Vulkan loader discovery.
- **Risks / fragility**:
  - `link_whole` and weak symbol behavior are linker-sensitive; misconfiguration can cause missing dispatch symbols.
  - Hardcoded API version `1.3` in ICD generation must track driver support.
  - Platform-specific linker args may not generalize outside intended toolchains.
- **Study notes**:
  - If adding new shader/lowering modules, update `kk_files` and ensure deps include required ideps.
  - Validate generated ICD paths in both install and devenv flows.

