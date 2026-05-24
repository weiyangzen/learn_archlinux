# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_state_validate.c

Source group: `group-021088-a455c925255c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_resource.h`

**Purpose**
- Declares NVC0 resource/miptree interfaces and tiling helpers shared across resource creation, surface creation, transfer mapping, and framebuffer setup.

**Important symbols/configuration**
- `NVC0_RESOURCE_FLAG_VIDEO`: driver-private resource flag.
- Tile decode/size macros: `NVC0_TILE_MODE_*`, `NVC0_TILE_SHIFT_*`, `NVC0_TILE_SIZE_*`, `NVC0_TILE_SIZE_2D`, `NVC0_TILE_SIZE`.
- `nvc0_get_kind_generation(pscreen)`: returns kind generation `2` for chipset `>= 0x160`, else `0`.
- Core resource entry points: `nvc0_miptree_create`, `nvc0_miptree_get_handle`, `nvc0_miptree_surface_new`, transfer map/unmap, z-slice offset.

**Dependencies**
- Inherits NV50 resource layer via `nv50_resource.h`.
- Uses Gallium abstractions (`pipe_screen`, `pipe_resource`, `pipe_surface`, transfers).
- Depends on nouveau screen/device chipset info.

**Integration role**
- Forms the contract used by screen/context init to wire resource operations.
- Supplies layout math that downstream copy/clear/framebuffer code relies on for offsets and layer addressing.

**Risks**
- Tile macro misuse can silently corrupt addressing.
- Kind-generation split by chipset is coarse; any new HW class needs explicit audit.
- Transfer map/unmap correctness is critical for synchronization and coherent mapping behavior.

**Study notes**
- Trace callsites in `nvc0_surface.c` and framebuffer validation to see how `nvc0_mt_zslice_offset` and tiled-vs-linear paths are consumed.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_screen.c`

**Purpose**
- Implements NVC0 screen bring-up/teardown, hardware object/class selection, capability exposure, and low-level engine initialization commands.

**Important symbols/configuration**
- Format capability gate: `nvc0_screen_is_format_supported`.
- Capability initialization: `nvc0_init_shader_caps`, `nvc0_init_compute_caps`, `nvc0_init_screen_caps`.
- Screen lifecycle: `nvc0_screen_create`, `nvc0_screen_destroy`.
- Memory region management: `nvc0_screen_resize_text_area`, `nvc0_screen_resize_tls_area`.
- CB binding helper: `nvc0_screen_bind_cb_3d` (with serialization workaround on Maxwell+).
- Fence hooks: `nvc0_screen_fence_emit`, `nvc0_screen_fence_update`.
- TIC/TSC slot allocators: `nvc0_screen_tic_alloc`, `nvc0_screen_tsc_alloc`.
- Macro upload split: `nvc0_graph_set_macro` vs `tu102_graph_set_macro`.
- Hardware class tables for 3D/compute/M2MF/copy choose highest supported class at runtime.

**Dependencies**
- DRM/nouveau kernel uAPI and object classes (`nouveau_drm.h`, `nvif/class.h`).
- Gallium cap structs and format utilities.
- MME macro blobs (`com9097`, `com90c0`, `comc597`).
- Other NVC0 modules: context/resource/blitter/program/compute setup.

**Integration role**
- Central bootstrap for the driver: wires `pipe_screen` callbacks, creates engines/BOs, initializes default GPU state, publishes caps, and enables resource/video/query paths.
- Establishes shared memory regions (`text`, `tls`, `uniform_bo`, `txc`) consumed later by state validation and shader upload.

**Risks**
- Large hardware-specific register programming block contains many undocumented “magic” values.
- Class-based branching is broad; regressions can be architecture-specific and hard to detect.
- Failure-path correctness depends on partial init ordering and cleanup robustness.
- Serialization heuristics in CB rebind path indicate unresolved hazard conditions.

**Study notes**
- Read this alongside `nvc0_screen.h` and `nvc0_state_validate.c` to connect initial register defaults with later dirty-state re-emission.
- Track TU102+ macro packing difference (`size/3` return behavior) when auditing macro table edits.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_screen.h`

**Purpose**
- Defines screen-level constants, persistent state structures, and utility helpers for TIC/TSC lifecycle.

**Important symbols/configuration**
- Global limits: `NVC0_TIC_MAX_ENTRIES`, `NVC0_TSC_MAX_ENTRIES`, `NVC0_MAX_PIPE_CONSTBUFS`, `NVC0_MAX_VIEWPORTS`, `NVC0_MAX_IMAGES`, etc.
- `struct nvc0_graph_state`: cached HW-facing state snapshot used across context switches.
- `struct nvc0_screen`: owns engines, BOs, heaps, TIC/TSC/image tables, fence BO mapping, perf-query helpers, and CB binding cache.
- Format metadata structs: `nvc0_format`, `nvc0_vertex_format` and extern tables.
- Inline TIC/TSC unlock/free helpers manipulate lock bitmaps and slot tables.

