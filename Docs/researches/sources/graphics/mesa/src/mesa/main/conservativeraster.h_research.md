# Research: sources/graphics/mesa/src/mesa/main/conservativeraster.h

Source group: `group-021606-f63547fe79dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/main/buffers.c`
- Purpose: Implements draw/read buffer selection APIs (`glDrawBuffer[s]`, `glReadBuffer`, DSA variants), enum-to-internal buffer mapping, validation, and state updates for winsys FBOs vs user FBOs.
- Important symbols/config:
  - `supported_buffer_bitmask()` computes legal `BUFFER_BIT_*` set from framebuffer type and visual.
  - `_mesa_back_to_front_if_single_buffered()` enforces GLES/pbuffer-style `GL_BACK` remap in single-buffered cases.
  - `draw_buffer_enum_to_bitmask()`, `read_buffer_enum_to_index()` convert GL enums into internal indices/masks (`BAD_MASK`/`BUFFER_NONE` signal invalidity).
  - `_mesa_drawbuffers()` is the core mutator for `fb->_ColorDrawBufferIndexes`, `fb->ColorDrawBuffer`, counts, and derived drawbuffer masks.
- Dependencies: `context.h` (`FLUSH_VERTICES`, API checks), framebuffer/FBO lookup helpers, `state_tracker` hooks (`st_manager_add_color_renderbuffer`, state validation), bit utilities (`util_bitcount`, `u_bit_scan`).
- Integration role: Central buffer routing layer used by clear, draw, blending, and readback paths; propagates state to both core Mesa context and Gallium state tracker.
- Risks:
  - High spec-branch complexity (desktop vs GLES, core version gates, extension behavior) can regress error semantics.
  - No-error entrypoints bypass validation; callers must guarantee legal inputs.
  - Front-buffer lazy allocation path can surprise if winsys integration is inconsistent.
- Study notes: Track differences between `GL_INVALID_ENUM` vs `GL_INVALID_OPERATION` branches; `_mesa_drawbuffers()` is the best anchor for understanding final internal state layout.

## `sources/graphics/mesa/src/mesa/main/buffers.h`
- Purpose: Public declarations for buffer-selection state mutators used across `main/`.
- Important symbols: `_mesa_drawbuffers`, `_mesa_readbuffer`, `_mesa_update_draw_buffers`, `_mesa_update_drawbuffer_masks`, `_mesa_back_to_front_if_single_buffered`.
- Dependencies: `menums.h` for `gl_buffer_index`, context/framebuffer forward declarations.
- Integration role: Thin API boundary so non-`buffers.c` code can update draw/read mapping without duplicating logic.
- Risks: Minimal; correctness depends on callers honoring prevalidated contracts for low-level mutators.
- Study notes: Use this header as the map of canonical entry points into buffer routing logic.

## `sources/graphics/mesa/src/mesa/main/clear.c`
- Purpose: Implements clear state setters (`glClearColor*`, `glClearIndex`) and clear execution APIs (`glClear`, `glClearBuffer*`, named framebuffer clear wrappers).
- Important symbols/config:
  - `clear()` handles classic mask clear with framebuffer completeness checks and write-mask-aware color-buffer selection.
  - `make_color_buffer_mask()` resolves `drawbuffer` index for `glClearBuffer*` into actual `BUFFER_BIT_*`.
  - `clear_bufferiv/uiv/fv/fi()` temporarily override clear state values, call `st_Clear`, then restore.
  - `color_buffer_writes_enabled()` filters by color mask and actual format channels.
- Dependencies: drawbuffer routing state from framebuffer, format helpers (`_mesa_has_depth_float_channel`, `_mesa_format_has_color_component`), state tracker clear hook `st_Clear`.
- Integration role: Converts API-level clear commands into backend-friendly bitmasks while preserving GL/GLES semantic differences.
- Risks:
  - DSA named clear functions emulate by rebinding draw FBO, so side effects/perf depend on binding behavior.
  - Many temporary state overrides rely on strict save/restore; early-return bugs would corrupt context state.
  - Depth clamping rules differ for float vs fixed depth buffers and are easy to break.
- Study notes: For debugging wrong clears, inspect `make_color_buffer_mask()` plus `_ColorDrawBufferIndexes` contents from `buffers.c`.

## `sources/graphics/mesa/src/mesa/main/clip.c`
- Purpose: Handles user clip plane state (`glClipPlane`, `glGetClipPlane`) and derived clip-space plane updates.
- Important symbols:
  - `_mesa_update_clip_plane()` recomputes clip-space plane from eye-space plane and inverse projection.
  - `_mesa_ClipPlane()` validates plane index, transforms equation by inverse modelview, updates `EyeUserPlane`, flushes transform state.
