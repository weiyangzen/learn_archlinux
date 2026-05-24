# Research: sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_rasterizer.c

Source group: `group-021039-32572f0e92ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_blend.c`
- **Purpose:** Builds A3XX hardware blend/ROP state from Gallium `pipe_blend_state`.
- **Important symbols/config:** `blend_func()`, `fd3_blend_state_create()`, per-MRT `rb_mrt[i].blend_control`/`control`, `rb_render_control` dual-source enable.
- **Dependencies:** `u_blend`, `u_dual_blend`, `fd_blend_factor()` mapping, A3XX register field macros.
- **Integration role:** `pipe_context->create_blend_state` entrypoint; later consumed in `fd3_emit_state()` when emitting RB MRT registers.
- **Risks:** Invalid blend funcs only log and return `0`; wrong `READ_DEST_ENABLE`/integer-format interactions can cause incorrect blending or bandwidth overhead.
- **Study notes:** Track how logic-op and low-bpp colormask paths later force dest reads in `fd3_emit.c`.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_blend.h`
- **Purpose:** Declares fd3 blend state object and create API.
- **Important symbols/config:** `struct fd3_blend_stateobj` (`base`, `rb_render_control`, `rb_mrt[]`), `fd3_blend_stateobj()` cast helper.
- **Dependencies:** Gallium `pipe_blend_state`, `A3XX_MAX_RENDER_TARGETS`.
- **Integration role:** Shared contract between blend creation (`fd3_blend.c`) and state emission (`fd3_emit.c`).
- **Risks:** Cast helper assumes exact embedding/layout; misuse on wrong object type is UB.
- **Study notes:** Useful anchor for tracing blend state lifetime.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_context.c`
- **Purpose:** Creates/destroys A3XX context and wires driver hooks.
- **Important symbols/config:** `fd3_context_create()`, `fd3_context_destroy()`, hook assignment (`create_blend_state`, `create_rasterizer_state`, `create_depth_stencil_alpha_state`), BO allocations (`vs_pvt_mem`, `fs_pvt_mem`, `vsc_size_mem`).
- **Dependencies:** Core freedreno context init/destroy, draw/gmem/texture/program/emit/query modules, upload manager.
- **Integration role:** Central bootstrap point for all A3XX pipeline subsystems.
- **Risks:** Early-return paths after allocation rely on downstream cleanup behavior; compute-only contexts are rejected.
- **Study notes:** Read with `fd3_context.h` and module init functions to map ownership boundaries.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_context.h`
- **Purpose:** Defines A3XX-specific context extension over `fd_context`.
- **Important symbols/config:** `struct fd3_context` fields for private memory BOs, VSC size BO, border-color upload objects, cached `last_key`.
- **Dependencies:** `freedreno_context.h`, `u_upload_mgr`, `ir3_shader_key`.
- **Integration role:** Shared state container used by emit/gmem/texture paths.
- **Risks:** Lifetime coupling between uploader/buffer/BOs requires strict destroy ordering.
- **Study notes:** `last_key` explains where shader key persistence (`ctx->last.key`) lands.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_draw.c`
- **Purpose:** Implements draw submission path and two-pass (render + binning) flow.
- **Important symbols/config:** `draw_impl()`, `fd3_draw_vbo()`, `fd3_draw_vbos()`, `add_sat()` for index-bias-safe bounds, primitive restart setup, point-size primitive substitution.
- **Dependencies:** `fd3_emit_state()`, `fd3_emit_vertex_bufs()`, shader cache/program lookup (`ir3_cache_lookup`, `fd3_program_state`), blend tracking.
- **Integration role:** `ctx->draw_vbos` backend for Gallium draw calls.
- **Risks:** Any mismatch between binning-pass and render-pass dirty masks/state can corrupt visibility/binning behavior.
- **Study notes:** Follow `emit.dirty` differences (`FD_DIRTY_BLEND` masked in binning pass).

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_draw.h`
- **Purpose:** Declares draw init entrypoint.
- **Important symbols/config:** `fd3_draw_init()`.
- **Dependencies:** `freedreno_draw.h`, `pipe_context`.
- **Integration role:** Called during context creation to install draw callback.
- **Risks:** Minimal; mainly function pointer wiring.
- **Study notes:** Pairs directly with `fd3_context_create()`.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_emit.c`
- **Purpose:** Large state emission engine: constants, textures, fixed-function regs, restore defaults, and draw-time register programming.
- **Important symbols/config:** `fd3_emit_state()`, `fd3_emit_vertex_bufs()`, constant loaders (`fd3_emit_const_user/bo/ptrs`), `emit_textures()`, `fd3_emit_gmem_restore_tex()`, `fd3_emit_restore()`.
- **Dependencies:** Most driver subsystems (`blend`, `zsa`, `rasterizer`, `program`, `texture`, `query`, `resource`, `u_upload`), IR3 const helpers, ringbuffer packet macros.
- **Integration role:** Core bridge from tracked Gallium/freedreno dirty state to A3XX command stream.
- **Risks:** High complexity and many hardware-specific conditionals; ordering hazards (`fd_wfi`, flush events), format-dependent blend tweaks, and special-case shader input flags are regression-prone.
- **Study notes:** Start with `fd3_emit_state()` dirty-bit branches, then trace helper functions used by each branch.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_emit.h`
- **Purpose:** Declares emit APIs and `fd3_emit` per-draw bundle.
- **Important symbols/config:** `struct fd3_emit` (state pointers, key, dirty mask, pass flags, cached shader variants), `fd3_emit_get_vp/fp()`, `fd3_emit_cache_flush()`, `fd3_emit_ib()`.
- **Dependencies:** `fd3_program`, `fd3_format`, `freedreno_batch/context`, IR3 cache/gallium headers.
- **Integration role:** Shared interface between draw/gmem/program paths and emitter.
- **Risks:** Cached variant pointers (`vs/fs`) must be invalidated when key/prog changes.
- **Study notes:** `fd3_emit_get_fp()` dummy FS for binning is key to simplifying dual-path logic.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_format.c`
- **Purpose:** Format capability/mapping table from Gallium `pipe_format` to A3XX vertex/texture/render-target enums and swaps.
- **Important symbols/config:** `formats[]` table, `fd3_pipe2vtx/tex/color/swap()`, `fd3_fs_output_format()`, `fd3_tex_swiz()`.
- **Dependencies:** `u_format` introspection (`is_srgb`, `compose_swizzles`, component bits, etc.).
- **Integration role:** Central lookup used across texture creation, MRT setup, blend/output programming, and screen format support checks.
- **Risks:** Table omissions or wrong swap/format pairing can cause subtle color/channel corruption.
- **Study notes:** `fd3_fs_output_format()` has special conversions (sRGB and some float/luminance formats) worth validating.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_format.h`
- **Purpose:** Public declarations for A3XX format mapping helpers.
- **Important symbols/config:** Mapping function prototypes and `fd3_tex_swiz()` declaration.
- **Dependencies:** `fd3_hw.h`, `u_format`, freedreno utils.
- **Integration role:** Shared utility header used by almost every pipeline module.
- **Risks:** Interface-level only.
- **Study notes:** Good index of format-related entrypoints.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_gmem.c`
- **Purpose:** Implements GMEM/sysmem tiling flow, binning decisions, tile restore/resolve, and many A3XX tiler workarounds.
- **Important symbols/config:** `emit_mrt()`, `use_hw_binning()`, `emit_binning_workaround()`, `fd3_emit_tile_*` family, `patch_draws()`, `patch_rbrc()`, `update_vsc_pipe()`.
- **Dependencies:** draw/program/emit/format/zsa/resource modules, batch/tile/gmem state objects, ringbuffer packet helpers.
- **Integration role:** Controls per-batch rendering mode transitions: sysmem direct path vs GMEM tiled path with optional HW binning.
- **Risks:** Highest-risk area due to hardware errata paths (GPU 320 workarounds), register sequencing sensitivity, and tile/visibility patching correctness.
- **Study notes:** Study control flow in order: `fd3_emit_tile_init` -> prep -> mem2gmem -> renderprep -> draw IB -> gmem2mem.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_gmem.h`
- **Purpose:** Declares GMEM init hook installer.
- **Important symbols/config:** `fd3_gmem_init()`.
- **Dependencies:** `pipe_context`.
- **Integration role:** Called from context creation to set `fd_context` tiling callbacks.
- **Risks:** Minimal.
- **Study notes:** Use with `fd3_gmem.c` bottom initializer.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_program.c`
- **Purpose:** Emits shader program state/registers and creates cached linked program objects.
- **Important symbols/config:** `fd3_program_emit()`, `fd3_needs_manual_clipping()`, `emit_shader()`, cache callbacks (`fd3_program_create/destroy`), `cache_funcs`.
- **Dependencies:** IR3 shader metadata/linking/cache APIs, format utilities (for MRT type flags), emit struct.
- **Integration role:** Converts selected VS/FS variants into SP/HLSQ/VPC register programming per draw/pass.
- **Risks:** Buffer-vs-cache instruction mode heuristics and const mode decisions are hardware-tuned; mistakes can break shader execution or performance.
- **Study notes:** Track how linkage (`ir3_link_shaders`) drives `SP_VS_OUT`/`VPC` programming and FS interpolation modes.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_program.h`
- **Purpose:** Declares A3XX program-state wrapper and program APIs.
- **Important symbols/config:** `struct fd3_program_state` (`bs`, `vs`, `fs`), cast helper, `fd3_program_emit()`, `fd3_needs_manual_clipping()`.
- **Dependencies:** IR3 cache/shader headers and freedreno context.
- **Integration role:** Type contract between shader-cache creation and emit/draw paths.
- **Risks:** Assumes binning shader (`bs`) compatibility with binning pass.
- **Study notes:** Clarifies distinction between normal FS and binning-path shader usage.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_query.c`
- **Purpose:** Registers and implements hardware occlusion query providers.
- **Important symbols/config:** `occlusion_get_sample()`, `count_samples()`, accumulate callbacks, provider structs for counter/predicate/conservative predicate.
- **Dependencies:** freedreno HW query framework, batch/ring command emission, A3XX sample count/perf counter registers.
- **Integration role:** Hooks query API on context init and supplies per-batch sample capture logic.
- **Risks:** Counter interpretation assumes meaningful lanes (`ctr[0],4,8,12`); changes in HW semantics could invalidate accumulation.
- **Study notes:** Shared sampling path with different result interpreters is clean and easy to extend.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_query.h`
- **Purpose:** Declares query init function.
- **Important symbols/config:** `fd3_query_context_init()`.
- **Dependencies:** `pipe_context`.
- **Integration role:** Called once from context creation.
- **Risks:** None beyond hook wiring.
- **Study notes:** Very small interface surface.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_rasterizer.c`
- **Purpose:** Converts Gallium rasterizer CSO into prepacked A3XX raster/clip/primitive control registers.
- **Important symbols/config:** `fd3_rasterizer_state_create()`, fields `gras_*`, `pc_prim_vtx_cntl`, point-size handling (`point_size_per_vertex` vs fixed size), cull/front-face/polygon mode bits.
- **Dependencies:** Gallium raster state helpers (`util_get_min_point_size`), format helper `fd_polygon_mode`.
- **Integration role:** `create_rasterizer_state` hook; consumed by `fd3_emit_state`.
- **Risks:** TODOs indicate missing line stipple/multisample details; depth-clip disable path impacts scissor handling elsewhere.
- **Study notes:** Pair with `fd3_emit_state` clip/scissor branches for full behavior.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_rasterizer.h`
- **Purpose:** Defines rasterizer state object structure and create prototype.
- **Important symbols/config:** `struct fd3_rasterizer_stateobj`, cast helper.
- **Dependencies:** Gallium rasterizer types.
- **Integration role:** Shared data contract between creation and emit.
- **Risks:** Cast helper type safety relies on correct object ownership.
- **Study notes:** Field names map directly to emitted registers.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_resource.c`
- **Purpose:** A3XX resource layout/tile-mode policy and slice sizing.
- **Important symbols/config:** `setup_slices()`, `fd3_layout_resource()`, `ok_format()`, `fd3_tile_mode()`.
- **Dependencies:** freedreno layout helpers (`fdl_*`, `fd_resource_slice`), format mapping.
- **Integration role:** Screen-level layout callback for buffer/texture allocation planning.
- **Risks:** 3D slice-size heuristic and tiling eligibility exclusions (e.g., `R8_UINT`, `Z32_FLOAT`) are hardware-specific and easy to regress.
- **Study notes:** Important for debugging pitch/offset mismatches and tile-mode compatibility issues.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_resource.h`
- **Purpose:** Declares A3XX resource layout and tile-mode helpers.
- **Important symbols/config:** `fd3_layout_resource()`, `fd3_tile_mode()`.
- **Dependencies:** freedreno resource core.
- **Integration role:** Used by screen init and resource allocation flows.
- **Risks:** Interface only.
- **Study notes:** Reference when tracing allocation policy selection.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_screen.c`
- **Purpose:** A3XX screen initialization and format support policy.
- **Important symbols/config:** `fd3_screen_is_format_supported()`, `primtypes[]` mapping, `fd3_screen_init()`.
- **Dependencies:** format mapping helpers, depth/index conversion helpers, `ir3_screen_init`, context/emit/resource modules.
- **Integration role:** Entrypoint wiring context creation, emit IB callback, layout callbacks, and primitive translation table.
- **Risks:** Conservative capability checks (no MSAA) affect feature exposure; format-usage mismatch logging helps diagnosis.
- **Study notes:** Great top-level view of what A3XX driver advertises to Gallium.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_screen.h`
- **Purpose:** Declares screen init function.
- **Important symbols/config:** `fd3_screen_init()`.
- **Dependencies:** `pipe_screen`.
- **Integration role:** Called by higher-level driver bring-up.
- **Risks:** None.
- **Study notes:** Minimal declaration layer.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_texture.c`
- **Purpose:** Creates sampler states/views and maps Gallium texture parameters to A3XX texture constants.
- **Important symbols/config:** `tex_clamp()`, `tex_filter()`, `fd3_sampler_state_create()`, `tex_type()`, `fd3_sampler_view_create()`, `fd3_texture_init()`.
- **Dependencies:** format mapping/swizzle helpers, freedreno resource slices/pitch, Gallium sampler/view structs.
- **Integration role:** Supplies texture/sampler CSOs consumed later by `emit_textures()` in `fd3_emit.c`.
- **Risks:** Unsupported wrap modes rely on caps not being advertised; buffer/textures and integer/sRGB flags must match hardware expectations.
- **Study notes:** `needs_border` flag drives dynamic border-color upload path in emitter.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_texture.h`
- **Purpose:** Declares A3XX sampler and sampler-view objects plus texture init API.
- **Important symbols/config:** `fd3_sampler_stateobj`, `fd3_pipe_sampler_view`, cast helpers, `fd3_texture_init()`.
- **Dependencies:** freedreno texture/resource/context headers.
- **Integration role:** Shared struct contract for creation (`fd3_texture.c`) and emission (`fd3_emit.c`).
- **Risks:** Cast helpers and packed fields must stay aligned with emit expectations.
- **Study notes:** `fd3_get_const_idx()` is declared here but not shown in provided source set.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_zsa.c`
- **Purpose:** Builds depth/stencil/alpha CSO into A3XX RB register fields.
- **Important symbols/config:** `fd3_zsa_state_create()`, packed fields `rb_depth_control`, `rb_stencil_control`, `rb_stencilrefmask(_bf)`, `rb_render_control`, `rb_alpha_ref`.
- **Dependencies:** stencil op conversion (`fd_stencil_op`), Gallium depth/stencil/alpha state.
- **Integration role:** `create_depth_stencil_alpha_state` hook; emitted from `fd3_emit_state()`.
- **Risks:** Magic `0xff000000` stencil mask bits are undocumented in comments; alpha-test path disables early-Z, affecting perf.
- **Study notes:** Compare with runtime stencil-ref merge in emitter (`FD_DIRTY_STENCIL_REF` branch).

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a3xx/fd3_zsa.h`
- **Purpose:** Declares ZSA state object and create API.
- **Important symbols/config:** `struct fd3_zsa_stateobj`, cast helper, `fd3_zsa_state_create()`.
- **Dependencies:** Gallium `pipe_depth_stencil_alpha_state`, freedreno utilities.
- **Integration role:** Shared state definition between create and emit sites.
- **Risks:** Object cast assumptions as with other stateobj headers.
- **Study notes:** Field set mirrors the exact RB registers touched in `fd3_emit_state()`.

