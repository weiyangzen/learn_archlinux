# Research: sources/graphics/mesa/src/amd/vulkan/radv_host_image_copy.c

Source group: `group-020770-e6b903cd5122`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_dgc.c`
- **Purpose:** Implements RADV support for `VK_EXT_device_generated_commands`, including preprocess memory layout, generated indirect command streams, and indirect execution set (IES) lifecycle.
- **Important symbols/config:** `MAX_SEQUENCES_PER_IB`, `radv_dgc_use_preamble()`, `dgc_cmdbuf_layout`, `radv_dgc_params`, large NIR packet emit helpers (`dgc_emit_*`), `build_dgc_prepare_shader()`, `radv_prepare_dgc()`, `radv_Create/DestroyIndirectCommandsLayoutEXT`, `radv_Create/Destroy/UpdateIndirectExecutionSet*`.
- **Dependencies:** RADV meta pipeline path (`radv_meta_*`), NIR builder (`nir_builder`), shader metadata/user SGPR plumbing, Vulkan DGC structs (`vk_device_generated_commands.h`), SQTT/RGP markers (`ac_rgp.h`), command stream packet constants.
- **Integration role:** Central bridge from app-provided DGC layout + stream data to executable GPU IB(s) for GFX/ACE queues; also exposes Vulkan entrypoints for DGC memory requirements, preprocess, layout objects, and execution set updates.
- **Risks:** Very high complexity in offset/stride/alignment math (preamble/trailer/tail/IB chaining), multiple queue-specific execution paths, and dynamic packet emission branches; regressions are likely around sequence-count edge cases, task shader ACE split, and push constant/descriptor SGPR wiring.
- **Study notes:** Read in this order: layout sizing (`radv_get_sequence_size*`, `get_dgc_cmdbuf_layout`) -> parameter packing (`radv_prepare_dgc*`) -> NIR emission (`dgc_emit_one_sequence_*`) -> Vulkan entrypoints. Track how `dgc_info` bit flags gate almost every branch.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_dgc.h`
- **Purpose:** Declares RADV DGC public driver-side interfaces and the two core objects: indirect command layout and indirect execution set.
- **Important symbols/config:** `struct radv_indirect_command_layout` (push constant masks/offsets + cached meta pipeline), `struct radv_indirect_execution_set` (BO, VA, stride, precomputed compute metadata flags), helper APIs for cmdbuf offsets/sizes/trailers and preprocess.
- **Dependencies:** `vk_indirect_command_layout`, Vulkan handle-cast macros, shader stage enums, RADV constants.
- **Integration role:** Contract between DGC implementation (`radv_dgc.c`) and the rest of RADV command buffer/entrypoint code.
- **Risks:** Header exposes low-level layout fields that must stay tightly consistent with packing logic in `.c`; any struct drift can silently break generated command decoding.
- **Study notes:** Map each declared helper to its `.c` implementation; this header is thin but structurally critical.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_drirc_gen.py`
- **Purpose:** Build-time generator/validator for RADV drirc options (debug/perf/features/misc) and their C-facing names.
- **Important symbols/config:** `declare_options()` with grouped `DrircBool/Int/String`; notable knobs include DCC toggles, RT emulation, GFX12 HiZ workaround selector, shader-version override fields.
- **Dependencies:** External `drirc_gen` Python module (imported via `--import-path`), CLI args for source/header output and validation file.
- **Integration role:** Single source of truth for runtime-config option schema consumed by generated drirc source/header.
- **Risks:** Option name/`c_name` mismatches and range mistakes can create hard-to-debug config behavior changes; generator relies on external module availability and stable API.
- **Study notes:** Compare generated outputs when adding/changing options; keep option semantics aligned with corresponding RADV runtime checks.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_event.c`
- **Purpose:** Implements Vulkan event object creation/destruction and host-side set/reset/status APIs for RADV.
- **Important symbols/config:** `radv_create_event()`, `radv_destroy_event()`, Vulkan entrypoints `radv_Create/Destroy/Get/Set/ResetEvent`; BO domain selection toggled by `VK_EVENT_CREATE_DEVICE_ONLY_BIT`.
- **Dependencies:** BO allocation/mapping (`radv_bo_create`, `radv_buffer_map`), Vulkan object alloc helpers, RMV logging hooks.
- **Integration role:** Synchronization primitive backend with per-event BO storage and optional CPU mapping.
- **Risks:** `Get/Set/Reset` dereference `event->map` directly; for device-only events this depends on higher-level/spec-valid usage to avoid invalid host access.
- **Study notes:** Verify call paths around device-only events and whether host operations are filtered before reaching these entrypoints.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_event.h`
- **Purpose:** Declares `radv_event` object layout and internal event creation API.
- **Important symbols/config:** `struct radv_event { base, bo, map }`, non-dispatch handle casts, `radv_create_event(...)`.
- **Dependencies:** winsys BO types, Vulkan object base.
- **Integration role:** Shared type contract between event implementation and other RADV modules.
- **Risks:** Minimal by itself; correctness depends on consistent lifetime/map invariants enforced in `.c`.
- **Study notes:** Use with `radv_event.c` as a pair; no standalone behavior here.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_formats.c`
- **Purpose:** Core Vulkan format capability engine for RADV: format feature bits, image/buffer format properties, DRM modifiers, external memory compatibility, sparse format properties, clear-color packing, and DCC format compatibility.
- **Important symbols/config:** `radv_physical_device_get_format_properties()`, `radv_GetPhysicalDeviceFormatProperties2`, `radv_get_image_format_properties()`, `radv_GetPhysicalDeviceImageFormatProperties2`, modifier helpers, sparse helpers, `radv_format_pack_clear_color()`, `radv_dcc_formats_compatible()`.
- **Dependencies:** `ac_formats`/addrlib helpers, Vulkan format utilities, Android external memory path, video encode/decode flags, per-GFX-level hardware quirks.
- **Integration role:** Authoritative source for advertised format support and constraints used by image/buffer creation and external memory interop.
- **Risks:** Large branch surface with many hardware/version exceptions; small logic mistakes can mis-advertise support. One suspicious line: `props->maxExtent.height = MIN2(props->maxExtent.width, max_height);` appears width/height-mixed.
- **Study notes:** Audit by feature family (sampling/storage/color/depth/modifier/external/sparse) rather than top-to-bottom; keep a matrix by `gfx_level` and extension toggles.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_formats.h`
- **Purpose:** Inline format translation utilities and public declarations used by format/property code.
- **Important symbols/config:** `radv_format_to_pipe_format()` special-cases packed 10x6/12x4 formats, `radv_format_description()`, non-void channel helper, swizzle composition, `vk_format_is_96bit()`, `vk_format_no_srgb()`.
- **Dependencies:** Vulkan format helpers, Gallium util format metadata, AMD family enums.
- **Integration role:** Shared low-level format conversion layer used broadly in RADV.
- **Risks:** Inline mappings are foundational; bad remaps cascade into feature reporting, descriptor encoding, and clear/pack behavior.
- **Study notes:** Keep this aligned with new Vulkan formats and pipe-format support additions.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_host_image_copy.c`
- **Purpose:** Implements host image copy entrypoints (`CopyImageToMemoryEXT`, `CopyMemoryToImageEXT`, `CopyImageToImageEXT`) and host layout transition stub for RADV.
- **Important symbols/config:** `radv_get_surface_copy_region()`, texel/block scaling via aspect-aware format selection, addrlib surface copy calls, `VK_HOST_IMAGE_COPY_MEMCPY_BIT` handling.
- **Dependencies:** image binding host pointers, `ac_surface_copy_*` helpers, Vulkan format/block geometry utilities, RADV image metadata.
- **Integration role:** CPU-side transfer path for host image copy workflows when images are host-mapped.
- **Risks:** `CopyImageToImageEXT` uses full-image heap staging (`malloc(src_image->size)`) per region/aspect; high memory overhead and potential OOM/perf cliffs for large images.
- **Study notes:** Focus on region pitch/extent conversion correctness and aspect-splitting behavior; the TODO in image-to-image path marks a clear optimization target.

