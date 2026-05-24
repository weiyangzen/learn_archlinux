# Research: sources/graphics/mesa/src/mesa/main/mesa_private.h

Source group: `group-021614-fe83bbd74a8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/main/image.h`
- Purpose: Internal declarations for pixel/image memory helpers (addressing, strides, byte swapping, clipping, bitmap expansion) used by texture and pixel transfer paths.
- Important symbols/configuration: `_mesa_image_offset/address*`, `_mesa_image_row_stride`, `_mesa_image_image_stride`, `_mesa_clip_*` family, `_mesa_swap2/_mesa_swap4`, `_mesa_swap_bytes_2d_image`.
- Dependencies: `gl_pixelstore_attrib` packing/unpacking rules, `gl_context` and `gl_framebuffer` for clip decisions, GL `format/type` pairs.
- Integration role: Shared low-level utility API consumed by higher-level `DrawPixels`, `ReadPixels`, texture upload/download, and blit code.
- Risks: Offset/stride arithmetic is overflow-prone; behavior correctness depends on exact pixelstore state and format/type compatibility.
- Study notes: Pair with implementations to trace how pack/unpack alignment, row length, skips, and image height map to raw pointers.

## `sources/graphics/mesa/src/mesa/main/light.c`
- Purpose: Fixed-function lighting state implementation (`glLight*`, `glLightModel*`, materials, color material, derived lighting/T&L-space updates).
- Important symbols/configuration: `do_light`, `_mesa_material_bitmask`, `_mesa_update_material`, `_mesa_update_lighting`, `_mesa_update_tnl_spaces`, `compute_light_positions`, init helpers; heavy use of `ctx->NewState` and `FLUSH_VERTICES`.
- Dependencies: `gl_context` state layout (`Light`, `ModelviewMatrixStack`, `Texture`, `Point`), matrix math helpers, bit scanning (`u_bit_scan`), GL compat checks.
- Integration role: Bridges API entrypoints to derived per-light/per-material caches used by fixed-function vertex/fragment program emulation and TNL.
- Risks: Subtle invalidation ordering bugs (`_NEW_*` flags), coordinate-space mistakes (eye vs object), and float equality checks can cause stale/incorrect lighting.
- Study notes: Follow transitions that toggle `_NEW_FF_VERT_PROGRAM` and `_NEW_TNL_SPACES`; these are key for understanding when shader/TNL recomp or recompute occurs.

## `sources/graphics/mesa/src/mesa/main/light.h`
- Purpose: Public internal interface for lighting/material update and initialization routines.
- Important symbols/configuration: `_mesa_update_lighting`, `_mesa_update_light_materials`, `_mesa_update_tnl_spaces`, `_mesa_update_material`, `_mesa_update_color_material`, `_mesa_init_lighting`.
- Dependencies: `gl_context`, GL enums/types, material/light structs.
- Integration role: Entry surface used by other state-management code to trigger lighting recomputation.
- Risks: Small header but API contracts depend on precise `ctx->NewState` discipline.
- Study notes: Read with `light.c` and state update pipeline to see call sites and ordering guarantees.

## `sources/graphics/mesa/src/mesa/main/lines.c`
- Purpose: Line rasterization state setters (`glLineWidth`, `glLineStipple`) and default initialization.
- Important symbols/configuration: `line_width` helper with `no_error` path, forward-compatible core restriction (`width > 1.0` invalid), `ST_SET_STATE(..., ST_NEW_RASTERIZER)`.
- Dependencies: context error handling, API profile checks, Gallium state tracker (`st_context.h`).
- Integration role: Converts GL line-state API changes into Mesa state invalidation plus driver rasterizer-state dirty bits.
- Risks: Profile/compatibility branching is easy to regress; no-error entrypoints skip validation by design.
- Study notes: Compare with point/polygon state files for shared state-tracker invalidation patterns.

## `sources/graphics/mesa/src/mesa/main/lines.h`
- Purpose: Minimal declaration header for line-state initialization.
- Important symbols/configuration: `_mesa_init_line`.
- Dependencies: `gl_context`.
- Integration role: Used during context creation/reset.
- Risks: None significant; mainly interface stability.
- Study notes: Value comes from pairing with `lines.c` defaults.

## `sources/graphics/mesa/src/mesa/main/macros.h`
- Purpose: Central macro/inline utility layer for numeric conversions, vector math, interpolation, pointer stride helpers, and bit reinterpretation.
- Important symbols/configuration: Color/normalized conversion macros (`FLOAT_TO_*`, `*_TO_FLOAT`), vector ops (`COPY_*V`, `SCALE_*V`, `DOT*`, `NORMALIZE_3FV`), `UNCLAMPED_FLOAT_TO_UBYTE`, `ADD_POINTERS`, `COPY_CLEAN_4V_TYPE_AS_UNION`.
- Dependencies: `mesa_private.h` (`fi_type`), util math/rounding/compiler headers, GL types.
- Integration role: Ubiquitous building block across Mesa mainline code; many hot paths rely on these macros for performance.
- Risks: Precision/rounding semantics are delicate; architecture-specific aliasing/alignment assumptions can break if altered casually.
- Study notes: Treat as performance-sensitive ABI-like infrastructure; changes require broad regression testing.

