# Research: sources/graphics/mesa/src/mesa/main/performance_query.c

Source group: `group-021616-9cee9200302c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/main/performance_query.c`
- **Purpose:** Implements `GL_INTEL_performance_query` API entrypoints, object lifecycle, query metadata/counter enumeration, begin/end/data retrieval.
- **Important symbols/config:** `_mesa_*PerfQuery*INTEL`, `ctx->PerfQuery.Objects` hash table, `gl_perf_query_object` flags (`Active`, `Used`, `Ready`), query/counter ID translation helpers, counter type/data-type enum mapping from `pipe_*` to `GL_*`.
- **Dependencies:** Heavy Gallium hooks on `ctx->pipe` (`init/get/new/begin/end/wait/is_ready/get_data/delete_intel_perf_query*`), hash utilities, `st_glFlush`, Mesa error machinery.
- **Integration role:** Core GL front-end validation/state tracking layer that wraps backend perf-query implementation and enforces extension semantics.
- **Risks:** Relies on backend correctness for query info ordering/types; blocking waits in delete/begin/get-data paths can stall; implicit assumptions around `queryId != 0`; double assignment to `rawCounterMaxValue` is intentional but easy to misread.
- **Study notes:** Trace object state machine (`Created -> Begun -> Ended -> Ready`) and compare no-spec vs spec-driven validations called out in comments.

## `sources/graphics/mesa/src/mesa/main/performance_query.h`
- **Purpose:** Public interface for perf-query context init/free.
- **Important symbols/config:** `_mesa_init_performance_queries`, `_mesa_free_performance_queries`.
- **Dependencies:** `gl_context` declaration and GL headers.
- **Integration role:** Included by context setup/teardown code.
- **Risks:** Minimal; only lifecycle declarations.
- **Study notes:** Pair with context creation/free path to see when hash table exists.

## `sources/graphics/mesa/src/mesa/main/pipelineobj.c`
- **Purpose:** Implements program pipeline objects (`ARB_separate_shader_objects` and related core/DSA APIs).
- **Important symbols/config:** Pipeline object allocation/refcount/hash management, `_mesa_UseProgramStages*`, `_mesa_ActiveShaderProgram*`, `_mesa_BindProgramPipeline*`, validation helpers (`program_stages_all_active`, `program_stages_interleaved_illegally`, `_mesa_validate_program_pipeline`), `EverBound`, `Validated`, `UserValidated`, `InfoLog`.
- **Dependencies:** Shader/program APIs, transform feedback checks, stage capability helpers (`_mesa_has_*`), state updates (`_mesa_update_valid_to_render_state`, vertex-processing mode), hash table locks.
- **Integration role:** Central object/state bridge between linked shader programs and currently executable stage pipeline state.
- **Risks:** Many spec-conditional paths (GL vs GLES, debug strictness), subtle rules around relinked separable programs and interleaving; stale validity if callers bypass expected state updates.
- **Study notes:** Focus on bind/use/validate sequencing and on when `InfoLog` is regenerated vs reused.

## `sources/graphics/mesa/src/mesa/main/pipelineobj.h`
- **Purpose:** Declares pipeline object lifecycle/bind/validate helpers.
- **Important symbols/config:** `_mesa_reference_pipeline_object` inline wrapper with pointer inequality check.
- **Dependencies:** `gl_context`, `gl_pipeline_object`.
- **Integration role:** Shared API for main context/shader management code.
- **Risks:** Refcount API misuse can leak or prematurely delete.
- **Study notes:** Follow callers of `_mesa_reference_pipeline_object_` to understand ownership transitions.

## `sources/graphics/mesa/src/mesa/main/pixel.c`
- **Purpose:** Implements legacy pixel transfer/map APIs (`glPixelZoom`, `glPixelMap*`, `glPixelTransfer*`) and pixel-state initialization.
- **Important symbols/config:** Pixel map selectors (`get_pixelmap`), storage helper (`store_pixelmap`), PBO-safe access validator wrapper, `_mesa_update_pixel` deriving `_ImageTransferState` bitmask, `ctx->Pixel`/`ctx->PixelMaps`.
- **Dependencies:** PBO mapping helpers (`_mesa_map_pbo_source/dest`), buffer object refs, conversion macros (`FLOAT_TO_UINT`, etc.), state flushing.
- **Integration role:** Legacy fixed-function pixel path state setter/getter; prepares transfer operations consumed by image upload/read paths.
- **Risks:** Legacy API complexity + PBO bounds/mapped-state edge cases; special-case maps (`S_TO_S`, `I_TO_I`) differ from normalized maps and can surprise.
- **Study notes:** Track normalized vs integer-preserving map behavior and where `_ImageTransferState` bits are consumed.