- Dependencies: matrix analysis/inversion utilities (`math/m_matrix.h`), transform vector helper, state tracker dirty flag `ST_NEW_CLIP_STATE`.
- Integration role: Bridge between fixed-function API clip planes and shader/driver-visible derived transform state.
- Risks: Matrix dirty/inverse correctness is critical; subtle order-of-operations bugs can produce incorrect clipping.
- Study notes: Distinguish stored `EyeUserPlane` from derived `_ClipUserPlane`; projection changes require recomputation.

## `sources/graphics/mesa/src/mesa/main/clip.h`
- Purpose: Declaration surface for clip-plane derived-state update.
- Important symbols: `_mesa_update_clip_plane(struct gl_context*, GLuint plane)`.
- Dependencies: only core GL types/context forward decl.
- Integration role: Allows matrix/transform paths to trigger clip-plane recomputation when projection state changes.
- Risks: None in header; misuse is calling with out-of-range `plane`.
- Study notes: Small but central for coupling transform and clipping subsystems.

## `sources/graphics/mesa/src/mesa/main/colormac.h`
- Purpose: Inline helpers/macros for packing and converting color channel data.
- Important symbols:
  - `_mesa_unclamped_float_rgba_to_ubyte()` uses `UNCLAMPED_FLOAT_TO_UBYTE`.
  - Packing macros: `PACK_COLOR_8888`, `565`, `1555`, `4444`, `88`.
- Dependencies: `config.h` channel conventions, `macros.h` conversion macros.
- Integration role: Low-level utility used by software paths and format conversion code.
- Risks: Bit packing assumes specific channel ordering/byte widths; misuse with non-ubyte inputs causes silent corruption.
- Study notes: Treat as performance-oriented primitives; no runtime validation.

## `sources/graphics/mesa/src/mesa/main/compute.c`
- Purpose: Implements compute dispatch entrypoints (`DispatchCompute`, indirect dispatch, variable group size ARB variant) plus full validation.
- Important symbols/config:
  - `check_valid_to_compute()` enforces compute support and active compute program.
  - `validate_DispatchCompute*` enforce workgroup count/size/invocation/derivative-group constraints.
  - `valid_dispatch_indirect()` validates indirect buffer binding, mapping state, bounds, alignment.
  - `prepare_compute()` flushes bitmap/readpix caches, updates and validates pipeline state.
- Dependencies: shader/program state (`ctx->_Shader->CurrentProgram`), buffer object mapping checks, Gallium `pipe_grid_info`, backend launch `ctx->pipe->launch_grid`.
- Integration role: Main GL-to-Gallium compute launch bridge with strict spec compliance and backend state sync.
- Risks:
  - Many spec corner cases (notably “spec bug” comments) can diverge from CTS expectations if changed.
  - Indirect dispatch depends on buffer-size arithmetic; overflow handling must stay careful.
  - No-error entrypoints bypass checks entirely.
- Study notes: Validation helpers are well-factored; compare fixed-size vs variable-size paths for extension gating behavior.

## `sources/graphics/mesa/src/mesa/main/condrender.c`
- Purpose: Implements conditional rendering begin/end and software-side conditional checks.
- Important symbols:
  - `begin_conditional_render()` validates query object/type/mode and extension support.
  - `BeginConditionalRender()` maps GL modes to Gallium `PIPE_RENDER_COND_*`, including inverted modes.
  - `_mesa_check_conditional_render()` returns runtime allow/discard decision for software rendering paths.
- Dependencies: query object subsystem (`_mesa_lookup_query_object`, `_mesa_wait_query`, `_mesa_check_query`), Gallium CSO render condition API.
- Integration role: Coordinates query-driven conditional draw suppression across hardware and software render paths.
- Risks:
  - Mode/extension mismatch for inverted modes can cause invalid enum behavior changes.
  - Wait/no-wait semantics impact correctness vs latency; race-sensitive on query readiness.
- Study notes: Software fallback decision path is explicit and useful when debugging unexpected draws/skips.

## `sources/graphics/mesa/src/mesa/main/condrender.h`
- Purpose: Exposes `_mesa_check_conditional_render` for callers that need software conditional-render gating.
- Important symbols: `_mesa_check_conditional_render(struct gl_context*)`.
- Dependencies: `context.h` and GL types.
- Integration role: Lightweight boundary for non-query modules (clear/draw software paths) to honor conditional render state.
- Risks: None in header; behavioral risk sits in query state lifecycle.
- Study notes: Key signal function for legacy/software execution paths.