## `sources/graphics/mesa/src/mesa/main/matrix.c`
- Purpose: Matrix stack API implementation (classic GL and EXT direct-state variants), stack memory management, and derived modelview/projection updates.
- Important symbols/configuration: `get_named_matrix_stack`, `push_matrix/pop_matrix`, `matrix_*` helpers, `_mesa_update_modelview_project`, stack init/free routines.
- Dependencies: `gl_context` transform/matrix stacks, `math/m_matrix` ops, enum/string helpers, bitscan for clip planes.
- Integration role: Core transform-state mutator; drives `_NEW_MODELVIEW/_NEW_PROJECTION/_NEW_TEXTURE_MATRIX/_NEW_TRACK_MATRIX` invalidation and downstream clip/light recompute.
- Risks: Stack depth/resize correctness, dirty-flag propagation, and no-op detection (`memcmp`) are common regression points.
- Study notes: Track where `FLUSH_VERTICES` happens; matrix ops are synchronized with draw pipeline state boundaries.

## `sources/graphics/mesa/src/mesa/main/matrix.h`
- Purpose: Matrix subsystem interface plus fast identity test helper.
- Important symbols/configuration: `_mesa_load_identity_matrix`, `_mesa_load_matrix`, init/free/update prototypes, inline `_mesa_matrix_is_identity`.
- Dependencies: GL types and `IEEE_ONE` bit pattern assumption for float `1.0f`.
- Integration role: Shared contract for matrix manipulation and derived-state updates.
- Risks: Identity check is bit-exact; non-canonical NaN/denormalized data assumptions matter in edge cases.
- Study notes: Understand why bitwise identity checks are preferred over float comparisons in hot paths.

## `sources/graphics/mesa/src/mesa/main/menums.h`
- Purpose: Core Mesa enums and compact internal enum mappings used across APIs and drivers.
- Important symbols/configuration: `gl_api`, `gl_texture_index`, `gl_logicop_mode` remap, `gl_buffer_index`, debug source/type/severity enums.
- Dependencies: build-time feature flags (`HAVE_OPENGL_ES_2`), util macros (`ENUM_PACKED`).
- Integration role: Canonical shared enum definitions that decouple GL tokens from internal indexing/packing.
- Risks: Order/values are contract-sensitive (noted linkage to `get_hash_generator.py`); accidental reorder causes hard-to-debug mismatches.
- Study notes: Good anchor file for understanding Mesa’s internal indexing strategy.

## `sources/graphics/mesa/src/mesa/main/mesa_private.h`
- Purpose: Small internal definitions; mainly `fi_type` union for float/int bit reinterpretation.
- Important symbols/configuration: `typedef union { float f; int i; unsigned u; } fi_type;`
- Dependencies: `util/glheader.h`, C/C++ linkage guards.
- Integration role: Supports alias-safe-ish bit tricks used heavily in `macros.h` conversion paths.
- Risks: Type-punning/aliasing semantics are compiler-sensitive; this is low-level portability surface.
- Study notes: Read with macro users (`UNCLAMPED_FLOAT_TO_UBYTE`, `FLOAT_AS_UNION`) to understand intent.

## `sources/graphics/mesa/src/mesa/main/mesh_shader.c`
- Purpose: EXT mesh shader draw entrypoints and validation for direct/indirect/multi-draw mesh task dispatch.
- Important symbols/configuration: `check_mesh_shader_present`, `validate_draw_mesh_tasks*`, `_mesa_DrawMeshTasksEXT`, indirect/count variants, `DrawMeshTasksIndirectCommand`.
- Dependencies: mesh shader extension availability, active mesh program state, Gallium `pipe_grid_info`, screen mesh caps, indirect/parameter buffers, state tracker draw prep.
- Integration role: Front-end GL API validation and state prep before calling `pipe->draw_mesh_tasks`.
- Risks: Bounds/overflow around indirect offsets and size calculations, alignment rules, and cap-limit checks must stay exact to spec.
- Study notes: Contrast with compute/indirect draw validation code to see shared safety patterns and buffer-mapping restrictions.

## `sources/graphics/mesa/src/mesa/main/mipmap.c`
- Purpose: Software fallback mipmap generation (uncompressed and compressed paths), mip-level sizing/allocation prep.
- Important symbols/configuration: `_mesa_compute_num_levels`, `_mesa_prepare_mipmap_levels`, `_mesa_generate_mipmap`, `_mesa_next_mipmap_level_size`, row/span averaging helpers (`do_span*`, `make_*d_mipmap`), compressed temp-buffer pipeline.
- Dependencies: texture image/object metadata, format utils (`util_format_*`), state tracker map/unmap and tex(sub)image hooks, pixelstore/image helpers.
- Integration role: Ensures complete mip chains when driver/hardware path is not used or needs fallback; keeps texture storage/FBO attachments consistent.
- Risks: Complex border/array/3D edge handling, temporary buffer OOM paths, format conversion precision loss, and stride/slice math correctness.
- Study notes: Start from `_mesa_generate_mipmap` control flow, then trace uncompressed vs compressed branches; helpers are optimized around `MAX_SPAN_WIDTH` chunking.

## `sources/graphics/mesa/src/mesa/main/mipmap.h`
- Purpose: Header for mipmap-level computation, preparation, and generation APIs.
- Important symbols/configuration: `_mesa_compute_num_levels`, `_mesa_prepare_mipmap_levels`, `_mesa_generate_mipmap`, `_mesa_next_mipmap_level_size`.
- Dependencies: `gl_context`, `gl_texture_object`, GL types.
- Integration role: Interface used by texture-state and image upload code to trigger or prepare mipmap chains.
- Risks: Contract correctness depends on callers providing valid base/max levels and target semantics.
- Study notes: Best read alongside `mipmap.c` and texture object lifecycle code to understand when each API is invoked.

