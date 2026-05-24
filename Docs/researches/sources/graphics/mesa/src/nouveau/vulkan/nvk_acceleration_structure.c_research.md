# Research: sources/graphics/mesa/src/nouveau/vulkan/nvk_acceleration_structure.c

Source group: `group-021703-91ea08faa554`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/vulkan/meson.build`
- **Purpose:** Build definition for NVK (Nouveau Vulkan) driver objects, generated sources, CL kernels, shared ICD library, and optional tests.
- **Important symbols/config:** `nvk_files`, `nvkcl_files`, `nvk_entrypoints` (generated from Vulkan XML), `nvkcl_spv` + `nvkcl` (OpenCL-to-SPIR-V then bindgen), `nvk_deps`, `with_platform_android` gate for `nvk_android.c`, ICD JSON generation with API version `1.4`.
- **Dependencies:** Vulkan runtime/util/WSI deps, Nouveau/NVIDIA headers, NIR/NAK/NIL internals, `prog_mesa_clc`, `prog_vtn_bindgen2`, Python generators.
- **Integration role:** Produces `libnvk` (static), then `libvulkan_nouveau` (shared ICD), installs runtime manifest, and injects dev ICD via `VK_DRIVER_FILES`.
- **Risks:** Generated-code tooling or XML drift can break build/runtime ABI; fixed ICD API version may need upkeep; Android-specific path excluded off-Android.
- **Study notes:** Track generator scripts (`vk_entrypoints_gen`, `vk_icd_gen`) and CL pipeline (`nvk_query.cl`, `nvk_copy_indirect.cl`) when debugging startup/entrypoint issues.

## `sources/graphics/mesa/src/nouveau/vulkan/nvk_acceleration_structure.c`
- **Purpose:** Implements acceleration-structure capture-descriptor entrypoint stub.
- **Important symbols/config:** `nvk_GetAccelerationStructureOpaqueCaptureDescriptorDataEXT` always returns `VK_SUCCESS`.
- **Dependencies:** `nvk_entrypoints.h`.
- **Integration role:** Satisfies Vulkan entrypoint presence for extension surface area.
- **Risks:** Returns success without populating `pData`; can mislead apps expecting real capture/replay payload.
- **Study notes:** Verify extension exposure/feature bits elsewhere to ensure behavior is consistent with advertised support.

## `sources/graphics/mesa/src/nouveau/vulkan/nvk_android.c`
- **Purpose:** Android WSI sync interop workaround for release-image signaling.
- **Important symbols/config:** `nvk_QueueSignalReleaseImageANDROID` forces `QueueWaitIdle`, sets `*pNativeFenceFd = -1`.
- **Dependencies:** `vk_android.h`, queue/device wrappers, dispatch table.
- **Integration role:** Prevents unsupported native fence export path from breaking Android composition paths.
- **Risks:** Global queue idle introduces major stalls; semantic degradation for consumers expecting sync FD.
- **Study notes:** Revisit once native fence capability exists or when running via layered EGL/Vulkan paths noted in comments.

## `sources/graphics/mesa/src/nouveau/vulkan/nvk_buffer.c`
- **Purpose:** Core Vulkan buffer lifecycle: creation, VA reservation, memory requirements/binding, sparse binds, and capture-address paths.
- **Important symbols/config:** `nvk_get_buffer_alignment`, `NVK_BUFFER_CREATE_CAPTURE_REPLAY_BITS`, `nvk_get_bda_replay_addr` (`pNext` parsing), `nvk_CreateBuffer`/`nvk_DestroyBuffer`, `nvk_BindBufferMemory2`, `nvk_queue_buffer_bind`, opaque capture descriptor/address getters.
- **Dependencies:** device/physical/memory abstractions, `vk_buffer` helpers, `nvkmd` VA APIs (`alloc_va`, `bind_mem`, `free`).
- **Integration role:** Bridges Vulkan buffer semantics to Nouveau memory manager and GPU VA model (normal + sparse + replay/fixed VA).
- **Risks:** Complex flag interactions (sparse/capture-replay/fixed addr); limited external-handle support (`OPAQUE_FD`, `DMA_BUF` only); debug-only assertions guard conflicting replay addresses.
- **Study notes:** Follow `nvkmd_va` ownership and sparse bind queue path when diagnosing address faults or replay issues.

## `sources/graphics/mesa/src/nouveau/vulkan/nvk_buffer.h`
- **Purpose:** Buffer type definition and helpers shared across NVK.
- **Important symbols/config:** `struct nvk_buffer` (`vk_buffer` + optional reserved `nvkmd_va*`), handle-cast macros, `nvk_buffer_addr_range`, `nvk_queue_buffer_bind` declaration.
- **Dependencies:** `nvk_private.h`, device-memory types, core `vk_buffer.h`.
- **Integration role:** Common ABI for command/copy/descriptor code to resolve buffer addresses and sparse VA state.
- **Risks:** Helper returns zero-range on null buffer, which can hide upstream state errors if unchecked.
- **Study notes:** Keep this in sync with `nvk_buffer.c` address semantics (`vk_buffer_address`/`vk_buffer_range`).

## `sources/graphics/mesa/src/nouveau/vulkan/nvk_buffer_view.c`
- **Purpose:** Buffer-view feature reporting and object creation/destruction across GPU generations.
- **Important symbols/config:** `nvk_get_buffer_format_features`, `nvk_CreateBufferView`, `nvk_DestroyBufferView`; EDB descriptor-cache path vs descriptor-table/SU-info paths (Kepler vs Maxwell+ behavior).
- **Dependencies:** NIL format capability queries, NVK format conversion, descriptor table/cache subsystems.
- **Integration role:** Converts Vulkan texel-buffer views into hardware descriptors consumed by shaders.
- **Risks:** Multiple architecture-specific descriptor paths increase regression surface; cleanup depends on correct `image_index` tracking.
- **Study notes:** Compare `nvk_use_edb_buffer_views()` conditions with hardware class checks during feature/debug triage.

## `sources/graphics/mesa/src/nouveau/vulkan/nvk_buffer_view.h`
- **Purpose:** Buffer-view structure and API declaration header.
- **Important symbols/config:** `nvk_get_buffer_format_features` declaration; `struct nvk_buffer_view` containing `desc`, `edb_desc`, and `su_info`; handle-cast macros.
- **Dependencies:** descriptor type definitions, `vk_buffer_view.h`.
- **Integration role:** Unifies per-view metadata used by descriptor programming for different GPU families.
- **Risks:** Mixed descriptor fields require callers to honor the same feature/path decisions made at creation time.
- **Study notes:** Cross-check with `nvk_cmd_*` shader binding code to see which descriptor field is consumed on each class.

## `sources/graphics/mesa/src/nouveau/vulkan/nvk_cmd_buffer.c`
- **Purpose:** Central command-buffer implementation: allocation/reset/destroy, pushbuf management, barriers, descriptor binding, push descriptors, and key Vulkan command entrypoints.
- **Important symbols/config:** `nvk_cmd_buffer_ops`, push memory flow (`nvk_cmd_buffer_new_push`, `flush_push`, indirect pushes), upload/QMD alloc helpers, barrier maps (`nvk_barrier_*`), `nvk_CmdPipelineBarrier2`, descriptor-buffer APIs, push constants, push-descriptor flushing.
- **Dependencies:** command pool/memory/QMD allocators, descriptor-set/layout machinery, shader/device/queue subsystems, Vulkan sync helpers, many class-specific push headers.
- **Integration role:** Orchestrates nearly all per-command recording state and translates Vulkan sync/resource binding into hardware methods.
- **Risks:** Barrier translation is complex and class-dependent; secondary command-buffer ownership/lifetime relies on Vulkan client correctness; legacy/hardware-specific cache invalidation paths are fragile.
- **Study notes:** Start with state structs (`gfx/cs descriptors`) then trace flush points (`EndCommandBuffer`, draw/dispatch paths) to understand when root data is materialized.

## `sources/graphics/mesa/src/nouveau/vulkan/nvk_cmd_buffer.h`
- **Purpose:** Defines command-buffer state model, root descriptor table layout, helper macros, and cross-file command-buffer APIs.
- **Important symbols/config:** `struct nvk_root_descriptor_table` (layout-sensitive), descriptor-state get/set macros with optional `flush_root`, render/graphics/compute state structs, `struct nvk_cmd_buffer`, `nvk_cmd_buffer_push` inline allocator, many exported helper prototypes.
- **Dependencies:** core NVK private types, cmd-pool/descriptors/images/shaders, `vk_command_buffer`, util dynarray.
- **Integration role:** Contract header that all command-recording modules (`cmd_*`) depend on for shared state mutation.
- **Risks:** Hardware/layout-sensitive offsets and padding are easy to break; macro-based mutation can hide side effects (immediate flush callbacks).
- **Study notes:** Treat `nvk_root_descriptor_offset` and push-table alignment comments as invariants when modifying descriptor-root fields.

## `sources/graphics/mesa/src/nouveau/vulkan/nvk_cmd_clear.c`
- **Purpose:** Implements attachment/image clear commands, including MME microcode helpers for clear iteration and window-clip control.
- **Important symbols/config:** `nvk_mme_clear`, `nvk_mme_update_window_clip`, `nvk_CmdClearAttachments`, `clear_image`, `nvk_CmdClearColorImage`, `nvk_CmdClearDepthStencilImage`.
- **Dependencies:** command buffer/rendering state, image/image-view setup, format helpers (`vk_format`, `util_format_pack_rgba`), MME infra.
- **Integration role:** Uses render-pass-like dynamic rendering and hardware clear methods to service Vulkan clear commands.
- **Risks:** Internal image-view/rendering path assumes successful transient setup; format fallback packing for unsupported color-target formats is subtle and format-dependent.
- **Study notes:** Validate clear behavior separately for layered rendering (`view_mask`) and depth/stencil aspects, especially packed formats.

## `sources/graphics/mesa/src/nouveau/vulkan/nvk_cmd_copy.c`
- **Purpose:** Implements buffer/image copy, fill, and update operations via DMA copy engine with format/aspect remapping.
- **Important symbols/config:** `nouveau_copy{,_buffer}`, `nouveau_copy_rect`, remap helpers (`insert/extract/copy_aspect`), `nvk_CmdCopyBuffer2`, `nvk_CmdCopyBufferToImage2`, `nvk_CmdCopyImageToBuffer2`, `nvk_CmdCopyImage2`, `nvk_cmd_fill_memory`, `nvk_CmdUpdateBuffer`.
- **Dependencies:** image/buffer layout helpers, NIL tiling/format data, extensive class-specific copy-method headers (`NV90B5`, `NVC1B5`, `NVCAB5`).
- **Integration role:** Core transfer backend for Vulkan copy/fill/update semantics across linear/blocklinear memory and depth-stencil packing quirks.
- **Risks:** Address/stride/tiling math is complex and class-gated; packed depth-stencil remap paths are high-risk for subtle corruption; unsupported formats hit `UNREACHABLE`.
- **Study notes:** Debug copies by first identifying source/dest plane/format path, then verify chosen remap and DMA class branch.

## `sources/graphics/mesa/src/nouveau/vulkan/nvk_cmd_dispatch.c`
- **Purpose:** Compute dispatch pipeline: queue init, compute state flush, QMD/root upload, direct/indirect dispatch, and invocation accounting via MME macros.
- **Important symbols/config:** `nvk_push_dispatch_state_init`, `nvk_cmd_buffer_begin_compute`, `nvk_cmd_flush_cs_qmd`, `nvk_CmdDispatchBase`, `nvk_CmdDispatchIndirect`, `nvk_cmd_dispatch_shader`, MME programs `NVK_MME_ADD_CS_INVOCATIONS` / `NVK_MME_DISPATCH_INDIRECT`.
- **Dependencies:** shader metadata (`nak_*` QMD helpers), descriptor/root table machinery, class-specific compute push headers, device heap/SLM management.
- **Integration role:** Converts Vulkan dispatch calls into hardware PCAS/QMD submissions with per-arch synchronization and descriptor-root wiring.
- **Risks:** Indirect-dispatch path has architecture-specific WFI/fifo quirks (including explicit TODO comment); correctness depends on precise QMD/root memory layout and cache behavior.
- **Study notes:** For dispatch bugs, inspect in order: descriptor flush, root/QMD upload, then final `SEND_PCAS*` emission path for the target compute class.