**Dependencies**
- Nouveau core screen/fence/heap/mm types.
- NVC0 winsys/state object declarations.
- Gallium types for image views/query info.

**Integration role**
- Shared structural contract across `nvc0_screen.c`, state validation, shader state, and surface/blit code.
- Encodes resource ownership and synchronization points that all context code references.

**Risks**
- Bitmap-based TIC/TSC slot management is lightweight but easy to desynchronize on error paths.
- `save_state`/`cur_ctx` interaction means stale cached flags can affect cross-context restores if not fully dirtied.

**Study notes**
- Focus on how `nvc0_graph_state` fields map to `nvc0_state_validate.c` decisions (`flatshade`, `rasterizer_discard`, `tls_required`, etc.).

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_shader_state.c`

**Purpose**
- Validates and binds per-stage shader programs, updates derived context state (TLS needs, layer mode, TFB wiring), and emits stage-specific SP setup commands.

**Important symbols/configuration**
- Program lifecycle helpers: `nvc0_program_validate`, `nvc0_program_update_context_state`, `nvc0_program_sp_start_id`.
- Stage validators: `nvc0_vertprog_validate`, `nvc0_fragprog_validate`, `nvc0_tctlprog_validate`, `nvc0_tevlprog_validate`, `nvc0_gmtyprog_validate`, `nvc0_compprog_validate`.
- Fragment shader dynamic reupload triggers on `force_persample_interp`, `msaa`, and flatshade patching mode.
- `nvc0_layer_validate`: chooses layer source from last active geometry-producing stage.
- `nvc0_tfb_validate`: programs transform feedback layout/buffers and offset-query interaction.

**Dependencies**
- Program translation/upload subsystem (`nvc0_program_translate/upload/destroy`).
- Pushbuf macros and class-specific SP addressing paths (pre-GV100 vs GV100+).
- Query subsystem for TFB offset tracking.

**Integration role**
- Sits in 3D validation sequence to ensure current shaders are compiled/uploaded and compatible with active rasterizer/framebuffer modes.
- Bridges compiler outputs (`prog->hdr`, flags, tfb metadata) to hardware register programming.

**Risks**
- Shader binary patch/reupload triggers are subtle; missing one can cause stale interpolation/shading behavior.
- TLS residency tracking is bitmask-based and shared across stages; incorrect updates can break local memory use.
- TFB buffer “clean”/query synchronization can stall or miscompute append offsets if misordered.

**Study notes**
- Correlate with `validate_list_3d` ordering in `nvc0_state_validate.c`; many side effects depend on validator order.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_state.c`

**Purpose**
- Implements Gallium state object creation/binding and mutable state setters for blend/rasterizer/zsa, shaders, samplers/textures, constant buffers, images, SSBOs, globals, framebuffer/scissor/viewport/tess, vertex buffers, and transform feedback targets.

**Important symbols/configuration**
- CSO builders: `nvc0_blend_state_create`, `nvc0_rasterizer_state_create`, `nvc0_zsa_state_create`.
- Shader CSO creation for graphics/compute: `nvc0_sp_state_create`, `nvc0_cp_state_create`.
- Resource binding paths: `nvc0_set_constant_buffer`, `nvc0_set_sampler_views`, `nvc0_set_shader_images`, `nvc0_set_shader_buffers`, `nvc0_set_global_bindings`.
- TFB target management: `nvc0_set_transform_feedback_targets`.
- Registration hub: `nvc0_init_state_functions` assigns all `pipe_context` hooks and default state.

**Dependencies**
- Gallium/NIR/TGSI conversion APIs.
- Context resource tracking (`nouveau_bufctx_reset`, ref/unref helpers).
- Screen TIC/TSC alloc/free helpers and format/texture view utilities.

**Integration role**
- Primary front door for driver state mutation from Gallium.
- Converts API-level state into internal caches/dirty bits consumed later by `nvc0_state_validate.c`.

**Risks**
- Dirty-bit and bufctx reset correctness is critical; missing invalidation can produce stale bindings.
- Multiple coherent/non-coherent tracking masks (`textures_coherent`, `constbuf_coherent`, `vtxbufs_coherent`) are easy to diverge from resource flags.
- Compute-vs-3D dual paths increase chances of stage mixups.

