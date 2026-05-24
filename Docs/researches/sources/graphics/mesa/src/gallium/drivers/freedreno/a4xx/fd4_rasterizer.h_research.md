# Research: sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_rasterizer.h

Source group: `group-021040-9103c326e445`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_blend.c`
- **Purpose:** Builds A4xx HW blend state from Gallium `pipe_blend_state`.
- **Important symbols/config:** `blend_func()`, `fd4_blend_state_create()`, `rb_mrt[i].control/blend_control/buf_info`, `rb_fs_output`, `logicop_enable`, `independent_blend_enable`, dither flag.
- **Dependencies:** Gallium blend enums, `fd_blend_factor()`, A4xx register field macros, `util_logicop_reads_dest()`.
- **Integration role:** Installed via `pctx->create_blend_state` in context init; later consumed by `fd4_emit_state()` when emitting draw state.
- **Risks:** Invalid blend func falls back to `0`; many `READ_DEST_ENABLE` paths can affect bandwidth/perf; integer RT handling depends on later emit-time overrides.
- **Study notes:** Check interaction with `fd4_emit_state()` integer/no-alpha fixups to understand final RB control programming.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_blend.h`
- **Purpose:** Declares A4xx blend state object layout and create API.
- **Important symbols/config:** `struct fd4_blend_stateobj`, `rb_mrt[A4XX_MAX_RENDER_TARGETS]`, `rb_fs_output`, cast helper `fd4_blend_stateobj()`.
- **Dependencies:** Gallium `pipe_*` headers, `freedreno_util.h` for target count/constants.
- **Integration role:** Shared contract between state creation and state emission code.
- **Risks:** Cast helper is unchecked; assumes caller passes correct base type.
- **Study notes:** Useful map for which precomputed blend registers are cached per MRT.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_compute.c`
- **Purpose:** Implements compute pipeline programming and grid launch on A4xx.
- **Important symbols/config:** `cs_program_emit()`, `fd4_launch_grid()`, `fd4_compute_init()`, `CP_EXEC_CS`/`CP_EXEC_CS_INDIRECT`, `HLSQ_CL_*` sysval wiring.
- **Dependencies:** IR3 shader variants/info, `fd4_emit_cs_state()`, `fd4_emit_cs_consts()`, global binding BO tracking, ring packet macros.
- **Integration role:** Hooks `ctx->launch_grid` and compute state create/delete callbacks for Gallium compute dispatch.
- **Risks:** Hardcoded magic values (`XXX`), defaulting `work_dim` to 3, preload-length heuristic assumptions, manual reloc workaround for global buffers.
- **Study notes:** Validate sysval constant IDs against IR3 driver param allocation; indirect dispatch path requires cache flush + WFI ordering correctness.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_compute.h`
- **Purpose:** Minimal declaration for compute init entrypoint.
- **Important symbols/config:** `fd4_compute_init(struct pipe_context *pctx)`.
- **Dependencies:** `pipe/p_context.h`.
- **Integration role:** Included by context init to install compute hooks.
- **Risks:** None beyond standard init ordering.
- **Study notes:** Pure wiring header.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_context.c`
- **Purpose:** Creates/destroys A4xx context and wires subsystem init.
- **Important symbols/config:** `fd4_context_create()`, `fd4_context_destroy()`, private BOs (`vs_pvt_mem`, `fs_pvt_mem`, `vsc_size_mem`), border color uploader, sampler swizzle defaults.
- **Dependencies:** draw/compute/gmem/texture/program/emit/query modules, common freedreno context helpers.
- **Integration role:** Central assembly point for all A4xx driver function pointers and per-context resources.
- **Risks:** Returns `NULL` for compute-only contexts; partial init failure cleanup relies on downstream behavior; fixed BO sizes are heuristic.
- **Study notes:** Follow lifecycle with `fd_context_init()` and query init to understand ownership boundaries.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_context.h`
- **Purpose:** Defines A4xx-specific context extension over generic `fd_context`.
- **Important symbols/config:** ASTC workaround bitmasks, per-stage sampler swizzle arrays, private memory BOs, `last_key` storage.
- **Dependencies:** `freedreno_context.h`, IR3 shader key definitions, upload manager.
- **Integration role:** Shared mutable state for texture/workaround logic and emit paths.
- **Risks:** Fixed-size sampler arrays assume 16 slots; casting helper is unchecked.
- **Study notes:** Key fields (`*astc_srgb`, `*sampler_swizzles`) are consumed in draw/compute key generation.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_draw.c`
- **Purpose:** Implements draw submission flow (regular + binning pass).
- **Important symbols/config:** `draw_impl()`, `fd4_draw_vbo()`, `fd4_draw_vbos()`, primtype mapping, shader-key assembly including ASTC/TG4 workaround flags.
- **Dependencies:** program cache lookup, emit-state routines, rasterizer state, IR3 shader info, batch ringbuffers.
- **Integration role:** Main 3D draw entry from Gallium into A4xx command stream generation.
- **Risks:** Mutates draw count via `u_trim_pipe_prim`; toggles color pipe for rasterizer discard via register RMW; dual-pass state divergence can hide bugs.
- **Study notes:** Compare dirty-bit handling between first pass and binning pass (`FD_DIRTY_BLEND` masked in binning).

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_draw.h`
- **Purpose:** Inline helpers for A4xx draw packet encoding and dispatch.
- **Important symbols/config:** `DRAW4()`, `fd4_draw()`, `fd4_draw_emit()`, handling of indexed/non-indexed/indirect draws, draw patching hooks.
- **Dependencies:** batch patch list, resource reloc helpers, format index-size conversion.
- **Integration role:** Low-level packet emission used by draw and GMEM resolve/restore paths.
- **Risks:** Uses deferred visibility patching for some packets; indirect draw packet fields are easy to misprogram.
- **Study notes:** `emit_marker()` usage helps post-mortem lockup triangulation.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_emit.c`
- **Purpose:** Core state emission for graphics/compute: constants, textures, SSBOs, images, restore defaults, vertex fetch setup.
- **Important symbols/config:** `fd4_emit_state()`, `fd4_emit_vertex_bufs()`, `emit_textures()`, `emit_ssbos()`, `fd4_emit_cs_state()`, `fd4_emit_restore()`.
- **Dependencies:** IR3 const emit helpers, format helpers, texture/image/zsa/rasterizer/program modules, upload manager, query enable hook.
- **Integration role:** Central command stream serializer for dirty state; called before draws/dispatches and at batch restore points.
- **Risks:** Many hardware-specific `XXX`/unknown registers; complex workaround paths (ASTC sRGB duplication, TG4 integer remap); ordering hazards with cache invalidates/WFI.
- **Study notes:** This is the highest-value file for understanding A4xx state model and runtime workaround layering.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_emit.h`
- **Purpose:** Declares emit APIs and `fd4_emit` aggregate used across draw/program paths.
- **Important symbols/config:** `struct fd4_emit` (key, dirty flags, pass flags, cached variants), `fd4_emit_get_vp()/get_fp()`.
- **Dependencies:** `fd4_program.h`, `freedreno_context.h`, IR3/Gallium structs.
- **Integration role:** Shared state carrier across emission stages; avoids repeated lookups.
- **Risks:** Manual cache invalidation (`emit->vs/fs = NULL`) required when key changes.
- **Study notes:** Read with `fd4_program_emit()` to see how fields drive register programming decisions.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_format.c`
- **Purpose:** Defines Gallium-format to A4xx format/swap mappings and conversion helpers.
- **Important symbols/config:** `formats[]` table, `fd4_pipe2vtx/tex/color/swap/depth`, `fd4_tex_swiz()`.
- **Dependencies:** Gallium format metadata (`util_format_*`) and A4xx enums/macros.
- **Integration role:** Fundamental translation layer used by texture, render target, vertex, depth, image, and screen capability checks.
- **Risks:** Unsupported formats silently map to NONE/default; large static table correctness is critical.
- **Study notes:** Depth mapping and swizzle composition are key for Z/S and stencil-sampling correctness.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_format.h`
- **Purpose:** Exposes format translation API for A4xx driver.
- **Important symbols/config:** declarations for pipe->HW format/swap/depth/swizzle conversion.
- **Dependencies:** `fd4_hw.h`, `freedreno_util.h`.
- **Integration role:** Included across most A4xx modules.
- **Risks:** Header guard name (`FD4_UTIL_H_`) is generic; potential collision in broader tree.
- **Study notes:** API surface is small; behavior lives entirely in `fd4_format.c`.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_gmem.c`
- **Purpose:** Implements tiled GMEM/sysmem rendering orchestration, restore/resolve, and binning control.
- **Important symbols/config:** `emit_mrt()`, `use_hw_binning()`, tile lifecycle hooks (`fd4_emit_tile_*`), `patch_draws()`, `emit_mem2gmem_surf()/emit_gmem2mem_surf()`.
- **Dependencies:** draw/emit/program modules, framebuffer resources, batch GMEM state, VSC pipe buffers.
- **Integration role:** Core tiler path: prepares per-tile state, executes binning, handles GMEM<->system transfers.
- **Risks:** Heavy use of magic register values; many format special-cases (Z32F_S8); binning/scissor workaround can impact perf/correctness.
- **Study notes:** Study alongside batch tiling framework to understand when each hook fires and how visibility patching is consumed.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_gmem.h`
- **Purpose:** Declares GMEM init hook.
- **Important symbols/config:** `fd4_gmem_init()`.
- **Dependencies:** `pipe/p_context.h`.
- **Integration role:** Context creation wiring.
- **Risks:** None.
- **Study notes:** Thin entrypoint header.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_image.c`
- **Purpose:** Emits image load/store state by translating Gallium image views into both texture and SSBO descriptors.
- **Important symbols/config:** `translate_image()`, `emit_image_tex()`, `emit_image_ssbo()`, `fd4_emit_images()`, stage block maps `texsb[]/imgsb[]`.
- **Dependencies:** resource layout helpers, format translation, texture target mapping, IR3 image-to-tex mapping.
- **Integration role:** Called from graphics/compute emit paths when image state dirty.
- **Risks:** Buffer-image size split across WIDTH/HEIGHT fields; 3D single-layer special-case changes type to 2D; relies on variant mapping consistency.
- **Study notes:** Important for understanding combined UAV/sampler model on A4xx (`imageLoad` via sampler, `imageStore` via SSBO).

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_image.h`
- **Purpose:** Declares image emission API.
- **Important symbols/config:** `fd4_emit_images(...)`.
- **Dependencies:** `freedreno_context.h`, IR3 variant forward declaration.
- **Integration role:** Used by emit module for FS/CS image binding.
- **Risks:** None.
- **Study notes:** API intentionally minimal.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_program.c`
- **Purpose:** Programs shader stages/linkage/registers and manages program-state cache objects.
- **Important symbols/config:** `fd4_program_emit()`, `setup_stages()`, `fd4_emit_shader()`, `fd4_program_create/destroy()`, cache funcs.
- **Dependencies:** IR3 shader metadata/linker/cache, emit key/state, format helpers for MRT typing.
- **Integration role:** Converts selected IR3 variants into full HLSQ/SP/VPC/RB register programming per draw pass.
- **Risks:** Internal instruction-memory partition heuristics; many reg-field assumptions and `XXX` values; binning-pass dummy FS path sensitive to linkage/state.
- **Study notes:** Critical file for shader interface details: sysvals, varying interpolation, MRT regids, sprite replacement, flat shading behavior.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_program.h`
- **Purpose:** Declares A4xx program state wrapper and emission/init APIs.
- **Important symbols/config:** `struct fd4_program_state` (`bs`, `vs`, `fs`), cast helper, `fd4_program_emit()`, `fd4_emit_shader()`.
- **Dependencies:** IR3 cache/shader headers, freedreno context types.
- **Integration role:** Shared contract for draw/gmem/emit paths and shader cache.
- **Risks:** Stage pointers assume lifetime managed by IR3 cache.
- **Study notes:** `bs` means binning shader (VS-only path), not a separate HW stage.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_query.c`
- **Purpose:** Implements HW query providers (occlusion, time elapsed, timestamp) for A4xx.
- **Important symbols/config:** `occlusion_get_sample()`, `time_elapsed_get_sample()`, accumulate callbacks, provider structs, `fd4_query_context_init()`.
- **Dependencies:** generic freedreno HW query framework, batch/ring packet ops, `vsc_size_mem` scratch usage.
- **Integration role:** Registers provider callbacks and context query hooks.
- **Risks:** Timestamp semantics are approximate on tiler; complex CP scratch choreography for 64-bit counter writeout is fragile; relies on `max_freq`.
- **Study notes:** Good example of working around packet model limitations with CP_MEM/REG operations.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_query.h`
- **Purpose:** Declares query context init.
- **Important symbols/config:** `fd4_query_context_init()`.
- **Dependencies:** `pipe/p_context.h`.
- **Integration role:** Called during context creation.
- **Risks:** None.
- **Study notes:** Thin init header.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_rasterizer.c`
- **Purpose:** Builds precomputed rasterizer register state from Gallium rasterizer CSO.
- **Important symbols/config:** `fd4_rasterizer_state_create()`, fields for clip, cull, polygon mode, point size, offset, provoking vertex.
- **Dependencies:** Gallium helpers (`util_get_min_point_size`), polygon mode helper `fd_polygon_mode()`, A4xx register macros.
- **Integration role:** Result consumed in `fd4_emit_state()` for draw-time raster config.
- **Risks:** Several TODO/unknown behaviors (`gras_cl_clip_cntl` base value, stipple/multisample unimplemented comments).
- **Study notes:** Distinguish static CSO-derived values here from dynamic primitive-dependent bits in emit path.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_rasterizer.h`
- **Purpose:** Defines rasterizer state object layout and create API.
- **Important symbols/config:** `struct fd4_rasterizer_stateobj` cached registers, cast helper, `fd4_rasterizer_state_create()`.
- **Dependencies:** Gallium context/state headers.
- **Integration role:** Bridge between Gallium CSO and emit-time register writes.
- **Risks:** Unchecked cast helper.
- **Study notes:** Mirrors exactly what `fd4_emit_state()` writes for rasterization-related registers.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_resource.c`
- **Purpose:** Computes linear layout (slices/pitches/offsets) for A4xx resources.
- **Important symbols/config:** `fd4_layout_resource()`, 3D `layer_first` handling, pitch alignment (`cpp_shift + 5`), 3D size0 clamp workaround.
- **Dependencies:** generic resource layout helpers (`fdl_*`, `fd_resource_slice`), util minify/block helpers.
- **Integration role:** Installed at screen init as resource layout callback.
- **Risks:** 3D layer-size freeze heuristic is hardware-workaround-specific; only `FD_LAYOUT_LINEAR` asserted here.
- **Study notes:** Layout decisions directly feed texture/image/RT descriptor fields elsewhere.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_resource.h`
- **Purpose:** Declares A4xx resource layout function.
- **Important symbols/config:** `fd4_layout_resource(...)`.
- **Dependencies:** `freedreno_resource.h`.
- **Integration role:** Used by screen setup.
- **Risks:** None.
- **Study notes:** Minimal API.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_screen.c`
- **Purpose:** Initializes A4xx screen-level hooks and capability checks.
- **Important symbols/config:** `fd4_screen_is_format_supported()`, `primtypes[]`, `fd4_screen_init()`.
- **Dependencies:** format conversion helpers, resource layout hook, context creation, emit init, IR3 screen init.
- **Integration role:** Entrypoint binding A4xx implementation into Gallium screen interface.
- **Risks:** No MSAA support path (`sample_count > 1` rejected); capability correctness depends on format tables.
- **Study notes:** Format support logic mirrors hardware constraints and is central to API-visible capability exposure.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_screen.h`
- **Purpose:** Declares screen init function.
- **Important symbols/config:** `fd4_screen_init(struct pipe_screen *pscreen)`.
- **Dependencies:** `pipe/p_screen.h`.
- **Integration role:** Called by higher-level freedreno screen selection.
- **Risks:** None.
- **Study notes:** Thin header.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_texture.c`
- **Purpose:** Implements sampler state/view creation and sampler-view binding with ASTC/TG4 workaround bookkeeping.
- **Important symbols/config:** `fd4_sampler_state_create()`, `fd4_sampler_view_create()`, `fd4_set_sampler_views()`, wrap/filter conversion, ASTC sRGB workaround detection for GPU 420.
- **Dependencies:** format helpers, resource layout offsets/pitch, generic fd sampler binding helpers, util format description.
- **Integration role:** Provides texture/sampler CSO callbacks and populates per-context workaround metadata used in shader keys.
- **Risks:** Wrap/filter unsupported modes mostly logged then zeroed; sampler swizzle integer-tag encoding must match shader-side fixups.
- **Study notes:** `fastc_srgb/vastc_srgb/castc_srgb` and `*sampler_swizzles` are key cross-file coupling points with draw/compute emit/program logic.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_texture.h`
- **Purpose:** Declares sampler/sampler-view structs and texture init helpers.
- **Important symbols/config:** `fd4_sampler_stateobj`, `fd4_pipe_sampler_view`, cast helpers, `fd4_tex_type()` target mapping.
- **Dependencies:** freedreno resource/texture infrastructure, format/context headers.
- **Integration role:** Shared data layout between texture creation and emit-time state emission.
- **Risks:** `fd4_tex_type()` defaults to `UNREACHABLE`; callers must sanitize targets.
- **Study notes:** `swizzle` and `astc_srgb` fields are consumed by workaround machinery.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_zsa.c`
- **Purpose:** Builds depth/stencil/alpha state object for A4xx registers.
- **Important symbols/config:** `fd4_zsa_state_create()`, cached fields `rb_depth_control`, `rb_stencil_control*`, `rb_stencilrefmask*`, `rb_alpha_control`, `gras_alpha_control`.
- **Dependencies:** stencil-op helper `fd_stencil_op()`, A4xx macros, Gallium depth/stencil/alpha CSO.
- **Integration role:** Installed at context creation; emitted by `fd4_emit_state()` with dynamic adjustments.
- **Risks:** Alpha test forces early-Z disable; uses opaque `0xff000000` mask bits with comment `???`.
- **Study notes:** Pair with emit-time integer RT alpha-test suppression to understand final alpha behavior.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a4xx/fd4_zsa.h`
- **Purpose:** Declares ZSA state object layout and create API.
- **Important symbols/config:** `struct fd4_zsa_stateobj`, cast helper, `fd4_zsa_state_create()`.
- **Dependencies:** Gallium state/context headers, `freedreno_util.h`.
- **Integration role:** Shared contract between CSO creation and draw emission.
- **Risks:** Unchecked cast helper.
- **Study notes:** Direct register-cache struct; no extra logic in header.