## `sources/graphics/mesa/src/mesa/main/config.h`
- Purpose: Compile-time baseline constants and hard caps used to size arrays and initialize default limits.
- Important symbols/config:
  - Core limits: stack depths, max lights, clip planes, texture levels/sizes/units, draw/FBO constants.
  - Shader/program caps: uniforms, instructions, UBO/SSBO/atomic/image counts.
  - Misc caps: transform feedback, debug message sizes, tessellation, sample/location tables.
- Dependencies: `shader_enums.h` for stage-count-scaled constants.
- Integration role: Feeds `context.c` default initialization and static array sizing across Mesa.
- Risks:
  - Mismatch between compile-time caps and runtime driver overrides can lead to assertions or wasted memory.
  - Changing values can break implicit assumptions in legacy code paths.
- Study notes: Distinguish “array-sizing hard max” from “runtime advertised limit” in `gl_constants`.

## `sources/graphics/mesa/src/mesa/main/conservativeraster.c`
- Purpose: Implements NV conservative raster parameter setters and default state init.
- Important symbols:
  - `conservative_raster_parameter()` handles `GL_CONSERVATIVE_RASTER_DILATE_NV` and `GL_CONSERVATIVE_RASTER_MODE_NV` validation and state update.
  - `_mesa_init_conservative_raster()` sets defaults (`dilate=0`, post-snap mode).
- Dependencies: extension flags in `ctx->Extensions`, const limits (`ConservativeRasterDilateRange`), rasterizer dirty bit (`ST_NEW_RASTERIZER`).
- Integration role: API frontend mutating conservative raster state consumed by backend rasterizer object setup.
- Risks:
  - Dual-extension gating (`_dilate` vs `_pre_snap_triangles`) can be easy to mis-handle.
  - Parameter type crosses int/float APIs but stored as float; enum-path validation must remain strict.
- Study notes: No-error variants skip all checks; useful in no-error contexts but unsafe for generic callers.

## `sources/graphics/mesa/src/mesa/main/conservativeraster.h`
- Purpose: Declaration for conservative raster state initialization.
- Important symbols: `_mesa_init_conservative_raster(struct gl_context*)`.
- Dependencies: GL header/context forward declaration.
- Integration role: Included by context initialization pipeline.
- Risks: Minimal.
- Study notes: Single-purpose init hook.

## `sources/graphics/mesa/src/mesa/main/consts_exts.h`
- Purpose: Defines major runtime capability/state structs: `gl_extensions`, `gl_program_constants`, `gl_constants`, plus shader precision struct.
- Important symbols/config:
  - `gl_extensions`: per-extension booleans and extension string metadata.
  - `gl_program_constants`: per-stage shader/program limits.
  - `gl_constants`: full runtime context limits, feature toggles, driver quirks, policy knobs, and extension-dependent caps.
- Dependencies: shader enum/info headers, GL headers, optional SPIR-V extension support structs.
- Integration role: Central schema for what Mesa advertises/enforces; read throughout validation, compiler, state tracker, and API paths.
- Risks:
  - Extremely broad struct means ABI/layout changes can have wide breakage.
  - Many policy flags are out-of-spec compatibility toggles; incorrect defaults can cause app regressions.
- Study notes: Pair with `_mesa_init_constants()` in `context.c` to see default values and driver-override expectations.

## `sources/graphics/mesa/src/mesa/main/context.c`
- Purpose: Core context lifecycle and global initialization: one-time init, context init/free, dispatch-table management, make-current logic, limit checks, flush/finish.
- Important symbols/config:
  - `_mesa_initialize()` / `one_time_init()` set global tables, extension overrides, debug logging, GLSL type singleton.
  - `_mesa_init_constants()` fills `gl_constants` defaults (later overridden by drivers).
  - `_mesa_initialize_context()` allocates shared/default state and initializes all attribute groups.
  - `_mesa_make_current()` binds context and draw/read framebuffers, handles first-current setup and release-behavior flush.
- Dependencies: almost every main subsystem (`*_init_*`), shared-state management, dispatch glue, state tracker flush hooks.
- Integration role: Top-level orchestrator connecting API dispatch, state initialization, framebuffer binding semantics, and teardown ordering.
- Risks:
  - Lifecycle ordering is delicate (shared refs, current binding, dispatch pointers); mistakes cause leaks/UAF.
  - Configless/default framebuffer behavior and GLES single-buffer readbuffer fixups are easy regression points.
  - Limit assertions in `check_context_limits()` encode hidden invariants.
- Study notes: For context bugs, trace `_mesa_initialize_context` -> `_mesa_make_current` -> `handle_first_current`; most state visibility issues originate there.

