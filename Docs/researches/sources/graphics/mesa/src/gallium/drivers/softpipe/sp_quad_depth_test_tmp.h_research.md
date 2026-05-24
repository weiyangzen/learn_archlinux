# Research: sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad_depth_test_tmp.h

Source group: `group-021137-858677f6da6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/meson.build](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/meson.build)
- **Purpose:** Build definition for the `softpipe` Gallium driver static library.
- **Important symbols/config:** `files_softpipe` source list; `libsoftpipe` static library; `driver_softpipe` dependency exports `-DGALLIUM_SOFTPIPE`.
- **Dependencies:** Includes Gallium/Mesa include dirs; links against `idep_nir` and `idep_mesautil`; uses `c_msvc_compat_args`.
- **Integration role:** Central manifest wiring all softpipe modules into the driver.
- **Risks / study notes:** File list accuracy is critical; missing/extra source entries change driver behavior at link time.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_buffer.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_buffer.c)
- **Purpose:** Implements TGSI SSBO lookup for softpipe.
- **Important symbols/config:** `sp_tgsi_ssbo_lookup`, `sp_create_tgsi_buffer`.
- **Dependencies:** `sp_tgsi_buffer`, `pipe_shader_buffer`, `softpipe_resource(...)->data`.
- **Integration role:** Provides raw pointer + size for TGSI buffer ops in shader execution.
- **Risks / study notes:** Bounds checks are present; correctness depends on `sp_bview[]` being kept in sync by state setup code.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_buffer.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_buffer.h)
- **Purpose:** Declares softpipe TGSI buffer wrapper.
- **Important symbols/config:** `struct sp_tgsi_buffer { tgsi_buffer base; pipe_shader_buffer sp_bview[...] }`, `sp_create_tgsi_buffer`.
- **Dependencies:** `tgsi/tgsi_exec.h`, `PIPE_MAX_SHADER_BUFFERS`.
- **Integration role:** Shared type between context/state binding and TGSI interpreter callbacks.
- **Risks / study notes:** Fixed-size array ties behavior to Gallium max constants.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_clear.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_clear.c)
- **Purpose:** Implements context clear for color/depth/stencil.
- **Important symbols/config:** `softpipe_clear`; uses `sp_tile_cache_clear`, `util_clear_depth_stencil`, `util_pack64_z_stencil`.
- **Dependencies:** framebuffer state, tile caches, render-condition query logic.
- **Integration role:** Pipe `clear` entrypoint called via `pipe_context`.
- **Risks / study notes:** `color_clear_mask`, `stencil_clear_mask`, `scissor_state` are unused here; partial DS clear handled via util path only for combined formats.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_clear.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_clear.h)
- **Purpose:** Public declaration of `softpipe_clear`.
- **Important symbols/config:** Clear signature includes buffers/masks/scissor/color/depth/stencil.
- **Dependencies:** forward decls of Gallium clear types.
- **Integration role:** Included where clear callback is assigned.
- **Risks / study notes:** Signature has parameters not consumed by current impl; keep ABI-compatible.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_compute.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_compute.c)
- **Purpose:** Software compute dispatch using TGSI interpreter machines.
- **Important symbols/config:** `softpipe_launch_grid`, `cs_prepare`, `run_workgroup`, `fill_grid_size`.
- **Dependencies:** TGSI exec APIs, compute shader properties (`FIXED_BLOCK_*`), bound samplers/images/buffers/constants.
- **Integration role:** `pipe_context.launch_grid` backend for compute workloads.
- **Risks / study notes:** OOM/error checks are partial (machine creation not checked before deref); execution is scalarized into TGSI quads, so barriers/restart flow is subtle.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_context.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_context.c)
- **Purpose:** Creates/destroys `softpipe_context` and wires pipe callbacks/state subsystems.
- **Important symbols/config:** `softpipe_create_context`, `softpipe_destroy`, `softpipe_is_resource_referenced`, `softpipe_render_condition`.
- **Dependencies:** draw module, quad stages, tile/texture caches, TGSI exec machines, uploader/blitter/query/state init helpers.
- **Integration role:** Core runtime assembly point for rendering and compute paths.
- **Risks / study notes:** Many allocations before fail path; cleanup is broad but correctness depends on every member being safe in partially initialized states.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_context.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_context.h)
- **Purpose:** Defines `softpipe_context` state layout and core APIs/macros.
- **Important symbols/config:** massive state struct, `softpipe_context(...)`, `softpipe_create_context`, reference flags (`SP_REFERENCED_FOR_*`).
- **Dependencies:** Gallium pipe types, draw types, quad/setup, TGSI wrappers.
- **Integration role:** Primary shared contract for most softpipe modules.
- **Risks / study notes:** High coupling; field invariants (dirty bits, counts, cache ownership) are critical to avoid hard-to-debug pipeline issues.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_draw_arrays.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_draw_arrays.c)
- **Purpose:** Main draw entrypoint handling indexed/non-indexed, indirect, instanced, multi-draw.
- **Important symbols/config:** `softpipe_draw_vbo`; `util_draw_multi`, `util_draw_indirect`, `draw_vbo`.
- **Dependencies:** draw context, mapped vertex/index resources, derived-state updates, optional LLVM texture sampling prep.
- **Integration role:** `pipe_context.draw_vbo` implementation.
- **Risks / study notes:** Always `draw_flush` after each call (comment notes potential over-flush); relies on resource widths for bounds assumptions.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_fence.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_fence.c)
- **Purpose:** Minimal fence hooks for a synchronous software driver.
- **Important symbols/config:** `softpipe_fence_reference`, `softpipe_fence_finish`, `softpipe_init_screen_fence_funcs`.
- **Dependencies:** `pipe_screen` fence callbacks.
- **Integration role:** Satisfies Gallium fence API without real async execution.
- **Risks / study notes:** `fence_finish` always returns true; callers must not assume hardware-like completion semantics.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_fence.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_fence.h)
- **Purpose:** Fence init declaration.
- **Important symbols/config:** `softpipe_init_screen_fence_funcs`.
- **Dependencies:** `struct pipe_screen`.
- **Integration role:** Included by screen setup.
- **Risks / study notes:** Thin header; behavior defined entirely in `.c`.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_flush.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_flush.c)
- **Purpose:** Flushes draw module, texture caches, and render tile caches; handles barriers/resource flush policy.
- **Important symbols/config:** `softpipe_flush`, `softpipe_flush_wrapped`, `softpipe_flush_resource`, `softpipe_texture_barrier`, `softpipe_memory_barrier`.
- **Dependencies:** draw flush, cache flush helpers, resource reference tracking.
- **Integration role:** `pipe_context.flush`, texture barrier and memory barrier backend.
- **Risks / study notes:** Dummy fence handle (`(void*)1`) and no real async sync; barrier behavior is conservative and coarse.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_flush.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_flush.h)
- **Purpose:** Flush/barrier API declarations and flush flag constant.
- **Important symbols/config:** `SP_FLUSH_TEXTURE_CACHE`.
- **Dependencies:** pipe context/resource/fence types.
- **Integration role:** Shared interface across state/resource modules.
- **Risks / study notes:** Flag semantics are noted in code as opaque/legacy.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_fs.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_fs.h)
- **Purpose:** Fragment-shader variant exec interface declarations.
- **Important symbols/config:** `softpipe_create_fs_variant_exec`, `sp_setup_pos_vector` declaration.
- **Dependencies:** softpipe context and TGSI vector/interp types.
- **Integration role:** Connects shader-variant creation to fragment pipeline.
- **Risks / study notes:** Declared `sp_setup_pos_vector` is not visibly exported in provided exec file (there it is a `static` helper with a different name), worth cross-checking for stale API.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_fs_exec.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_fs_exec.c)
- **Purpose:** TGSI-interpreter fragment shader execution backend.
- **Important symbols/config:** `exec_prepare`, `exec_run`, `exec_delete`, `softpipe_create_fs_variant_exec`.
- **Dependencies:** `tgsi_exec_machine_*`, quad structures, shader output semantics.
- **Integration role:** Implements `sp_fragment_shader_variant` function table used by quad shading stage.
- **Risks / study notes:** Manual semantic copy-out for COLOR/POSITION/STENCIL; behavior sensitive to `early_depth_test` and semantic mapping completeness.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_image.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_image.c)
- **Purpose:** TGSI image load/store/atomic/get_dims for buffers and textures.
- **Important symbols/config:** `sp_tgsi_load`, `sp_tgsi_store`, `sp_tgsi_op`, `sp_tgsi_get_dims`, helpers for bounds/target compatibility/offset.
- **Dependencies:** `sp_tgsi_image`, `softpipe_resource`, `util_format_*` read/write helpers, TGSI opcodes/instr targets.
- **Integration role:** Provides image memory semantics for shader execution across stages.
- **Risks / study notes:** Heavy manual format/target logic; uses raw resource memory writes with no locking (single-thread assumptions); silent zero/early returns on many invalid cases can hide binding bugs.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_image.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_image.h)
- **Purpose:** Declares softpipe TGSI image wrapper and constructor.
- **Important symbols/config:** `struct sp_tgsi_image` with `pipe_image_view sp_iview[...]`.
- **Dependencies:** TGSI exec and Gallium image limits.
- **Integration role:** Shared state carrier between bind code and TGSI image callbacks.
- **Risks / study notes:** Fixed-size binding array mirrors Gallium limits.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_limits.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_limits.h)
- **Purpose:** Softpipe texture/surface limit macros.
- **Important symbols/config:** `SP_MAX_TEXTURE_SIZE`, level caps for 2D/3D/cube, `MAX_WIDTH`, `MAX_HEIGHT`.
- **Dependencies:** Used by screen capability initialization and resource validation paths.
- **Integration role:** Central numeric limits for advertised driver capabilities.
- **Risks / study notes:** Hardcoded limits may differ from practical memory/system constraints.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_prim_vbuf.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_prim_vbuf.c)
- **Purpose:** Draw-vbuf backend translating post-transform vertices into setup/rasterizer primitive calls.
- **Important symbols/config:** `softpipe_vbuf_render`, `sp_vbuf_draw_elements`, `sp_vbuf_draw_arrays`, `sp_create_vbuf_backend`.
- **Dependencies:** draw module `vbuf_render` callbacks, `sp_setup_*` primitive emitters, rasterizer flatshade mode.
- **Integration role:** Bridge between draw module output and softpipe quad setup/raster pipeline.
- **Risks / study notes:** Large manual primitive decomposition logic; correctness depends on provoking-vertex conventions and adjacency handling.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_prim_vbuf.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_prim_vbuf.h)
- **Purpose:** Declares vbuf backend constructor.
- **Important symbols/config:** `sp_create_vbuf_backend`.
- **Dependencies:** `softpipe_context`, draw `vbuf_render`.
- **Integration role:** Used during context initialization.
- **Risks / study notes:** Minimal interface; behavior sits in `.c`.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_public.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_public.h)
- **Purpose:** Public C API entrypoint for creating a softpipe screen.
- **Important symbols/config:** `softpipe_create_screen(struct sw_winsys*)`.
- **Dependencies:** `pipe_screen`, `sw_winsys`.
- **Integration role:** External-facing creation function for frontend loaders.
- **Risks / study notes:** Stable ABI surface; keep signature unchanged.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad.h)
- **Purpose:** Defines quad data model (inputs/mask/outputs/interp pointers) for fragment pipeline stages.
- **Important symbols/config:** quad masks/constants, `struct quad_header`.
- **Dependencies:** TGSI quad size/channels, pipe color buffer limits.
- **Integration role:** Shared payload contract across shade/depth/blend stages.
- **Risks / study notes:** SoA layout assumptions are pervasive; any structural change ripples widely.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad_blend.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad_blend.c)
- **Purpose:** Implements per-quad blend/logicop/colormask writeback to color tile cache, including fast paths.
- **Important symbols/config:** `blend_fallback`, optimized `blend_single_*`, `logicop_quad`, `choose_blend_quad`, `sp_quad_blend_stage`.
- **Dependencies:** blend/rasterizer state, tile cache, util format descriptions.
- **Integration role:** Terminal fragment stage before color cache commit.
- **Risks / study notes:** Very branch-heavy/manual math; easy place for subtle state-format interaction bugs (dual-source blend, luminance/intensity rebasing, clamp rules).

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad_depth_test.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad_depth_test.c)
- **Purpose:** Alpha/depth/stencil/depth-bounds testing stage, with fallback and Z16 specialized fast paths.
- **Important symbols/config:** `depth_test_quads_fallback`, `depth_stencil_test_quad`, `choose_depth_test`, generated `depth_interp_z16_*`.
- **Dependencies:** depth/stencil state, viewport depth mapping, tile cache format packing, shader info (`writes_z`, `writes_stencil`, `uses_kill`).
- **Integration role:** Core visibility and Z/S update gate in quad pipeline.
- **Risks / study notes:** Complex per-format packing/unpacking and stencil ops; correctness is sensitive to masks and early-depth ordering.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad_depth_test_tmp.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad_depth_test_tmp.h)
- **Purpose:** Macro template generating specialized Z16 depth-test/write functions.
- **Important symbols/config:** Requires `NAME` + `OPERATOR` or `ALWAYS`; emits a full `run`-style stage function.
- **Dependencies:** `softpipe_cached_tile`, quad mask/depth interpolation assumptions.
- **Integration role:** Inlined into `sp_quad_depth_test.c` for depth-function-specific fast paths.
- **Risks / study notes:** Template assumes a specific quad grouping pattern relative to first quad (`ix/iy` stepping); fast path validity depends on caller batching behavior.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad_fs.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad_fs.c)
- **Purpose:** Quad shading stage invoking fragment shader variant execution.
- **Important symbols/config:** `shade_quad`, `shade_quads`, `sp_quad_shade_stage`.
- **Dependencies:** `fs_machine`, shader variant run callback, mapped constant buffers.
- **Integration role:** Produces fragment outputs/masks for later depth/blend stages.
- **Risks / study notes:** Keeps first killed quad in list to preserve depth interpolation stability in optimized depth path; easy to break if refactoring filtering behavior.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad_pipe.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad_pipe.c)
- **Purpose:** Builds ordering of quad pipeline stages.
- **Important symbols/config:** `sp_build_quad_pipeline`, `insert_stage_at_head`, `sp->early_depth` decision.
- **Dependencies:** depth/stencil state, framebuffer Z presence, FS info flags including `TGSI_PROPERTY_FS_EARLY_DEPTH_STENCIL`.
- **Integration role:** Controls whether depth test runs before or after shading.
- **Risks / study notes:** Early-depth predicate is strict and correctness-critical for kill/Z/stencil semantics.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad_pipe.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_quad_pipe.h)
- **Purpose:** Declares quad-stage interface and stage factory functions.
- **Important symbols/config:** `struct quad_stage { begin/run/destroy/next }`, `sp_build_quad_pipeline`.
- **Dependencies:** `softpipe_context`, `quad_header`.
- **Integration role:** Contract for composable fragment quad pipeline stages.
- **Risks / study notes:** Some declared stage factories are not in this file set (defined elsewhere), so linkage spans multiple modules.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_query.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_query.c)
- **Purpose:** Implements Gallium query lifecycle/results and conditional rendering checks.
- **Important symbols/config:** `softpipe_create/begin/end/get_query_result`, `softpipe_check_render_cond`, `softpipe_query` struct.
- **Dependencies:** softpipe counters (`occlusion_count`, `so_stats`, `pipeline_statistics`), `os_time_get_nano`.
- **Integration role:** Query backend used by draw/clear conditional paths and statistics collection.
- **Risks / study notes:** All results are effectively immediate in software path; `set_active_query_state` is noop; conditional render behavior depends on correct nonzero interpretation per query type.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_query.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_query.h)
- **Purpose:** Query API declarations used across driver.
- **Important symbols/config:** `softpipe_check_render_cond`, `softpipe_init_query_funcs`.
- **Dependencies:** `softpipe_context`.
- **Integration role:** Enables query wiring in context creation and render-condition checks in draw/clear.
- **Risks / study notes:** Small but central: wrong predicate use affects all conditional rendering.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_screen.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_screen.c)
- **Purpose:** Creates/configures `pipe_screen`, format support policy, shader/compute/screen caps, debug flags.
- **Important symbols/config:** `sp_debug_options`, `sp_compiler_options`, `softpipe_is_format_supported`, `softpipe_init_*_caps`, `softpipe_create_screen`.
- **Dependencies:** winsys hooks, util format/cap helpers, draw/tgsi capability init, texture/fence screen funcs.
- **Integration role:** Top-level driver bootstrap and capability advertisement to Gallium/frontends.
- **Risks / study notes:** Capability claims must match implementation (images, queries, compute, formats); format-support filtering has many policy choices that affect frontend behavior.

## FILE: [sources/graphics/mesa/src/gallium/drivers/softpipe/sp_screen.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/softpipe/sp_screen.h)
- **Purpose:** Declares `softpipe_screen`, debug flags, and cast helper.
- **Important symbols/config:** `struct softpipe_screen { base, winsys, timestamp, use_llvm }`, `enum sp_debug_flag`, `extern int sp_debug`.
- **Dependencies:** pipe screen/defines, winsys forward decl.
- **Integration role:** Shared screen-level state contract for setup/resource code.
- **Risks / study notes:** `use_llvm` toggles major execution paths (draw shader backend/caps), so debug flag parsing materially changes runtime behavior.