## `sources/graphics/mesa/src/mesa/main/pixel.h`
- **Purpose:** Declares pixel subsystem init/update.
- **Important symbols/config:** `_mesa_update_pixel`, `_mesa_init_pixel`.
- **Dependencies:** `gl_context`.
- **Integration role:** Used by context init and state validation.
- **Risks:** None beyond call-order correctness.
- **Study notes:** Pair with `pixeltransfer.c` for runtime use of derived bits.

## `sources/graphics/mesa/src/mesa/main/pixelstore.c`
- **Purpose:** Implements `glPixelStore{i,f}` (and no-error variants), pixelstore initialization, compressed pixel-storage legality checks.
- **Important symbols/config:** `pixel_storei` central switch (pack/unpack fields), API-profile gating (`desktop GL`, `GLES1/3`, extension checks), alignment/value validation, `GL_PACK/UNPACK_COMPRESSED_BLOCK_*`.
- **Dependencies:** context profile/extension predicates, buffer object reference helper, rounding (`lroundf`).
- **Integration role:** Defines pack/unpack layout semantics used by all pixel transfer, texture upload/download, and PBO operations.
- **Risks:** Incorrect profile gating leads to spec regressions; compressed block skip alignment checks are easy to miss but critical for correctness.
- **Study notes:** Compare no-error and normal paths; understand `DefaultPacking` special role for internal unpacked images.

## `sources/graphics/mesa/src/mesa/main/pixelstore.h`
- **Purpose:** Declarations for pixelstore initialization and compressed-storage validation.
- **Important symbols/config:** `_mesa_init_pixelstore_attrib`, `_mesa_init_pixelstore`, `_mesa_compressed_pixel_storage_error_check`.
- **Dependencies:** `gl_context`, `gl_pixelstore_attrib`.
- **Integration role:** Shared by texture/image commands.
- **Risks:** Header-only risk is low.
- **Study notes:** Find all callers of compressed check for coverage.

## `sources/graphics/mesa/src/mesa/main/pixeltransfer.c`
- **Purpose:** Implements actual transfer math/lookup operations on pixel arrays (RGBA/depth/CI/stencil).
- **Important symbols/config:** `_mesa_scale_and_bias_rgba`, `_mesa_map_rgba`, `_mesa_map_ci_to_rgba`, depth scaling variants, `_mesa_apply_rgba_transfer_ops`, CI shift/offset, stencil ops.
- **Dependencies:** Context pixel transfer state + maps, rounding helper `_mesa_lroundevenf`, clamp macros.
- **Integration role:** Functional backend for transfer-state bits computed in `pixel.c`.
- **Risks:** Precision/rounding differences can cause conformance edge failures; legacy paths can be under-tested on modern drivers.
- **Study notes:** Verify bitmask-driven ordering in `_mesa_apply_rgba_transfer_ops` (scale/bias before map before clamp).

## `sources/graphics/mesa/src/mesa/main/pixeltransfer.h`
- **Purpose:** Declares pixel transfer helper functions.
- **Important symbols/config:** APIs for RGBA/depth/CI/stencil transforms.
- **Dependencies:** `gl_context`, GL scalar types.
- **Integration role:** Internal utility interface consumed by image/texture paths.
- **Risks:** None directly.
- **Study notes:** Map declarations to call sites in image unpack/pack code.

## `sources/graphics/mesa/src/mesa/main/points.c`
- **Purpose:** Implements point rasterization state setters (`glPointSize`, `glPointParameter*`) and point-state init.
- **Important symbols/config:** `point_size` with no-error mode, `update_point_size_set`, attenuation params (`GL_DISTANCE_ATTENUATION_EXT`), min/max/threshold/sprite origin handling.
- **Dependencies:** state flush flags (`_NEW_POINT`, etc.), profile/version checks for sprite-origin enum legality.
- **Integration role:** Maintains `ctx->Point` state consumed by rasterization and fixed-function vertex paths.
- **Risks:** Subtle interaction of clamped size vs `PointSizeIsSet`; profile-specific enum acceptance can regress compatibility/core behavior.
- **Study notes:** Pay attention to `PointSprite` defaults in `_mesa_init_point` (core/GLES differs from compat).

