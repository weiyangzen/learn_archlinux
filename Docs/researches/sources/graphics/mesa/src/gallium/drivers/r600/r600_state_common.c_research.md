# Research: sources/graphics/mesa/src/gallium/drivers/r600/r600_state_common.c

Source group: `group-021109-80f09b38c0b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_state.c`
- **Purpose:** Pre-Evergreen (R600/R700-era) state programming core; builds Gallium CSO state into register command buffers and emits runtime GPU packets for framebuffer, depth/stencil, blending, rasterization, samplers, shader stage config, and DMA copy fallbacks.
- **Important symbols/configuration:** `r600_is_format_supported`; `r600_create_*_state` family; `r600_set_framebuffer_state`; `r600_emit_*` atom emitters; `r600_update_ps_state` / `r600_update_vs_state` / `r600_update_gs_state` / `r600_update_es_state`; `r600_adjust_gprs`; `r600_dma_copy` + `r600_dma_copy_tile`; `r600_init_atom_start_cs`; `r600_init_state_functions`. Heavy chip-family branches (`R600`, `R700`, `RV770`, etc.) and special blend modes (`RESOLVE_BOX`, `EXPAND_SAMPLES`).
- **Dependencies:** Register field macros from `r600d*.h`; format helpers from `r600_formats.h`; shader structs from `r600_shader.h`; Gallium/util helpers (`util_format_*`, framebuffer, blend helpers); command submission helpers (`radeon_emit`, `PKT3`, buffer-list relocs).
- **Integration role:** Installs most `pipe_context` callbacks and atom order; this file is the bridge from high-level Gallium state changes to low-level PM4 packet emission and resource relocation tracking.
- **Risks:** Very lockup-sensitive ordering and ASIC quirks; many “must flush/idle” paths; strict DMA alignment/tiling constraints; hidden coupling between alpha test, depth order, MSAA, and HyperZ; format translation failures rely on asserts or fallback behavior.
- **Study notes:** Read along the atom lifecycle: create/bind state -> dirty atom -> emit order in `r600_init_state_functions`; then trace one draw setup via framebuffer/sampler/shader updates to understand register dependencies.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_state_common.c`
- **Purpose:** Common state and draw orchestration layer (shared across r600-family paths), including CSO bind/delete logic, dirty tracking, shader variant keying/selection, draw packet emission, and format translation utilities.
- **Important symbols/configuration:** Atom/CB helpers (`r600_init_atom`, `r600_emit_cso_state`); bind paths (`r600_bind_*`); dirty updaters (`r600_*_dirty`); shader variant engine (`r600_shader_selector_key`, `r600_shader_select`); main draw path `r600_draw_vbo`; indirect-count control flow (`r600_indirect_parameters_*`); buffer-constant setup functions; texture/color format translators (`r600_translate_texformat`, `r600_translate_colorformat`).
- **Dependencies:** TGSI/NIR scan interfaces; Gallium draw/index/upload helpers; common r600 resource/decompress/scratch/streamout helpers; Evergreen-specific hooks for mixed-generation support.
- **Integration role:** Central “state glue” between API-facing pipe callbacks and hardware-facing atom emits; coordinates derived-state recomputation before draw and ensures shader/resource variants match current pipeline state.
- **Risks:** High complexity in derived-state transitions (GS/TES/LS/ES remapping, noted FIXME around TES enable/disable); indirect draw synchronization hazards; compressed resource decompression timing; multiple cache/flush barriers that are correctness-critical.
- **Study notes:** Start from `r600_draw_vbo` and `r600_update_derived_state`; map which dirty bits trigger which atom emissions; then inspect shader-key fields to understand why variant churn happens.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_streamout.c`
- **Purpose:** Stream output (transform feedback) target lifecycle and command emission, including begin/end packets, append semantics, buffer filled-size tracking, and query-driven streamout enablement.
- **Important symbols/configuration:** `r600_create_so_target`, `r600_so_target_destroy`; `r600_set_streamout_targets`; `r600_streamout_buffers_dirty`; `r600_emit_streamout_begin`; `r600_emit_streamout_end`; `r600_emit_streamout_enable`; `r600_update_prims_generated_query_state`.
- **Dependencies:** `r600_common_context` atom system; PM4 packet macros/events; reloc helpers; per-ASIC register differences (R6xx/R7xx vs Evergreen+).
- **Integration role:** Supplies `pipe_context` streamout callbacks and keeps streamout register state coherent with query state and bound targets.
- **Risks:** Requires strict flush/wait sequencing (`SO_VGTSTREAMOUT_FLUSH`, `WAIT_REG_MEM`); chip-specific base-update workaround on R7xx; incorrect append/filled-size handling can corrupt offsets or query results.
- **Study notes:** Follow one target through create -> bind with append flag -> begin emit -> end emit to see how filled-size memory is read/written and reused.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_test_dma.c`
- **Purpose:** Long-running randomized validation tool for SDMA texture copies versus CPU-emulated reference copies.
- **Important symbols/configuration:** `cpu_texture` mirror struct; `set_random_pixels`; `compare_textures`; `r600_test_dma`; randomized dimensions/tiling/usage/subrect copy generation; engine attribution via `num_draw_calls` vs `num_dma_calls`.
- **Dependencies:** Pipe resource/map APIs; `util_copy_box`; random generators (`rand`, `rand_xorshift128plus`); driver copy entrypoint `rctx->dma_copy`.
- **Integration role:** Standalone diagnostic/stress utility, not normal rendering path; useful for catching DMA path correctness regressions and fallback behavior issues.
- **Risks:** Very long/infinite runtime (`iterations = 1000000000`); asserts and `exit(0)` make it test-harness oriented; coverage is broad but stochastic, so repro needs seed/printed case details.
- **Study notes:** Use printed case metadata (tiling modes, dimensions, bpp, engine counts) to isolate failing patterns; reduce iterations and pin seeds for deterministic debugging.

