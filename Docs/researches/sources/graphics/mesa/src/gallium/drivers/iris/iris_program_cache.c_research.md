# Research: sources/graphics/mesa/src/gallium/drivers/iris/iris_program_cache.c

Source group: `group-021050-4cee61ddd516`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/iris/iris_program.c`

**Purpose**
- Central shader lifecycle module for Iris: NIR finalization, variant keying, compilation (VS/TCS/TES/GS/FS/CS), shader upload handoff, and stage bind/update hooks.

**Important symbols/configuration**
- Key construction macros: `KEY_INIT`, `BRW_KEY_INIT`, `ELK_KEY_INIT`.
- Backend bridging: `iris_apply_brw_prog_data`, `iris_apply_elk_prog_data`, plus per-stage `*_apply_*_prog_data`.
- NIR lowering/setup: `iris_setup_uniforms`, `iris_setup_binding_table`, `iris_lower_storage_image_derefs`, `iris_fix_edge_flags`.
- Variant/cache flow: `find_or_add_variant`, `iris_disk_cache_retrieve/store`, `iris_upload_shader`.
- Stage compilers: `iris_compile_vs/tcs/tes/gs/fs/cs`; stage updaters `iris_update_compiled_*`.
- Threaded precompile path: `iris_schedule_compile`, `iris_compile_shader`.
- Entry points wired to Gallium: `iris_init_program_functions`, `iris_init_screen_program_functions`, `iris_finalize_nir`.

**Dependencies**
- Heavy use of NIR APIs and Intel compiler backends (`brw` for newer gens, optional `elk` for older gens).
- Depends on Iris vtbl callbacks for key population, derived state storage, SO declarations.
- Uses util queue/upload/debug, ralloc ownership, and IRIS state dirty-bit system.

**Integration role**
- Bridges Gallium shader CSOs to hardware ISA binaries and per-stage derived state.
- Produces binding-table/system-value metadata consumed by draw/dispatch state emission.
- Coordinates cache reuse across in-memory variants and disk cache blobs.

**Risks**
- Dual backend (`brw`/`elk`) parity risk: many mirrored codepaths can drift.
- Dirty-bit correctness is critical; missed flags can cause stale bindings/URB/SBE state.
- Binding-table compaction and BTI rewrite logic is correctness-sensitive for indirect accesses.
- Large amount of generation-specific behavior and workaround gating increases regression surface.

**Study notes**
- Trace one stage end-to-end: `create_*_state` -> `bind_*` -> `iris_update_compiled_*` -> `iris_compile_*` -> `iris_upload_shader`.
- Focus on `iris_setup_uniforms` + `iris_setup_binding_table`; they explain most NIR-to-hardware interface rewrites.
- Compare `brw` vs `elk` sections to understand compatibility boundaries.

---

## `sources/graphics/mesa/src/gallium/drivers/iris/iris_program_cache.c`

**Purpose**
- In-memory compiled-program cache and upload layer: key hashing, shader variant allocation, ISA upload, reloc patching, and BLORP shader caching.

**Important symbols/configuration**
- Cache key wrapper: `struct keybox` with `cache_id + key bytes`.
- Core APIs: `iris_find_cached_shader`, `iris_create_shader_variant`, `iris_delete_shader_variant`, `iris_upload_shader`.
- BLORP integration: `iris_blorp_lookup_shader`, `iris_blorp_upload_shader`.
- Bootstrap helpers: `iris_init_program_cache`, `iris_destroy_program_cache`, `iris_ensure_indirect_generation_shader`.

**Dependencies**
- Mesa hash table (`_mesa_hash_table_*`) for cache.
- Upload manager (`u_upload_*`) for immutable shader BO allocation.
- Intel backend reloc writers (`brw_write_shader_relocs` / `elk_write_shader_relocs`).
- Iris vtbl for stage-specific derived packet state persistence.

**Integration role**
- Shared compiled-shader repository for graphics/compute and driver-generated programs.
- Final upload/reloc step that turns compiler output into executable GPU memory + ready fence signaling.
- Supports special internal shaders (BLORP, indirect generation path) outside normal API shader objects.

**Risks**
- Key collisions avoided by content compare, but key schema drift across callers can silently reduce cache hit-rate.
- Upload/reloc correctness is critical; bad `const_data_offset` or reloc patching breaks runtime execution.
- BLORP/generated shader path uses custom conventions (`mem_ctx`, stage choice), easy to regress.

**Study notes**
- Read alongside `iris_program.c`: compile happens there, cache/upload finalization happens here.
- `iris_upload_shader` is the final convergence point for all shader variants.

---

## `sources/graphics/mesa/src/gallium/drivers/iris/iris_query.c`

**Purpose**
- Implements Gallium query objects for Iris (occlusion, timestamp/time elapsed, pipeline stats, streamout overflow, monitor queries, conditional rendering).

**Important symbols/configuration**
- Query state objects: `struct iris_query`, `iris_query_snapshots`, `iris_query_so_overflow`.
- Snapshot writers: `write_value`, `write_overflow_values`, `mark_available`.
- Result paths: CPU path `calculate_result_on_cpu`; GPU/MI_MATH path `calculate_result_on_gpu`.
- Public hooks: `iris_begin_query`, `iris_end_query`, `iris_get_query_result`, `iris_get_query_result_resource`, `iris_render_condition`.
- GenX hookup: `genX(init_query)`.

**Dependencies**
- Render/compute batches, PIPE_CONTROL emitters, MI builder helpers, syncobjs/fences.
- Monitor query subsystem (`iris_monitor.*`).
- Device info for timestamp frequency and generation-specific workarounds.

**Integration role**
- Connects command-stream counter snapshots with API-visible query semantics.
- Supports both blocking and non-blocking result retrieval, including QBO-style GPU writes.
- Drives render/compute predication state for conditional rendering/dispatch.

**Risks**
- Several paths intentionally stall/flush; misuse can hurt performance or deadlock progress.
- GPU-side timestamp scaling drops fractional precision (explicit TODO).
- Correctness relies on snapshot availability ordering and syncobj signaling.
- Generation-specific quirks (e.g., GFX8 divide-by-4 PS invocations) are easy to miss in refactors.

**Study notes**
- Map each `PIPE_QUERY_*` type through begin/end/write/calculate to verify semantics.
- Pay attention to `predicated` result writes in `iris_get_query_result_resource` and render-condition flow.

---

## `sources/graphics/mesa/src/gallium/drivers/iris/iris_resolve.c`

**Purpose**
- Tracks aux/primary state transitions and emits resolves/flushes/barriers for render, texture, image, and depth/stencil usage across draws.

**Important symbols/configuration**
- Predraw/postdraw orchestration: `iris_predraw_resolve_inputs`, `iris_predraw_resolve_framebuffer`, `iris_postdraw_update_resolve_tracking`.
- Core state machine APIs: `iris_resource_prepare_access`, `iris_resource_finish_write`, `iris_resource_set_aux_state`.
- Resolve executors: `iris_resolve_color`, `iris_mcs_exec`, `iris_hiz_exec`.
- Aux usage selectors: `iris_resource_texture_aux_usage`, `iris_image_view_aux_usage`, `iris_resource_render_aux_usage`, `iris_depth_texture_aux_usage`.
- Cache tracking guard: `flush_previous_aux_mode`.

**Dependencies**
- ISL aux-state helpers (`isl_aux_prepare_access`, transition helpers, format compatibility checks).
- BLORP for actual resolve/ambiguate/clear operations.
- Iris barrier emitters and dirty-bit propagation.
- Shader-info usage bits to resolve only actually-used resources.

**Integration role**
- Prevents illegal or stale aux/primary reads when resources switch roles (RT/texture/image/depth).
- Ensures compression/fast-clear state remains coherent with hardware caches and format reinterpretation.
- Feeds back dirty state so binding tables/surface states are re-emitted when aux semantics change.

**Risks**
- Incorrect aux transitions can cause corruption or GPU hangs; many gen-specific workarounds are encoded here.
- Overly conservative flush/resolve policy can significantly reduce performance.
- Compute resolves are forced onto render batch, increasing synchronization complexity.
- Format/clear-color compatibility logic is subtle; mistakes can break fast-clear recoverability.

**Study notes**
- Start from `iris_resource_prepare_access` and follow how `isl_aux_op` drives concrete resolve execution.
- Compare texture/image/render aux-usage selection rules to understand when compression is preserved vs disabled.

