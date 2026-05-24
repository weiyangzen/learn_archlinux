# Research: sources/graphics/mesa/src/gallium/drivers/i915/i915_resource_texture.c

Source group: `group-021046-4635acae1086`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_resource_texture.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_resource_texture.c)
- **Purpose:** Texture resource creation, memory layout, mapping/unmapping, handle import/export for i915/i945 Gallium driver.
- **Important symbols/config:** `i915_texture_layout*` family (2D/3D/cube, i915 vs i945), `i9x5_special_layout` (scanout/shared fast paths), `i915_texture_offset`, `i915_texture_create`, `i915_texture_from_handle`, `i915_texture_transfer_map/unmap`.
- **Dependencies:** Gallium `pipe_resource/pipe_transfer`, util format helpers, i915 winsys buffer APIs (`buffer_create_tiled`, `buffer_map`, handle APIs), screen debug flags (`tiling`, `use_blitter`).
- **Integration role:** Produces `stride`, tiling mode, per-level/per-layer offsets consumed later by sampler/map state, framebuffer state, blits, and CPU transfers.
- **Risks:** Layout code is hardware-specific and brittle; 3D/cube offsets are non-linear; staging path is effectively disabled (`use_staging_texture = false`); debug block in `i915_texture_set_image_offset` references `x/y` names under `DEBUG_TEXTURES`.
- **Study notes:** Start from `i915_texture_create` decision tree (`force_untiled`, screen generation, bind flags), then trace how `image_offset[level][layer]` feeds `i915_texture_offset()`.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_screen.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_screen.c)
- **Purpose:** `pipe_screen` implementation: device identity, caps, format support, NIR policy, fence wrappers, screen creation/destruction.
- **Important symbols/config:** `i915_compiler_options`, `gallivm_nir_options`, `i915_finalize_nir`, `i915_init_shader_caps`, `i915_init_screen_caps`, `i915_is_format_supported`, `i915_screen_create`.
- **Dependencies:** NIR passes + `nir_to_tgsi`, draw module caps init, winsys PCI/aperture/fence/FD hooks, Mesa util memory/format helpers.
- **Integration role:** Central capability contract to Gallium frontends and shader pipeline; sets function pointers used by contexts/resources.
- **Risks:** Many caps are strict legacy limits; unsupported format/cap exposure errors can surface as app regressions; shader lowering assumptions are tightly coupled to TGSI backend constraints.
- **Study notes:** Read `i915_screen_create` first, then map each assigned callback to its source file.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_screen.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_screen.h)
- **Purpose:** Screen object definition and cast helper.
- **Important symbols/config:** `struct i915_screen` (`base`, `iws`, `is_i945`, debug flags `tiling/use_blitter`), `i915_screen()` inline cast.
- **Dependencies:** `pipe_screen` ABI and winsys forward declaration.
- **Integration role:** Shared state carrier from screen init into resource/state/surface paths.
- **Risks:** Debug flags materially change tiling and blit backend behavior; misuse can alter correctness/perf.
- **Study notes:** Keep this struct in sync with all places reading `is->debug` and `is->is_i945`.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_state.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_state.c)
- **Purpose:** Core CSO/state-object creation/bind/delete and Gallium context state callbacks.
- **Important symbols/config:** Translation helpers (`translate_wrap_mode`, filters), state creators (`i915_create_*_state`), shader creation (`i915_create_fs_state`, `i915_create_vs_state`), framebuffer/sampler-view binding, `i915_init_state_functions`.
- **Dependencies:** draw module, NIR->TGSI conversion, i915 fragment program compiler (`i915_translate_fragment_program`), surface creation helpers.
- **Integration role:** Converts Gallium API state into cached i915-specific packed fields and dirty bits (`I915_NEW_*`) for later emit atoms.
- **Risks:** Fragment shader path rejects non-flattened control flow; sampler view unbind trailing slots argument is ignored; only FS samplers are supported; several no-op stubs (`set_polygon_stipple`, `set_sample_mask`).
- **Study notes:** Track dirty-bit writes; this file is the main source of state-change triggers for derived/dynamic/immediate/static emit layers.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_state.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_state.h)
- **Purpose:** Declares tracked-state atom interface and exported state update/emit entry points.
- **Important symbols/config:** `struct i915_tracked_state {name, update, dirty}`, extern atom declarations (`i915_hw_*`, `i915_update_vertex_layout`), `i915_update_derived`, `i915_emit_hardware_state`.
- **Dependencies:** Shared by all state atom implementation units.
- **Integration role:** Defines the scheduling contract between dirty flags and atom update functions.
- **Risks:** Missing/incorrect `dirty` masks silently skip required hardware programming.
- **Study notes:** Use this as the index when tracing atom lifecycle.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_state_derived.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_state_derived.c)
- **Purpose:** Computes derived state, mainly hardware vertex layout based on VS outputs + FS inputs.
- **Important symbols/config:** `calculate_vertex_layout`, atom list `atoms[]`, `i915_update_derived`.
- **Dependencies:** draw attribute emit/find APIs, TGSI semantics, current rasterizer/FS/VS objects.
- **Integration role:** Bridges shader semantic requirements to `current.vertex_info` and sets `I915_NEW_VERTEX_FORMAT`.
- **Risks:** `TGSI_SEMANTIC_FACE` path is flagged broken due draw-module limitation; missing bound states are masked out in `i915_update_derived`, which can hide caller sequencing bugs.
- **Study notes:** Verify semantic mapping (`fs->texcoords[]`) and corresponding `EMIT_*` format decisions.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_state_dynamic.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_state_dynamic.c)
- **Purpose:** Builds/updates dynamic-state command words (stencil masks, blend color, scissor, etc.).
- **Important symbols/config:** `set_dynamic*`, upload atoms (`upload_MODES4`, `upload_BFO`, `upload_BLENDCOLOR`, `upload_IAB`, `upload_SCISSOR_RECT`, etc.), `i915_hw_dynamic`.
- **Dependencies:** Current high-level state objects plus packed register macros from `i915_reg.h`.
- **Integration role:** Converts dirty logical state into dirty dynamic dword slots for batch emission.
- **Risks:** Bit-level programming is fragile; dynamic-state caching relies on exact dword equality; comments mention hardware quirks at 4KB boundaries.
- **Study notes:** Cross-check each upload function’s `dirty` mask with producers in `i915_state.c`.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_state_emit.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_state_emit.c)
- **Purpose:** Validates buffer residency, computes required batch space, and emits all hardware state packets.
- **Important symbols/config:** `i915_validate_state`, `i915_emit_hardware_state`, `emit_*`/`validate_*` atom pairs, invariant command stream, flush handling.
- **Dependencies:** Batchbuffer/winsys relocation+validation APIs, `hardware_dirty` and per-domain dirty bitfields.
- **Integration role:** Final stage that serializes cached state into GPU command stream in correct order.
- **Risks:** Space calculation must exactly match emission count (`assert` checks this); ordering mistakes can cause GPU hangs or rendering corruption.
- **Study notes:** The `VALIDATE_ATOM`/`EMIT_ATOM` macros provide the atom pipeline map.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_state_fpc.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_state_fpc.c)
- **Purpose:** Minimal atom hooks for fragment-program constants/program dirty propagation.
- **Important symbols/config:** `i915_hw_constants`, `i915_hw_fs`.
- **Dependencies:** `I915_NEW_FS*` -> `I915_HW_*` dirty mapping.
- **Integration role:** Connects logical FS changes to emitter domains.
- **Risks:** Simple but critical; wrong mask means stale shader or constants on GPU.
- **Study notes:** Treat as glue layer, not transformation logic.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_state_immediate.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_state_immediate.c)
- **Purpose:** Computes immediate-state registers (`S0..S6`, `S7` mostly disabled) and tracks changed words.
- **Important symbols/config:** `set_immediate`, upload atoms (`upload_S0S1`, `upload_S2S4`, `upload_S5`, `upload_S6`), `i915_hw_immediate`.
- **Dependencies:** Current vertex format, VBO state, rasterizer/blend/depth state, framebuffer info.
- **Integration role:** Packs per-draw fixed-function state into `current.immediate[]`, later emitted via `LOAD_STATE_IMMEDIATE_1`.
- **Risks:** Blend/depth/stencil packing varies with framebuffer surface alpha semantics; forced dirty handling for VBO pointer updates is subtle.
- **Study notes:** Pair with `emit_immediate()` in `i915_state_emit.c` to understand actual packet layout.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_state_inlines.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_state_inlines.h)
- **Purpose:** Inline translation utilities from Gallium enums to i915 hardware enums + primitive vertex-count validator.
- **Important symbols/config:** `i915_translate_*` family, `i915_validate_vertices`.
- **Dependencies:** `pipe/p_defines.h`, i915 register constants.
- **Integration role:** Shared canonical mapping used across state creation/upload paths.
- **Risks:** Default fallbacks can mask invalid inputs; compare/shadow compare mapping is intentionally inverted for shadow behavior and easy to misuse.
- **Study notes:** Any new format/opcode support should start with this mapping layer.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_state_sampler.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_state_sampler.c)
- **Purpose:** Builds sampler state and map state for each enabled texture unit.
- **Important symbols/config:** `update_sampler`, `translate_texture_format`, `ms3_tiling_bits`, `update_map`, `update_samplers`, `i915_hw_samplers`.
- **Dependencies:** Bound sampler state + sampler views + texture metadata (`stride`, tiling, levels), format helpers.
- **Integration role:** Produces `current.sampler[unit]` and `current.texbuffer[unit]`, sets `I915_HW_SAMPLER|I915_HW_MAP`.
- **Risks:** Limited swizzle support (warns on unsupported combos), cube map wrap forced to edge clamp, LOD coupling between sampler/map state is easy to break.
- **Study notes:** Follow the min/max LOD logic comments; this is a key correctness area for mip selection.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_state_static.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_state_static.c)
- **Purpose:** Updates static destination-buffer state: color/depth buffer bindings, draw rect, dst buffer vars.
- **Important symbols/config:** `translate_format`, `translate_depth_format`, `update_framebuffer`, `update_dst_buf_vars`, atoms `i915_hw_framebuffer`, `i915_hw_dst_buf_vars`.
- **Dependencies:** Current framebuffer surfaces/textures, screen generation (`is_i945`), FS metadata (`writes_z`), flush dirty flags.
- **Integration role:** Supplies `current.cbuf_*`, `current.depth_*`, draw rect, and `dst_buf_vars` used in static packet emission.
- **Risks:** Offset workaround for large Y coordinates is special-case and alignment-sensitive; early-z enablement depends on multiple conditions and pipeline flushes.
- **Study notes:** Check how `I915_PIPELINE_FLUSH` and `I915_FLUSH_CACHE` are set when draw offset/early-z changes.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_surface.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_surface.c)
- **Purpose:** Surface object creation/destruction plus copy/blit/clear implementations (render path vs blitter path).
- **Important symbols/config:** `i915_create_surface(_custom)`, `i915_surface_copy_render`, `i915_surface_copy_blitter`, `i915_blit`, clear helpers, `i915_init_surface_functions`, color swizzle fixup table.
- **Dependencies:** util_blitter, i915 blit helpers (`i915_copy_blit`, `i915_fill_blit`), texture offsets/tiling, framebuffer/state save-restore.
- **Integration role:** Provides per-surface buffer flags and format swizzle metadata consumed by blend/output and static state.
- **Risks:** Only single render target path is fully exercised; stencil blit unsupported; format swizzle fixups are manual and format-limited.
- **Study notes:** Distinguish two backends selected by `screen->debug.use_blitter`; behavior and performance differ significantly.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_surface.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_surface.h)
- **Purpose:** Public surface API declarations for i915 driver internals.
- **Important symbols/config:** `i915_create_surface`, `i915_surface_destroy`, `i915_init_surface_functions`.
- **Dependencies:** Pipe context/resource/surface types.
- **Integration role:** Interface boundary used by context/state code.
- **Risks:** Header guard end comment says `I915_SCREEN_H` though guard is `I915_SURFACE_H` (cosmetic inconsistency).
- **Study notes:** Small header; useful as call-site index.

