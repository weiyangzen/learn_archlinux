## `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_state.c` (chunk `00001/00002`)

### Purpose
This chunk is the core of Crocus render-state management for Intel Gen4–Gen8 in Gallium. It translates Gallium CSO/state-tracker state into Intel command packets and emits dynamic GPU state into batch/state buffers at draw time.

### Important symbols and configuration
- **State translation helpers**
  - `translate_prim_type`, `translate_compare_func`, `translate_shadow_func`, `translate_cull_mode`, `translate_wrap`, etc.
  - `pipe_asserts()` compile-time enum mapping validation between Gallium and HW enums.
- **State streaming/allocation**
  - `stream_state()`, `emit_state()` manage dynamic state BO allocation/alignment/wrap/flush behavior.
- **Cache/pipe sync around base-address and pipeline changes**
  - `flush_before_state_base_change()`, `flush_after_state_base_change()`
  - `emit_pipeline_select()`, `setup_l3_config()`, `emit_l3_state()`
- **CSO structs + Gallium hooks**
  - Blend: `crocus_blend_state`, `crocus_create_blend_state`, `crocus_bind_blend_state`
  - Depth/stencil/alpha: `crocus_depth_stencil_alpha_state`, `crocus_create_zsa_state`, `crocus_bind_zsa_state`
  - Rasterizer: `crocus_rasterizer_state`, `crocus_create_rasterizer_state`, `crocus_bind_rasterizer_state`
  - Samplers/views/surfaces: creation/bind/upload paths (`crocus_create_sampler_state`, `crocus_upload_sampler_states`, `crocus_create_sampler_view`, `crocus_create_surface`)
  - Buffers/images/xfb: `crocus_set_constant_buffer`, `crocus_set_shader_buffers`, `crocus_set_shader_images`, stream-output target creation/bind.
- **Shader interface + binding**
  - Program key population (`crocus_populate_*_key`) for VS/TES/GS/FS/CS specialization.
  - Binding-table construction (`crocus_populate_binding_table`) and SURFACE_STATE emission helpers (`emit_surface_state`, `emit_sampler_view`, `emit_image_view`, UBO/SSBO emitters).
- **Main render upload path**
  - `crocus_upload_dirty_render_state()` consumes `state.dirty` / `state.stage_dirty` and emits the required command packets incrementally.

### Dependencies
- **Mesa/Gallium core**: `pipe_*` state structs/hooks, util helpers, shader info.
- **Intel backend/compiler**: `elk_*_prog_data`, VUE maps, dispatch metadata.
- **ISL**: surface/view/image parameter and SURFACE_STATE packing.
- **Crocus internals**: batch/context/resource/shader caches and dirty-flag taxonomy.
- **GenXML macros**: `GENX(...)` packet structs/packers, heavily gated by `GFX_VER`.

### Integration role
This file is the central bridge between API-facing mutable Gallium state and hardware packets. It owns:
1. CSO lifecycle and state-tracker hook handling.
2. Generation-specific packet precomputation.
3. Per-draw/per-stage dirty-bit driven command emission.
4. Resource view/binding-table/sampler/surface encoding that other Crocus modules depend on for correct execution.

### Risks and pitfalls
- **Ordering-sensitive flushes/workarounds**: many undocumented or empirical flush/stall sequences (SBA, L3, PMA fix, PIPELINE_SELECT). Reordering can cause hangs.
- **Generation divergence**: extensive `#if GFX_VER...` branches; easy to regress one platform while fixing another.
- **State-cache/address assumptions**: base-address updates and cache invalidations are subtle and partly workaround-driven.
- **Format/view corner cases**: depth/stencil reinterpretation, gather fallbacks, compressed-format surface paths, border-color layout differences.
- **Null/partial binding behavior**: many paths emit null surfaces/states; mismatches with shader expectations can cause undefined rendering.
- **Chunk is partial**: this segment ends mid-function (`crocus_upload_dirty_render_state`), so later command emission/completion logic is not visible here.

### Study notes
- Read in this order:
  1. Header comments + `stream_state()/emit_state()`
  2. CSO create/bind/set hooks
  3. Surface/sampler/image emit helpers
  4. `crocus_populate_binding_table()`
  5. `crocus_upload_dirty_render_state()`
- Track one feature end-to-end (e.g., sampler state): Gallium hook -> CSO -> stage dirty bit -> packet emission.
- While reviewing changes, always cross-check `GFX_VER` split logic and required flush barriers.
