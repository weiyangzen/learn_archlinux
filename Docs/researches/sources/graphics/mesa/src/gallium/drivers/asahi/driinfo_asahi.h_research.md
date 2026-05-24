# Research: sources/graphics/mesa/src/gallium/drivers/asahi/driinfo_asahi.h

Source group: `group-021009-353240fc0cc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_state.c`
- **Purpose:** Core Gallium `pipe_context` implementation for Asahi AGX state/draw/dispatch. It owns state object creation/binding, shader variant compilation and fast-linking, descriptor upload, batch state encoding, and graphics/compute launch paths.
- **Important symbols/configuration:**  
  `agx_set_*` state mutators with dirty flags (`AGX_DIRTY_*`, `AGX_STAGE_DIRTY_*`), shader pipeline (`agx_shader_initialize`, `agx_compile_variant`, `agx_get_shader_variant`, `asahi_fast_link`), descriptor emit (`agx_pack_texture`, `agx_batch_upload_pbe`, `agx_upload_textures`, `agx_upload_samplers`), draw path (`agx_draw_vbo`, `agx_encode_state`, `agx_build_pipeline`), tess/GS orchestration (`agx_draw_patches`, `agx_launch_gs_prerast`), compression/legalization (`agx_legalize_compression`, feedback-loop/xfb handlers), meta shaders (`agx_build_meta_shader_internal`).
- **Dependencies:** Heavy coupling to NIR passes, Gallium util helpers, AGX pack/genxml, libagx compute helpers (prefix sum/tess/decompress/query), tilebuffer/layout/compression APIs, and disk cache.
- **Integration role:** This is the runtime bridge from Gallium API calls to AGX command streams (VDM/CDM) and USC pipeline descriptors; it also coordinates hazard handling and cross-stage linkage.
- **Risks:**  
  Large state machine with many interdependent dirty bits; numerous TODO/XXX/hack markers (e.g., sampler heap dedup TODO, “XXX: This is wrong”, indirect/tess fallback “stop cheating”); subtle compression/feedback hazards; command-buffer sizing is heuristic; unsupported/partially-supported paths (two-sided fill warning, primitive corner cases).
- **Study notes:** Trace one draw through `agx_draw_vbo` → shader update/link → descriptor update → `agx_encode_state` → `agx_vdm_draw`; then compare compute flow via `agx_launch_grid`/`agx_launch`. Separately map compression transitions and spill-RT descriptor injection.

### FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_state.h`
- **Purpose:** Primary internal header defining Asahi context, batch, shader, uniforms, resource, and dirty-tracking data model plus key APIs used across driver modules.
- **Important symbols/configuration:**  
  `struct agx_context`, `struct agx_batch`, `struct agx_uncompiled_shader`, `struct agx_compiled_shader`, `struct agx_draw_uniforms`, `struct agx_stage_uniforms`; enums for sysval tables and dirty bits; inline BO/batch/resource helpers; sampler heap constants (`AGX_SAMPLER_HEAP_SIZE`, `AGX_NUM_TEXTURE_STATE_REGS`).
- **Dependencies:** Includes AGX compiler/linker/layout/tilebuffer/scratch/NIR-lowering interfaces and Gallium core structs, making it the cross-module contract.
- **Integration role:** Shared ABI between state setup, uniforms, query, streamout, batch submission, and resource hazard logic.
- **Risks:**  
  Very broad mutable structs increase coupling and regression surface; many invariants are implicit (bitmasks, generation counters, table ordering); packed uniform structs must stay ABI-consistent with lowering code.
- **Study notes:** Start from `agx_draw_uniforms`/`agx_stage_uniforms` to understand sysval plumbing, then dirty-bit enums, then batch/resource tracking helpers (`agx_batch_reads/writes`, writer map).

### FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_streamout.c`
- **Purpose:** Implements transform feedback/stream output target lifecycle and binding, plus draw-auto and primitive-count updates.
- **Important symbols/configuration:**  
  `agx_create_stream_output_target`, `agx_set_stream_output_targets`, `agx_batch_get_so_address`, `agx_draw_vbo_from_xfb`, `agx_primitives_update_direct`.
- **Dependencies:** Gallium stream-output interfaces, `u_prim` decomposition helpers, AGX batch resource tracking.
- **Integration role:** Supplies buffer addresses/sizes for GS/tess pre-raster programs and query/overflow accounting; connects streamout offsets to subsequent draw-auto.
- **Risks:**  
  Offset sentinel handling relies on Gallium’s `-1` convention in unsigned storage; CPU readback of offset buffer (`pipe_buffer_read`) introduces synchronization sensitivity.
- **Study notes:** Follow offset flow: set target offset → GPU updates offset buffer during streamout → `draw_vbo_from_xfb` reads it and computes vertex count via stride.

### FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_uniforms.c`
- **Purpose:** Uploads per-draw root/stage uniforms and vertex buffer-derived attribute base/clamp data.
- **Important symbols/configuration:**  
  `agx_upload_vbos`, `agx_upload_uniforms`, `agx_set_sampler_uniforms`, `agx_set_cbuf_uniforms`, `agx_set_ssbo_uniforms`.
- **Dependencies:** AGX batch/resource mapping/tracking, sampler heap allocation, format/half-float helpers.
- **Integration role:** Materializes CPU-side context state into GPU-visible uniform tables consumed by compiled shaders and prologs.
- **Risks:**  
  Correctness depends on robust clamp math and buffer size accounting; SSBO invalid slots are redirected to a sink buffer (safe but may hide app misuse); bindless sampler handle offsets are magic-numbered (`28 + ...`).
- **Study notes:** Correlate `agx_draw_uniforms` fields in header with where each field is populated here and in `agx_state.c`.

### FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/driinfo_asahi.h`
- **Purpose:** Driver-specific driconf options.
- **Important symbols/configuration:**  
  `DRI_CONF_NO_FP16(false)` under miscellaneous section.
- **Dependencies:** DRI option macro framework.
- **Integration role:** Exposes a runtime knob for disabling FP16 behavior paths.
- **Risks:** Minimal; behavior impact depends on where option is consumed elsewhere.
- **Study notes:** Find option consumption sites to understand exact shader/runtime effects.

### FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/meson.build`
- **Purpose:** Build definition for Gallium Asahi driver static library and dependency export.
- **Important symbols/configuration:**  
  `files_asahi` source list, `libasahi` static library flags/includes/deps, `driver_asahi` declared dependency with `-DGALLIUM_ASAHI`.
- **Dependencies:** NIR, Mesa util, AGX pack/lib/shaders, libdrm, Asahi winsys/compiler/layout/decode libs.
- **Integration role:** Assembles this directory’s modules into the Asahi Gallium driver and links into higher-level driver targets.
- **Risks:** Source list drift can silently omit new files; compile flags are shared across all listed units.
- **Study notes:** Use this as module inventory and link map before deep-diving call paths.