## `sources/graphics/mesa/src/mesa/main/points.h`
- **Purpose:** Point subsystem init declaration.
- **Important symbols/config:** `_mesa_init_point`.
- **Dependencies:** `gl_context`.
- **Integration role:** context initialization.
- **Risks:** Minimal.
- **Study notes:** None beyond init call chain.

## `sources/graphics/mesa/src/mesa/main/polygon.c`
- **Purpose:** Implements polygon state APIs: culling, front-face, polygon mode, stipple upload/download, polygon offset(+clamp), initialization.
- **Important symbols/config:** `cull_face`, `front_face`, `polygon_mode`, `GL_FILL_RECTANGLE_NV` handling, transform-feedback restrictions, `ST_SET_STATE(...ST_NEW_RASTERIZER/POLY_STIPPLE)`, `_mesa_polygon_offset_clamp`.
- **Dependencies:** draw/state tracker hooks, PBO map/validate for stipple, extension checks (`NV_fill_rectangle`, `ARB_polygon_offset_clamp`, conservative rasterization).
- **Integration role:** Front-end rasterizer-state mutators that trigger driver state updates and validation-to-render recomputation.
- **Risks:** Core vs compat restrictions (`GL_FRONT/GL_BACK` in `glPolygonMode`), fill-rectangle interactions, and stipple pack/unpack path correctness.
- **Study notes:** Examine conditions that call `_mesa_update_valid_to_render_state` after mode changes.

## `sources/graphics/mesa/src/mesa/main/polygon.h`
- **Purpose:** Polygon helper declarations.
- **Important symbols/config:** `_mesa_polygon_offset_clamp`, `_mesa_init_polygon`.
- **Dependencies:** `gl_context`.
- **Integration role:** shared state API.
- **Risks:** None directly.
- **Study notes:** None.

## `sources/graphics/mesa/src/mesa/main/program_binary.c`
- **Purpose:** Serializes/deserializes Mesa program binaries, including driver/version identity and integrity checks.
- **Important symbols/config:** `program_binary_header` (`internal_format`, driver `blake3`, payload `size`, `crc32`), payload writer/reader, `_mesa_get_program_binary*`, `_mesa_program_binary`.
- **Dependencies:** GLSL serialize/deserialize, blob utils, CRC32, driver callbacks (`ProgramBinarySerialize/DeserializeDriverBlob`), state tracker driver-blake3 provider.
- **Integration role:** Implements `glGetProgramBinary`/`glProgramBinary` behavior for Mesa format while ensuring binary compatibility only with matching driver+Mesa build.
- **Risks:** Header/payload size arithmetic must stay strict; malformed binaries set `LinkStatus` failure silently from API perspective; payload schema changes rely on blake3 version lock.
- **Study notes:** Follow post-load reinstallation into active pipeline stages via `_mesa_use_program` and `programs_in_use` bitmask.

## `sources/graphics/mesa/src/mesa/main/program_binary.h`
- **Purpose:** Declarations for program binary length/get/load helpers.
- **Important symbols/config:** `_mesa_get_program_binary_length`, `_mesa_get_program_binary`, `_mesa_program_binary`.
- **Dependencies:** `gl_context`, `gl_shader_program`.
- **Integration role:** internal API used by shader/program command handlers.
- **Risks:** None directly.
- **Study notes:** None.

## `sources/graphics/mesa/src/mesa/main/program_resource.c`
- **Purpose:** Implements program-interface query APIs (`glGetProgramInterfaceiv`, `glGetProgramResource*`, location queries).
- **Important symbols/config:** `supported_interface_enum`, `lookup_linked_program`, transform-feedback marker filtering (`gl_NextBuffer`, `gl_SkipComponents*`), enum/profile/feature validation logic for subroutine interfaces.
- **Dependencies:** shader lookup/resource helpers (`_mesa_program_resource_*`, `_mesa_get_program_resource*`), capability predicates.
- **Integration role:** Reflection/introspection layer for linked programs and program interfaces.
- **Risks:** Extension-gated enums are numerous; wrong validation yields wrong error class (`INVALID_ENUM` vs `INVALID_OPERATION`) and conformance issues.
- **Study notes:** Distinguish paths that require linked program vs merely existing program object.

