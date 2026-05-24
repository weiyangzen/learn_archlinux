# Research: sources/graphics/mesa/src/imagination/vulkan/pvr_csb_enum_helpers.h

Source group: `group-021445-6ec6fb24d312`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_spm.c`
- **Purpose:** Implements SPM (store/load around render barriers) architecture path: scratch size calculation, SPM load shader/PDS setup, EOT state generation, and background object state for re-loading stored tile/register data.
- **Important symbols/config:** `pvr_arch_spm_scratch_buffer_calc_required_size()`, `pvr_arch_device_init_spm_load_state()`, `pvr_arch_spm_init_eot_state()`, `pvr_arch_spm_init_bgobj_state()`, `pvr_spm_setup_pbe_state()`, `pvr_spm_setup_texture_state_words()`, `device->spm_load_state.*`.
- **Dependencies:** USC generator/compiler (`pvr_uscgen_spm_load_*`, `pvr_usc_eot`), PDS generators (`pvr_pds_*`), BO/suballocators (`pvr_bo_*`), texture state packer (`pvr_arch_pack_tex_state`), HW feature flags (`eight_output_registers`) and CSB pack macros.
- **Integration role:** Bridges render-pass HW setup (`hw_render`, sample count, tile buffers) with actual GPU-resident USC/PDS programs and PBE/texture descriptors used when storing at EOT and loading as background.
- **Risks:** Multiple hardcoded alignments (`16` TODO/FIXME), explicit unsupported path for 8-reg tile-buffer EOT (`assert + pvr_finishme`), assumptions about program data size/temps, and significant reliance on exact size/index matching between generated USC and PDS metadata.
- **Study notes:** Track SPM data layout progression via `next_scratch_buffer_addr`; confirm how `tile_buffers_count` drives both USC variant index and descriptor table layout; follow cleanup symmetry (`finish_spm_load_state`, per-render `pvr_spm_finish_*` in device cleanup).

## `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_tex_state.c`
- **Purpose:** Packs Vulkan texture/image view description into Rogue TEXSTATE words plus compiler metadata (`pck_info`).
- **Important symbols/config:** `pvr_arch_pack_tex_state()`, swizzle mapper `pvr_get_hw_swizzle()`, YUV chroma swap helper, `setup_pck_info()`, handling for `PVR_MEMLAYOUT_LINEAR/TWIDDLED/3DTWIDDLED`.
- **Dependencies:** Vulkan format helpers (`vk_format_*`, ycbcr info), device features (`tpu_image_state_v2`, `tpu_extended_integer_lookup`), CSB packing for TEXSTATE words, pipe swizzles and PCO pck format.
- **Integration role:** Core descriptor packing used by sampler/image/buffer-view paths and SPM texture descriptors; correctness here affects sampling, storage, depth/stencil aspect selection, and YCbCr behavior.
- **Risks:** Many format/layout/type combinations return `VK_ERROR_FORMAT_NOT_SUPPORTED`; subtle gamma/alpha handling for sRGB 2-component formats; DS aspect behavior is hardware-sensitive.
- **Study notes:** Verify caller-provided `info` fields (`mipmaps_present`, `array_size`, `flags`) because packer trusts them; map each `mem_layout + view_type` branch to expected hardware `textype`.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_blit.h`
- **Purpose:** Public blit/copy/resolve/clear interface declarations for command-buffer-level transfer and deferred-clear flows.
- **Important symbols/config:** `pvr_copy_or_resolve_*`, `pvr_copy_*_region_format`, `pvr_clear_attachments_render_init`, `pvr_bind_unbound_deferred_clear`.
- **Dependencies:** `pvr_cmd_buffer`, `pvr_image`, transfer command structs, Vulkan copy/clear structs.
- **Integration role:** Declares the API surface used by command buffer recording/execution paths to route image/buffer transfer operations.
- **Risks:** Header only; behavior/rules (format restrictions, synchronization expectations) are external to this file.
- **Study notes:** Pair with transfer command structures in `pvr_cmd_buffer.h` and implementation files for real constraints (resolve ops, flags semantics).