## `sources/graphics/mesa/src/mesa/main/context.h`
- Purpose: Public context API and core macros/helpers for flush/state-change discipline and API-family feature checks.
- Important symbols/config:
  - Lifecycle APIs (`_mesa_initialize_context`, `_mesa_make_current`, `_mesa_free_context_data`, etc.).
  - Flush/assert macros: `FLUSH_VERTICES`, `FLUSH_CURRENT`, `FLUSH_FOR_DRAW`, `ASSERT_OUTSIDE_BEGIN_END`.
  - Inline capability helpers (`_mesa_is_gles*`, `_mesa_has_compute_shaders`, etc.).
- Dependencies: `mtypes.h`, `extensions.h`, VBO interface.
- Integration role: Foundational include across `main/`; defines the contract for state mutation and context API predicates.
- Risks:
  - Macros have side effects (`NewState`, `PopAttribState`); misuse can cause hidden state dirtiness.
  - Capability helpers combine version + extension logic; incorrect use can gate features wrongly.
- Study notes: Understanding `FLUSH_*` macros is essential for reasoning about when state changes become visible to drivers.

## `sources/graphics/mesa/src/mesa/main/copyimage.c`
- Purpose: Implements `glCopyImageSubData` (ARB and NV variants), including target/region/format/sample validation and backend copy dispatch.
- Important symbols/config:
  - `prepare_target_err()` resolves texture/renderbuffer resources and validates object completeness/target semantics.
  - `check_region_bounds()` enforces subregion limits by target dimensionality.
  - `copy_format_compatible()` + `compressed_format_compatible()` implement ARB format-compatibility rules (including compressed/uncompressed class mapping).
  - `copy_image_subdata()` executes copy via `st_CopyImageSubData`, with per-layer/cubemap iteration fallback.
- Dependencies: texture/renderbuffer lookup/completeness paths, format helpers, texture view compatibility checks, Gallium copy hook.
- Integration role: High-level API validator/adapter for image-to-image raw data copies across texture and renderbuffer domains.
- Risks:
  - Completeness logic intentionally diverges from strict format completeness in nuanced ways; fragile but CTS-driven.
  - Compressed block alignment math is easy to break; source vs destination block scaling is subtle.
  - ARB vs NV variants differ in compatibility rules and error behavior.
- Study notes: Keep ARB and NV semantics mentally separate; ARB allows broader format compatibility via texture-view rules.

## `sources/graphics/mesa/src/mesa/main/dd.h`
- Purpose: Declares core driver interface (`dd_function_table`) and shared driver-facing constants for mapping and draw flushing behavior.
- Important symbols/config:
  - Buffer map flags (`MESA_MAP_NOWAIT_BIT`, `THREAD_SAFE`, `ONCE`, `MESA_GALLIUM_VERTEX_STATE_STORAGE`).
  - `dd_function_table` hooks: program creation, Gallium draw entry points, reset-status query, program binary/shader-cache serialization.
  - Flush bookkeeping fields: `NeedFlush`, `CurrentExecPrimitive`, `CurrentSavePrimitive`.
- Dependencies: many forward declarations for GL and Gallium structures.
- Integration role: Contract between core Mesa and driver/state tracker backends.
- Risks:
  - Interface changes require synchronized updates in driver glue; stale hook tables cause hard-to-diagnose failures.
  - Flush flags are protocol-like; mismatch with `FLUSH_*` macros can desync state.
- Study notes: Read with `context.h` flush macros to understand end-to-end front-end/back-end synchronization semantics.

## `sources/graphics/mesa/src/mesa/main/debug.c`
- Purpose: Debug and verbose logging control for core Mesa, plus state-bit pretty printing.
- Important symbols:
  - `_mesa_print_state()` decodes `_NEW_*` bitmask into readable names.
  - `set_verbose_flags()` parses `MESA_VERBOSE` keywords.
  - `set_debug_flags()` parses `MESA_DEBUG` keywords (`flush`, `context`, etc.).
  - `_mesa_init_debug()` initializes from environment options.
- Dependencies: context/error logging infrastructure and OS option getters.
- Integration role: Runtime diagnostics plumbing used by core state transitions and debug builds.
- Risks:
  - Keyword parsing is simple substring matching; accidental partial matches are possible.
  - Most behavior compiled out or reduced in non-debug builds (`#ifndef NDEBUG`).
- Study notes: Useful first stop when tracing state-dirty churn (`VERBOSE_STATE`) or forced flush behavior (`DEBUG_ALWAYS_FLUSH`).

## `sources/graphics/mesa/src/mesa/main/debug.h`
- Purpose: Public declarations for debug initialization and state print helper.
- Important symbols: `_mesa_print_state`, `_mesa_init_debug`.
- Dependencies: GL headers and forward declarations.
- Integration role: Minimal interface for modules needing debug initialization or state dump output.
- Risks: None significant.
- Study notes: Tiny header; behavior lives entirely in `debug.c`.