## `sources/graphics/mesa/src/mesa/main/querymatrix.c`
- **Purpose:** Implements `GL_OES_query_matrix` (`glQueryMatrixxOES`) by exposing current matrix as fixed-point mantissa + exponent arrays.
- **Important symbols/config:** matrix-mode to matrix-name map, `fpclassify` handling (`NORMAL/SUBNORMAL/ZERO/NAN/INFINITE`), per-component invalid bitfield return.
- **Dependencies:** `_mesa_GetIntegerv`, `_mesa_GetFloatv`, math functions (`frexp`, `fpclassify`).
- **Integration role:** GLES extension compatibility utility, mostly standalone.
- **Risks:** Depends on current matrix mode semantics; non-finite handling uses implementation-defined “debug-friendly” mantissas (still spec-compliant via invalid bits).
- **Study notes:** Verify callers understand bitmask semantics (`1<<i` invalid component).

## `sources/graphics/mesa/src/mesa/main/queryobj.c`
- **Purpose:** Full OpenGL query object implementation: creation/deletion, begin/end (indexed/non-indexed), counter queries, result retrieval, query-buffer-object writes, context init/free.
- **Important symbols/config:** `gl_query_object` state (`Active`, `Ready`, `EverBound`, `Target`, `Stream`, `type`, `pq/pq_begin`), target-to-binding-point routing, Gallium query type mapping, dummy-query handling for unsupported caps, `store_query_result` for GPU-side result writes.
- **Dependencies:** Gallium `pipe_context/screen` query APIs, state tracker capabilities (`st_context`), hash table storage, buffer object lookup, extension/profile checks.
- **Integration role:** Core async query orchestration between GL API semantics and Gallium backend query mechanisms.
- **Risks:** High complexity in target/extension/profile compatibility; begin/end mismatch and indexed stream routing are error-prone; fallback timestamp emulation for `TIME_ELAPSED` has two-query bookkeeping sensitivity.
- **Study notes:** Study `get_query_binding_point` + `begin_query/end_query/get_query_result` together; they define most behavior and corner cases.

## `sources/graphics/mesa/src/mesa/main/queryobj.h`
- **Purpose:** Query object internal API + inline lookup.
- **Important symbols/config:** `_mesa_lookup_query_object`, init/free declarations, wait/check helpers, timestamp helper.
- **Dependencies:** `mtypes.h`, hash.
- **Integration role:** used across main query API and potentially other subsystems needing timestamps.
- **Risks:** None direct.
- **Study notes:** Inline locked hash lookup indicates thread-safe object table access expectations.

## `sources/graphics/mesa/src/mesa/main/rastpos.c`
- **Purpose:** Implements `glRasterPos*` and `glWindowPos*` state updates, including clipping, fixed-function lighting, texgen, and raster attribute derivation.
- **Important symbols/config:** clip helpers (`viewclip_*`, `userclip_point`), `shade_rastpos`, `compute_texgen`, `_mesa_RasterPos`, wrapper entrypoints for all scalar/vector overloads, `window_pos3f/4f`, `_mesa_init_rastpos`.
- **Dependencies:** modelview/projection/viewport stacks, fixed-function light/texture state, fog state, select mode hitflag updates, state tracker `st_RasterPos`.
- **Integration role:** Bridges legacy immediate-mode raster position semantics with current state used by pixel/bitmap operations.
- **Risks:** Legacy fixed-function math is dense and precision-sensitive; many conditionals (`DepthClampNear/Far`, user clip planes, texgen modes) can diverge from spec if altered.
- **Study notes:** Track lifecycle of `ctx->Current.RasterPosValid`; invalidation path is key for downstream bitmap/pixel draw behavior.

## `sources/graphics/mesa/src/mesa/main/rastpos.h`
- **Purpose:** Raster position subsystem declarations.
- **Important symbols/config:** `_mesa_init_rastpos`, `_mesa_RasterPos`.
- **Dependencies:** `gl_context`.
- **Integration role:** exposes core raster-pos compute API to state tracker/front-end wrappers.
- **Risks:** Minimal.
- **Study notes:** `_mesa_RasterPos` is the computation core; wrappers only marshal argument types.