## `sources/graphics/mesa/src/imagination/vulkan/pvr_bo.c`
- **Purpose:** Implements BO lifecycle, optional BO tracking store, CPU map/unmap, and reusable suballocation system for GPU uploads.
- **Important symbols/config:** `pvr_bo_alloc/free`, `pvr_bo_suballocator_*`, `pvr_bo_suballoc/free`, `pvr_bo_store_*`, `pvr_bo_suballoc_get_map_addr()`, flags mapper `pvr_bo_alloc_to_winsys_flags()`.
- **Dependencies:** Winsys BO/VMA/heap ops, util RB-tree + mutexes, valgrind hooks, device allocator (`vk_alloc`), cache line size from device info.
- **Integration role:** Foundational memory allocator for USC/PDS/general uploads, descriptor pools, control streams, and many runtime subsystems.
- **Risks:** Refcount correctness is critical; suballocator cache behavior can hide stale-content assumptions unless `zero_on_alloc` is set; mapping/unmapping discipline affects valgrind tracking and potential host visibility bugs.
- **Study notes:** Trace thread safety boundaries (`allocator->mtx`, `bo_store->mutex`); inspect alignment policy (`max(align, slc_line)`), and understand when cached BO gets reused or freed.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_bo.h`
- **Purpose:** Declares BO/suballocator data structures, allocation flags, and APIs.
- **Important symbols/config:** `struct pvr_bo`, `struct pvr_suballocator`, `struct pvr_suballoc_bo`, `PVR_BO_ALLOC_FLAG_*`, BO store interfaces.
- **Dependencies:** winsys types, util list/mutex/macros, `pvr_types`.
- **Integration role:** Shared contract between memory management and all higher-level systems needing GPU-addressable memory.
- **Risks:** Intrusive list fields require caller discipline (remove before free); dynamic/static map expectations enforced mostly by implementation assertions.
- **Study notes:** Keep ownership model clear: plain BO refcounting vs suballoc wrapper lifetime.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_border.h`
- **Purpose:** Declares border color table structure and per-arch entry management API.
- **Important symbols/config:** table sizing macros, `struct pvr_border_color_table`, `pvr_arch_border_color_table_*`, `pvr_border_color_table_is_index_valid()`.
- **Dependencies:** sampler descriptor index limits from HW macros, bitset utility, BO/device/sampler forward declarations.
- **Integration role:** Centralized allocation/reuse of hardware border-color table entries for samplers using border addressing.
- **Risks:** Entry tracking correctness (bitset) is essential; invalid index reuse could corrupt sampling behavior across descriptors.
- **Study notes:** Implementation is elsewhere; map built-in vs custom entry ranges when reviewing sampler creation/update paths.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_buffer.h`
- **Purpose:** Defines Vulkan buffer and buffer-view wrapper structs for the driver.
- **Important symbols/config:** `struct pvr_buffer` (alignment, VMA, dev_addr), `struct pvr_buffer_view` (prepacked `image_state`), `PVR_BUFFER_MEMORY_PADDING_SIZE` (referenced in device logic), `PVR_BUFFER_VIEW_WIDTH`.
- **Dependencies:** Vulkan helper base structs (`vk_buffer`, `vk_buffer_view`), `pvr_common` descriptors.
- **Integration role:** Buffer objects feed descriptor writes, bind-memory flows, and device-address queries.
- **Risks:** Correctness depends on external bind/unbind and memory requirement calculations; view packing correctness relies on tex-state code.
- **Study notes:** Check how `image_state` for texel buffers is packed and consumed in descriptor updates.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_clear.h`
- **Purpose:** Declares static clear pipeline/program state and clear helper APIs for render and attachment clears.
- **Important symbols/config:** `struct pvr_device_static_clear_state`, PPP template structs, shader/program counts (`PVR_NUM_CLEAR_ATTACH_SHADERS`), VDM state sizing helper.
- **Dependencies:** CSB command definitions, device info features (`gs_rta_support`), PDS upload/program types.
- **Integration role:** Encapsulates prebuilt shaders/program metadata and templated state emission used by clear operations.
- **Risks:** Many packed-state offsets/constants must stay in sync with command encoding; multi-layer and RTA paths depend on feature-gated code.
- **Study notes:** Follow initialization and teardown functions to see what is persistent per-device vs per-command upload.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_cmd_buffer.h`
- **Purpose:** Defines command buffer internal model: draw/compute/transfer/event subcommands, dynamic render metadata, state tracking, deferred commands.
- **Important symbols/config:** `struct pvr_cmd_buffer`, `struct pvr_sub_cmd_*`, transfer structures, dirty state bitfields, `PVR_CHECK_COMMAND_BUFFER_BUILDING_STATE`, per-arch command-buffer hooks.
- **Dependencies:** framebuffer/render job/HW pass structs, descriptor state, common enums, util dynarray/list.
- **Integration role:** Central orchestration structure connecting API recording to backend emit paths and submission preparation.
- **Risks:** Large state surface; mismatch between dirty bits and actual emitted state can cause subtle rendering bugs; duplicated per-arch declarations in header increase maintenance risk.
- **Study notes:** Start from subcommand lifecycle (`start_sub_cmd/end_sub_cmd`) and how transfer/event commands interleave with graphics/compute.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_common.h`
- **Purpose:** Shared cross-module enums, limits, descriptor structs, and lightweight objects (events, descriptor state, PDS upload).
- **Important symbols/config:** memory layout enums, pipeline/stage/job enums, descriptor packed struct layouts with static asserts, `struct pvr_pds_upload`.
- **Dependencies:** HW defs, PCO metadata enums, Vulkan object/sync helpers.
- **Integration role:** Acts as a common ABI-like layer between compiler-facing descriptor metadata and driver runtime.
- **Risks:** Any struct layout change can break descriptor expectations in shaders/compiler; enum value assumptions (comments on zero values) are relied upon broadly.
- **Study notes:** Treat this as foundational schema; verify static asserts and metadata indices when extending descriptors.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_csb.c`
- **Purpose:** Implements control stream builder object lifecycle (`init`, `finish`, `bake`) for graphics/compute streams.
- **Important symbols/config:** `pvr_csb_init()`, `pvr_csb_finish()`, `pvr_csb_bake()`, handling for deferred graphics stream memory vs BO lists.
- **Dependencies:** BO management, util dynarray/list, device, debug assertions.
- **Integration role:** Owns temporary command stream assembly state and transfers finalized BO list to submission layer.
- **Risks:** Incorrect ownership transfer in `bake()` or finish paths can leak/free BOs incorrectly; deferred vs non-deferred stream type behavior must stay consistent.
- **Study notes:** Pair with arch-specific allocation/emit functions declared in header to understand full CS construction.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_csb.h`
- **Purpose:** Declares CSB type, relocation-marking protocol, command emit/pack macros, and per-arch CSB operations.
- **Important symbols/config:** `struct pvr_csb`, `enum pvr_cmd_stream_type`, relocation mark API (`set/clear`), `pvr_csb_emit` and raw packing helpers.
- **Dependencies:** generated command headers (`csbgen/rogue/*`), BO types, util list/dynarray.
- **Integration role:** Core encoding abstraction used across rendering/compute paths to serialize HW command streams safely across BO boundaries.
- **Risks:** Macro-heavy API is powerful but easy to misuse; relocation mark protocol violations may produce broken or wasteful stream extension behavior.
- **Study notes:** Understand relocation state machine comments; inspect users for correct mark/set/clear pairing around state updates.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_csb_enum_helpers.h`
- **Purpose:** Small conversion helpers between Vulkan/driver enums and Rogue CSB enum fields.
- **Important symbols/config:** sample-to-AA mode, ZLS format predicates, PBE source pos mapping, topology and index-type conversions.
- **Dependencies:** CSB enums, common driver enums, Vulkan enums.
- **Integration role:** Keeps command packing call sites cleaner and centralizes mapping assumptions.
- **Risks:** `UNREACHABLE`-based error strategy means unexpected enum values become hard failures; new Vulkan enum additions require maintenance here.
- **Study notes:** Verify assumptions where direct casts are used (`compare op`, `stencil op`) and that enum parity remains true.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_descriptor_set.c`
- **Purpose:** Implements descriptor set layout/pool/set creation, allocation/free/reset, and layout support query.
- **Important symbols/config:** descriptor size mapping (`pvr_descriptor_size()`), `pvr_CreateDescriptorSetLayout`, `pvr_CreateDescriptorPool`, `pvr_AllocateDescriptorSets`, `pvr_pool_alloc/free`.
- **Dependencies:** BO suballocator for pool backing memory, util VMA heap for in-pool suballocation, Vulkan descriptor helper framework, per-arch immutable sampler writer.
- **Integration role:** Converts Vulkan descriptor model into packed driver descriptor memory blobs addressable by shaders.
- **Risks:** Pool sizing depends on create info totals; dynamic descriptors are tracked separately and not allocated in pool blob; incorrect layout stride/offset metadata can corrupt shader bindings.
- **Study notes:** Follow immutable sampler handling and sorted-binding processing; check pool reset semantics (sets freed but pool BO retained).