## [sources/graphics/mesa/src/gallium/drivers/i915/i915_winsys.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/i915_winsys.h)
- **Purpose:** Winsys abstraction contract between Gallium i915 driver and platform/backend implementation.
- **Important symbols/config:** buffer usage/type enums, tiling enum, flush flags, `i915_winsys_batchbuffer`, `struct i915_winsys` function table (batch, buffer, fence, aperture, fd, destroy).
- **Dependencies:** Implemented by winsys backend (e.g., DRM side), consumed across resource/state emit paths.
- **Integration role:** All GPU memory allocation, relocation, mapping, validation, and command submission flows through this interface.
- **Risks:** ABI drift with external tiling definitions is explicitly warned; function-table completeness/correctness is critical for runtime stability.
- **Study notes:** For debugging hangs/mapping issues, inspect winsys implementation of `validate_buffers`, reloc, and map/unmap semantics first.

## [sources/graphics/mesa/src/gallium/drivers/i915/meson.build](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/i915/meson.build)
- **Purpose:** Build manifest for Gallium i915 driver static library and dependency object.
- **Important symbols/config:** `files_i915` source list, `libi915 = static_library(...)`, `driver_i915 = declare_dependency(...)`, compile arg `-DGALLIUM_I915`.
- **Dependencies:** Includes common Mesa include dirs and deps (`idep_nir`, `idep_mesautil`), links with `libi915drm`.
- **Integration role:** Declares compilation/link inputs that wire this driver into larger Gallium build.
- **Risks:** Missing file list entries or wrong dep linkage causes partial driver build or symbol resolution failures.
- **Study notes:** Use this file as authoritative source membership list for repository-wide analysis scope.