**Study notes**
- Build a map of each setter to dirty flags (`NVC0_NEW_3D_*`, `NVC0_NEW_CP_*`) to reason about validation-trigger coverage.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_state_validate.c`

**Purpose**
- Executes ordered state validation for dirty 3D state, emitting hardware commands and managing cross-context state restore/synchronization.

**Important symbols/configuration**
- Framebuffer/sample location validators: `nvc0_validate_fb`, `validate_sample_locations` (GM200-specific encoding path).
- Fixed-function validators: blend/zsa/rasterizer/scissor/viewport/window rects/stipple/stencil.
- Shader-adjacent validators: clip planes, constbuf uploads, fb-read texture hookup, layer, TFB, driver const.
- Validation table: `validate_list_3d[]` defines execution order and dirty-bit dependencies.
- Core engine: `nvc0_state_validate`, wrapper `nvc0_state_validate_3d`.
- Context-switch restore: `nvc0_switch_pipe_context` forces broad revalidation and copies cached graph state.

**Dependencies**
- `nvc0_context` state caches and dirty flags.
- Pushbuf/bufctx fencing helpers.
- Program validation routines from shader-state module.

**Integration role**
- Central reconciliation loop between mutable CPU-side state and GPU register state.
- Ensures ordering constraints (e.g., framebuffer before zsa-fb fixups, shader before clip upload) are respected.

**Risks**
- Ordering in `validate_list_3d` is fragile; moving entries can create subtle regressions.
- Context switch path marks many masks `~0`; expensive but safer. Partial optimization here is high risk.
- Sample-location handling has architecture split and packed encoding logic that is error-prone.

**Study notes**
- Treat this file as the dependency graph for runtime correctness; inspect every dirty flag producer in `nvc0_state.c` against this table.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_stateobj.h`

**Purpose**
- Defines compact state object structures and packet-building macros for precompiled push command streams.

**Important symbols/configuration**
- Packet macros: `SB_BEGIN_3D`, `SB_IMMED_3D`, `SB_DATA`.
- CSO structs with fixed command storage: `nvc0_blend_stateobj`, `nvc0_rasterizer_stateobj`, `nvc0_zsa_stateobj`.
- Shared binding structs: `nvc0_constbuf`, `nvc0_vertex_element`, `nvc0_vertex_stateobj`, `nvc0_window_rect_stateobj`, `nvc0_so_target`.
- Inline cast helper: `nvc0_so_target`.

**Dependencies**
- Pipe state types and NV50 texture-state object definitions (`nv50_stateobj_tex.h`).

**Integration role**
- Backing layout for state creation code in `nvc0_state.c` and fast emission in validators.

**Risks**
- Fixed array sizes (`state[72]`, etc.) require strict bounds discipline; asserts exist but release behavior depends on build.
- Macro-level packet construction is concise but opaque during debugging.

**Study notes**
- Useful to inspect when adding new rasterizer/blend fields to ensure buffer size margins remain safe.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_surface.c`

**Purpose**
- Handles resource copy, clear, and blit operations using M2MF, 2D engine, or 3D pipeline, plus blitter object/context lifecycle.

**Important symbols/configuration**
- 2D format mapping/setup: `nvc0_2d_format`, `nvc0_2d_texture_set`.
- Copy path selection: `nvc0_resource_copy_region` chooses buffer-copy, M2MF rectangle copy, or 2D textured copy.
- Clear implementations: `nvc0_clear_render_target`, `nvc0_clear_depth_stencil`, `nvc0_clear_buffer` (+ push-based fallbacks).
- Blit dispatch: `nvc0_blit` decides 2D vs 3D based on formats/masks/MSAA/scaling/window-rect constraints.
- 3D blit staging: `nvc0_blitctx_pre_blit`, `nvc0_blitctx_prepare_state`, `nvc0_blit_3d`, `nvc0_blitctx_post_blit`.
- Blitter lifecycle/hooks: `nvc0_blitter_create/destroy`, `nvc0_blitctx_create/destroy`, `nvc0_init_surface_functions`.

**Dependencies**
- NIR builder for internally generated blit vertex shader.
- NV50 blit helper logic (`nv50_blit.h`) and format capability helpers.
- State validation and texture/sampler creation paths.
- Nouveau pushbuf/bufctx/resource fencing helpers.

**Integration role**
- Performance-critical data movement layer shared by GL/VK-like Gallium operations.
- Temporarily overrides core context state during 3D blit, then restores and re-dirties relevant state.

**Risks**
- 3D blit path mutates broad context state; restore bugs can leak into subsequent draws.
- 2D/3D path heuristics are complex and format-dependent; unsupported combinations can silently degrade or assert.
- Clear-buffer alignment and mixed fast-path/push-path behavior needs careful boundary handling.
- Synchronization between zeta/color reinterpretation and serialize markers is architecture-sensitive.

**Study notes**
- Audit around `nvc0_blitctx_pre_blit/post_blit` first for state-leak bugs.
- For correctness/perf issues, compare chosen path (`eng2d` vs `eng3d`) against format/msaa/scaling constraints in `nvc0_blit`.