## `sources/graphics/mesa/src/imagination/vulkan/pvr_descriptor_set.h`
- **Purpose:** Declares internal descriptor layout/pool/set structures and casts.
- **Important symbols/config:** `struct pvr_descriptor_set_layout_binding`, `struct pvr_descriptor_pool`, `struct pvr_descriptor_set`, `struct pvr_descriptor`.
- **Dependencies:** common descriptor packed structs and util VMA/list support.
- **Integration role:** Defines in-memory schema consumed by descriptor update and command binding code.
- **Risks:** Layout `offset/stride/dynamic_buffer_idx` correctness is critical; flexible array `dynamic_buffers[]` depends on accurate allocation sizing.
- **Study notes:** Use with `pvr_descriptor_set.c` to trace lifetime and memory ownership from pool to individual sets.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_device.c`
- **Purpose:** Large device-runtime implementation covering tile-buffer provisioning, memory alloc/map/bind APIs, event APIs, buffer APIs, generic GPU uploads, and render-state cleanup.
- **Important symbols/config:** `pvr_device_tile_buffer_ensure_cap()`, `pvr_AllocateMemory/FreeMemory/MapMemory2`, `pvr_bind_memory`, `pvr_gpu_upload*`, `pvr_render_state_cleanup`.
- **Dependencies:** winsys ops, BO/suballoc layer, image/buffer wrappers, render/SPM cleanup functions, Vulkan base helpers.
- **Integration role:** Core glue between Vulkan entrypoints and low-level winsys/device resources; also central upload helpers used by many subsystems.
- **Risks:** External memory import size/security checks are good but nuanced; map/unmap rules and reserve behavior (`VK_MEMORY_UNMAP_RESERVE_BIT_EXT`) depend on winsys correctness; several TODO/finishme paths indicate incomplete features (capture replay, sparse support).
- **Study notes:** For memory bugs, trace full chain: allocate -> bind -> use -> unbind/free; for render-state lifetime, inspect where `pvr_rstate_entry_add/remove` are called.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_device.h`
- **Purpose:** Declares `struct pvr_device` and device-level helpers/arch hooks.
- **Important symbols/config:** persistent suballocators, static program state (`spm_load_state`, clear/query/fence programs), tile buffer store, BO store pointer, border table pointer.
- **Dependencies:** common structs, BO/PDS/SPM/USC modules, Vulkan device base.
- **Integration role:** Central state container referenced nearly everywhere; header defines cross-module access contract.
- **Risks:** High coupling; initialization/teardown ordering errors can cascade across many embedded subsystems.
- **Study notes:** Map each embedded state block to its init/finish site in device creation/destruction code.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_dump_bo.c`
- **Purpose:** BO-specific wrapper around generic dump buffer context, handling temporary mapping and cleanup.
- **Important symbols/config:** `pvr_dump_bo_ctx_push()`, `pvr_dump_bo_ctx_pop()`, `bo_mapped_in_ctx` tracking.
- **Dependencies:** BO map/unmap API, dump framework, optional valgrind-aware unchanged map path.
- **Integration role:** Debug utility for safe introspection of BO contents without requiring callers to pre-map.
- **Risks:** Currently warns for BO >4GiB and does not support full dump path for that size.
- **Study notes:** Good reference for safe temporary map pattern with guaranteed unmap on failure paths.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_dump_bo.h`
- **Purpose:** Declares `pvr_dump_bo_ctx` and push/pop APIs.
- **Important symbols/config:** wrapper struct around `pvr_dump_buffer_ctx` plus device/bo ownership flags.
- **Dependencies:** dump framework and forward declarations for device/bo.
- **Integration role:** Interface used by debug/dump callers to operate directly on BOs.
- **Risks:** Minimal header; correctness depends on push/pop pairing by callers.
- **Study notes:** Keep usage strictly scoped to avoid leaving BO mapped unexpectedly.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_formats.c`
- **Purpose:** Implements format handling: clear-color packing, format support/features queries, swizzle helpers, image format property validation, and transfer PBE format property helpers.
- **Important symbols/config:** `pvr_get_hw_clear_color()`, `pvr_GetPhysicalDeviceFormatProperties2()`, `pvr_GetPhysicalDeviceImageFormatProperties2()`, `pvr_get_image_format_features2()`, `pvr_pbe_pixel_*` helpers.
- **Dependencies:** Vulkan format utilities, pipe/util format metadata, arch-specific accum/format helpers, device feature queries.
- **Integration role:** Governs what formats/usages are exposed and how data is encoded for hardware clear/transfer paths; directly influences API capability reporting and runtime correctness.
- **Risks:** Complex policy matrix (tiling/type/usage/feature) is error-prone; many paths rely on hardcoded allowlists and `UNREACHABLE`, so format extension work requires careful updates.
- **Study notes:** Separate “capability reporting” logic from “data packing” logic when reviewing; verify consistency between advertised features and tex/pbe runtime packers.

