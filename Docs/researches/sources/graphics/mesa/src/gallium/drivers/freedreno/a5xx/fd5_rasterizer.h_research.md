# Research: sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_rasterizer.h

Source group: `group-021041-406f6c9e09c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_blend.c`
- **Purpose:** Builds A5xx blend/logicop state objects from Gallium `pipe_blend_state`.
- **Important symbols/config:** `blend_func()`, `fd5_blend_state_create()`, per-MRT `rb_mrt[i].control/blend_control`, global `rb_blend_cntl` + `sp_blend_cntl`, `lrz_write` tracking.
- **Dependencies:** Gallium blend enums, `fd_blend_factor()`, A5xx register field macros, logicop helper `util_logicop_reads_dest`.
- **Integration role:** Called via context hook (`create_blend_state`); emitted later by `fd5_emit_state()`.
- **Risks/study notes:** Some `READ_DEST_ENABLE`/dither paths are commented (possible hardware/workaround gaps). Invalid blend funcs log and return `0` opcode.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_blend.h`
- **Purpose:** Defines cached blend state object layout for A5xx.
- **Important symbols/config:** `struct fd5_blend_stateobj` with `rb_mrt[]`, `rb_blend_cntl`, `sp_blend_cntl`, `lrz_write`; cast helper `fd5_blend_stateobj()`.
- **Dependencies:** Gallium pipe state types, `A5XX_MAX_RENDER_TARGETS`.
- **Integration role:** Shared contract between blend-state creation and emit paths.
- **Risks/study notes:** `buf_info` exists but is not actively populated in current creator logic.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_blitter.c`
- **Purpose:** Implements hardware 2D blit path for A5xx with strict capability checks and fallback via caller when unsupported.
- **Important symbols/config:** `can_do_blit()`, `ok_format()`, `ok_dims()`, `emit_setup()`, `emit_blit_buffer()`, `emit_blit()`, `fd5_blitter_blit()`, `fd5_tile_mode()`.
- **Dependencies:** Freedreno batch/resource management, ring packet macros, format conversion (`fd5_pipe2color/swap`), Gallium `pipe_blit_info`.
- **Integration role:** Optional fast blit backend (`ctx->base.blit`) and tile-mode chooser for resource layout.
- **Risks/study notes:** Many hard restrictions (no scaling, no MSAA, nearest only, format exclusions). Several magic register values and comments indicating partially reverse-engineered behavior.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_blitter.h`
- **Purpose:** Public A5xx blitter interface.
- **Important symbols/config:** `fd5_blitter_blit()`, `fd5_tile_mode()`.
- **Dependencies:** `fd_context`, Gallium state/resource structs.
- **Integration role:** Used by context init and resource layout logic.
- **Risks/study notes:** None beyond behavior constraints implemented in `.c`.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_compute.c`
- **Purpose:** Emits compute pipeline program/state and dispatch commands.
- **Important symbols/config:** `cs_program_emit()`, `fd5_launch_grid()`, `fd5_compute_init()`, preload instruction-length heuristic (`>32` disables preload), `CP_EXEC_CS` vs `CP_EXEC_CS_INDIRECT`.
- **Dependencies:** IR3 shader variants/sysvals, emit helpers (`fd5_emit_cs_state/consts`, `fd5_emit_flush`), global bindings dynarray.
- **Integration role:** Hooks compute launch into `fd_context` and Gallium compute state creation/deletion.
- **Risks/study notes:** Uses fallback `work_dim=3` when state tracker omits it; several `XXX` bitfields; dummy reloc trick for global buffers implies subtle kernel/batch tracking requirements.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_compute.h`
- **Purpose:** Declares compute initialization entrypoint.
- **Important symbols/config:** `fd5_compute_init()`.
- **Dependencies:** `pipe_context`.
- **Integration role:** Called from A5xx context creation.
- **Risks/study notes:** Minimal wrapper header.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_context.c`
- **Purpose:** Creates/destroys A5xx context and wires all subsystem init hooks.
- **Important symbols/config:** `fd5_context_create()`, `fd5_context_destroy()`, BO allocations (`vsc_size_mem`, `blit_mem`), optional blitter enable via `FD_DBG(NOBLIT)`.
- **Dependencies:** draw/emit/gmem/program/texture/query/compute modules; common freedreno context init/cleanup.
- **Integration role:** Central object lifecycle root for this GPU generation.
- **Risks/study notes:** Returns `NULL` for compute-only contexts; resource cleanup ordering matters (custom BOs + upload manager + common VBO helpers).

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_context.h`
- **Purpose:** Defines A5xx context extension and helper flush primitive.
- **Important symbols/config:** `struct fd5_context` fields (`vsc_size_mem`, `blit_mem`, border-color upload state, `max_loc`), `fd5_emit_flush()`.
- **Dependencies:** base `fd_context`, IR3 shader key, ring packet macros.
- **Integration role:** Shared state carrier across emit/gmem/compute/query paths.
- **Risks/study notes:** `blit_mem` purpose is inferred in comments (CP sync timestamp target), indicating hardware semantics are partly inferred.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_draw.c`
- **Purpose:** Handles draw submission, two-pass binning/draw flow, and clear operations (color/depth/stencil/LRZ).
- **Important symbols/config:** `fd5_draw_vbo(s)`, `draw_impl()`, `fd5_clear()`, `fd5_clear_lrz()`, `fd5_draw_init()`.
- **Dependencies:** program emit/state emit, blend tracking, IR3 shader metadata, batch ringbuffers, format swap helpers.
- **Integration role:** Main 3D draw path and clear implementation for A5xx context.
- **Risks/study notes:** LRZ behavior tightly coupled to FS properties (`writes_pos`, `kill`, `no_earlyz`). Clear path includes component swap handling and special-cases for unsupported Z32 clear route.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_draw.h`
- **Purpose:** Inline low-level draw packet emit helpers.
- **Important symbols/config:** `fd5_draw()`, `fd5_draw_emit()`, debug markers (`emit_marker5`), visibility patching behavior.
- **Dependencies:** batch, index buffer/resource helpers, shared a4xx index-size conversion.
- **Integration role:** Used by draw/gmem code to emit direct or indirect draw packets.
- **Risks/study notes:** Correct patching of visibility mode is deferred; marker instrumentation assists lockup triage.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_emit.c`
- **Purpose:** Core state emission for graphics and compute: constants, textures, SSBO/images, border colors, restore defaults, misc utilities.
- **Important symbols/config:** `fd5_emit_const_user/bo/ptrs`, `fd5_emit_state()`, `fd5_emit_cs_state()`, `emit_textures()`, `emit_ssbos()`, `emit_border_color()`, `fd5_emit_restore()`.
- **Dependencies:** almost all A5xx modules, IR3 const emit helpers, uploader API, format utilities, batch/query/resource state.
- **Integration role:** Central command-stream encoder for dirty-state transitions.
- **Risks/study notes:** Heavy use of magic/unknown register values and ordering-sensitive emission. Border-color packing has format-specific hacks (notably stencil formats). Streamout/image/SSBO interactions are state-coupled and easy regression points.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_emit.h`
- **Purpose:** Declares emit API and defines key inline helpers for cache flush, render mode, events, LRZ flush, IB emit.
- **Important symbols/config:** `struct fd5_emit` (draw-time emission context), `fd5_emit_get_vp/fp()`, `fd5_emit_render_cntl()`, `fd5_emit_blit()`, `fd5_cache_flush()`.
- **Dependencies:** fd5 context/program/format/screen plus freedreno batch/context.
- **Integration role:** Shared contract across draw/gmem/program/compute paths.
- **Risks/study notes:** `fd5_emit_get_fp()` uses dummy FS in binning; callers must account for that when deriving state.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_format.c`
- **Purpose:** Maps Gallium `pipe_format` to A5xx vertex/texture/RT formats and swizzles.
- **Important symbols/config:** `formats[]` table via `VT/_T/V_` macros; lookup functions `fd5_pipe2vtx/tex/color/swap/depth`; `fd5_tex_swiz()`.
- **Dependencies:** Gallium format descriptions/swizzle composition.
- **Integration role:** Canonical format translation used broadly (blit/texture/emit/screen capability checks).
- **Risks/study notes:** Coverage is table-driven; unsupported formats silently map to `*_NONE`. Correctness depends on exhaustive and accurate table entries.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_format.h`
- **Purpose:** Public declarations for A5xx format translation helpers.
- **Important symbols/config:** function prototypes + `fd5_hw.h` inclusion.
- **Dependencies:** freedreno utility/hardware definitions.
- **Integration role:** Shared include for all format consumers.
- **Risks/study notes:** Header guard name (`FD5_UTIL_H_`) is generic but functional.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_gmem.c`
- **Purpose:** Implements GMEM/sysmem tiling pipeline orchestration, binning pass, tile load/store (mem2gmem/gmem2mem), and framebuffer programming.
- **Important symbols/config:** `emit_mrt()`, `emit_zs()`, `emit_msaa()`, `use_hw_binning()`, `emit_binning_pass()`, tile lifecycle hooks (`fd5_emit_tile_*`, `fd5_emit_sysmem_*`), `patch_draws()`.
- **Dependencies:** batch/gmem state, draw/emit helpers, resource layout/offset APIs, ring commands.
- **Integration role:** Backend for tiled rendering execution strategy in freedreno.
- **Risks/study notes:** Many mode transitions and synchronization points (`WFI`, events) are ordering-critical. Depth/stencil restore has explicit hack path. Binning disabled under specific scissor/bin-size conditions.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_gmem.h`
- **Purpose:** Declares GMEM subsystem init hook.
- **Important symbols/config:** `fd5_gmem_init()`.
- **Dependencies:** `pipe_context`.
- **Integration role:** Called during context setup.
- **Risks/study notes:** Minimal.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_image.c`
- **Purpose:** Emits image load/store state by translating Gallium image views into sampler + SSBO representations for A5xx hardware.
- **Important symbols/config:** `struct fd5_image`, `translate_image()`, `emit_image_tex()`, `emit_image_ssbo()`, `fd5_emit_images()`.
- **Dependencies:** format translation (`fd5_pipe2tex/swiz`), texture target mapping, resource offsets/pitches, IR3 image mapping (`image_to_tex`).
- **Integration role:** Used by graphics FS and compute state emission when image bindings are dirty.
- **Risks/study notes:** Buffer image size packing across WIDTH/HEIGHT bit split is easy to mishandle. Correct slot mapping depends on shader variant’s `ir3_ibo_mapping`.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_image.h`
- **Purpose:** Declares image emit API.
- **Important symbols/config:** `fd5_emit_images()`.
- **Dependencies:** fd context + IR3 variant forward declaration.
- **Integration role:** Included by emit paths.
- **Risks/study notes:** None beyond caller responsibility for matching shader stage/variant.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_program.c`
- **Purpose:** Emits shader binaries/objects and full graphics-program pipeline register programming (VS/FS focus), plus streamout and linkage setup.
- **Important symbols/config:** `fd5_emit_shader()`, `fd5_emit_shader_obj()`, `fd5_program_emit()`, `setup_stages()`, `emit_stream_out()`, program cache create/destroy/init.
- **Dependencies:** IR3 variant metadata/linker/cache, emit helpers, screen private-memory management, texture/rasterizer interaction for interpolation.
- **Integration role:** Core bridge from compiled IR3 variants to executable HW program state each draw pass.
- **Risks/study notes:** Very state/order sensitive; many heuristic or `XXX` bits. Binning-vs-draw shader selection and streamout handling are subtle and regression-prone.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_program.h`
- **Purpose:** Defines program-state container and program emit APIs.
- **Important symbols/config:** `struct fd5_program_state` (`bs`, `vs`, `fs`), emit function prototypes, cast helper.
- **Dependencies:** IR3 cache/shader interfaces, fd context.
- **Integration role:** Shared by draw/emit code and shader-cache callbacks.
- **Risks/study notes:** Distinction between binning VS (`bs`) and normal VS/FS is critical for correct pass behavior.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_query.c`
- **Purpose:** Implements A5xx query providers: occlusion, timestamp/time-elapsed, and batch performance-counter queries.
- **Important symbols/config:** `struct fd5_query_sample`, provider callbacks (`resume/pause/result`), `fd5_create_batch_query()`, `fd5_query_context_init()`.
- **Dependencies:** freedreno acc-query framework, perf counter group metadata from `fd_screen`, ring packets (`CP_REG_TO_MEM`, `CP_MEM_TO_MEM`, events).
- **Integration role:** Registers query handlers into context and supports Gallium batch-query API.
- **Risks/study notes:** Alignment and synchronization requirements are strict (sample count addr 16-byte aligned; explicit waits). Timestamp semantics on tilers are noted as approximate.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_query.h`
- **Purpose:** Declares query-context init entrypoint.
- **Important symbols/config:** `fd5_query_context_init()`.
- **Dependencies:** `pipe_context`.
- **Integration role:** Invoked during context creation.
- **Risks/study notes:** Minimal wrapper.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_rasterizer.c`
- **Purpose:** Translates Gallium rasterizer state into cached A5xx register values.
- **Important symbols/config:** `fd5_rasterizer_state_create()`, point-size min/max handling, cull/front-face/polygon mode flags, clip-halfz handling.
- **Dependencies:** polygon-mode helper (`fd_polygon_mode`), A5xx register field macros.
- **Integration role:** Bound state consumed by `fd5_emit_state()`.
- **Risks/study notes:** Depth-clip disable code is commented out; behavior parity with other gens should be validated.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_rasterizer.h`
- **Purpose:** Defines rasterizer state object layout and creation prototype.
- **Important symbols/config:** `struct fd5_rasterizer_stateobj` cached fields, cast helper.
- **Dependencies:** Gallium rasterizer structs.
- **Integration role:** Shared between state creation and emit.
- **Risks/study notes:** None beyond alignment with `.c`-side field programming.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_resource.c`
- **Purpose:** A5xx resource layout selection, including optional LRZ auxiliary allocation for depth.
- **Important symbols/config:** `setup_lrz()`, `fd5_layout_resource()`, tile mode selection via `fd5_tile_mode()`, optional UBWC flag.
- **Dependencies:** screen/device BO alloc, fdl5 layout helpers, debug flags (`FD_DBG(LRZ)`).
- **Integration role:** Screen-level `layout_resource` callback for texture/renderbuffer allocation.
- **Risks/study notes:** LRZ allocated only under debug+format conditions; layout correctness depends on matching `fd_image_params` and later emit assumptions.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_resource.h`
- **Purpose:** Declares A5xx resource layout function.
- **Important symbols/config:** `fd5_layout_resource()`.
- **Dependencies:** base freedreno resource definitions.
- **Integration role:** Exported to screen init.
- **Risks/study notes:** Minimal.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_screen.c`
- **Purpose:** Initializes A5xx screen capabilities, format support policy, and driver callbacks.
- **Important symbols/config:** `fd5_screen_is_format_supported()`, `valid_sample_count()`, `primtypes[]`, `fd5_screen_init()`.
- **Dependencies:** format translators, emit init, resource layout, IR3 screen init.
- **Integration role:** Entrypoint for generation-specific screen bring-up.
- **Risks/study notes:** Format support checks combine multiple binds and constraints (e.g., no 12-byte blocksize for sampler/image except buffer). Misclassification here affects API exposure and CTS behavior.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_screen.h`
- **Purpose:** Screen header and debug marker helper.
- **Important symbols/config:** `fd5_screen_init()`, `emit_marker5()` writing CP scratch regs.
- **Dependencies:** ring packet macros, atomic counter.
- **Integration role:** Marker utility used across draw/emit for lockup debugging.
- **Risks/study notes:** Marker writes gated by `__EMIT_MARKER`; includes extra WFI overhead when enabled.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_texture.c`
- **Purpose:** Builds sampler and sampler-view state objects for A5xx textures.
- **Important symbols/config:** `tex_clamp()`, `tex_filter()`, `fd5_sampler_state_create()`, `fd5_sampler_view_create()`, `fd5_texture_init()`.
- **Dependencies:** format/swizzle helpers, resource layout APIs, Gallium sampler/view state.
- **Integration role:** Provides context hooks for sampler creation/binding/view setup.
- **Risks/study notes:** Border handling (`needs_border`) drives later border-color uploads. Special stencil/X32_S8X24 handling and mip LOD clamp corner-case (mipfilter none) are important quirks.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_texture.h`
- **Purpose:** Defines A5xx sampler/view object structs and texture-target mapping helper.
- **Important symbols/config:** `fd5_sampler_stateobj`, `fd5_pipe_sampler_view`, `fd5_tex_type()`.
- **Dependencies:** freedreno texture/resource/context utilities, A5xx format enums.
- **Integration role:** Shared representation consumed during state emission.
- **Risks/study notes:** `fd5_tex_type()` has `UNREACHABLE` default; callers must ensure valid Gallium targets.

---

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_zsa.c`
- **Purpose:** Translates depth/stencil/alpha state into cached A5xx control registers, including LRZ eligibility.
- **Important symbols/config:** `fd5_zsa_state_create()`, `gras_lrz_cntl` derivation by depth func, `lrz_write` criteria, stencil front/back and alpha-test programming.
- **Dependencies:** stencil-op helper (`fd_stencil_op`), A5xx register field macros.
- **Integration role:** Bound state consumed by draw-time emission for depth/stencil/LRZ behavior.
- **Risks/study notes:** LRZ enable/write gating is heuristic and interacts with shader/blend state later; alpha path still has commented early-z note.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/a5xx/fd5_zsa.h`
- **Purpose:** Defines ZSA state object and API.
- **Important symbols/config:** `struct fd5_zsa_stateobj` cached register words + `lrz_write`, cast helper, creator prototype.
- **Dependencies:** Gallium depth/stencil/alpha types, freedreno utilities.
- **Integration role:** Interface between ZSA creation and emit logic.
- **Risks/study notes:** None beyond consistency with emitter expectations.

