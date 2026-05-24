# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_debug_gfx_compute.c

Source group: `group-021126-32408b57432b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_blit.c`
- **Purpose:** Central blit/copy/decompression path for radeonsi graphics queue; handles color/depth metadata transitions (DCC/CMASK/FMASK/HTILE), copy-region fallback strategy, and mipmap generation.
- **Important symbols/config:** `si_blitter_begin/end`, `si_decompress_depth`, `si_blit_decompress_color`, `gfx6_decompress_textures`, `gfx11_decompress_textures`, `si_decompress_subresource`, `si_resource_copy_region`, `si_gfx_blit`; flags `SI_COPY/SI_BLIT/SI_DECOMPRESS` and `enum si_blitter_op`.
- **Dependencies:** `util_blitter`, Gallium `pipe_*` views/surfaces, format helpers, DCC/HTILE helpers (`vi_dcc_enabled`, `si_htile_enabled`), compute blit entry points (`si_compute_blit`, `si_compute_copy_image`), cache/barrier helpers.
- **Integration role:** Called before sampling/blitting/copying to ensure metadata state correctness; wired into context function table via `si_init_blit_functions`.
- **Risks:** Heavy GFX-level branching (`<GFX11`, `<GFX12`) with many asserts; recursion hazards mitigated by `blitter_running`; render-feedback handling disables DCC dynamically; coherence bugs are possible if dirty masks/barriers are missed.
- **Study notes:** Track the state machine around `dirty_level_mask`/`stencil_dirty_level_mask`; compare when code chooses in-place depth decompress vs DB->CB copy.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_compute.c`
- **Purpose:** Compute pipeline lifecycle: shader creation/async compilation, binding, scratch setup, register programming, and dispatch packet emission.
- **Important symbols/config:** `si_create_compute_state_async`, `si_create_compute_state_for_nir`, `si_switch_compute_shader`, `si_emit_dispatch_packets`, `si_launch_grid`; compute regs `COMPUTE_PGM_RSRC{1,2,3}`, `COMPUTE_TMPRING_SIZE`, dispatch initiator bits.
- **Dependencies:** NIR/TGSI conversion, shader cache, LLVM/ACO compile path, PM4 emit helpers, winsys BO list/CS APIs, SQTT/perfetto tracing.
- **Integration role:** Installed through `si_init_compute_functions` (`create/bind/launch_grid/...`); used by compute work and internal compute utilities (blits/clears).
- **Risks:** Scratch address patching requires mutex for non-base-register HW; implicit sync intentionally excludes bindless textures; indirect-dispatch cache behavior varies by GFX generation.
- **Study notes:** Read with `si_compute_blit.c` to see internal compute workloads; pay attention to GFX12 interleave/ping-pong dispatch knobs.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_compute_blit.c`
- **Purpose:** Compute-based internal blit/clear/copy helpers, including unaligned buffer copy/clear, FMASK expansion, DCC retile, and image clear/copy.
- **Important symbols/config:** `si_compute_begin_internal/end_internal`, `si_compute_clear_copy_buffer`, `si_compute_blit`, `si_compute_expand_fmask`, `si_retile_dcc`, `si_compute_clear_image`; shader caches `cs_dma_shaders` / `cs_blit_shaders`.
- **Dependencies:** `ac_nir_meta` dispatch planners (`ac_prepare_*`), compute state creation, image/SSBO binding helpers, internal barrier APIs, format reinterpretation utilities.
- **Integration role:** Fast path/fallback for `si_blit.c` and clear/copy ops; sets up safe internal compute execution without triggering recursive decompression logic.
- **Risks:** Format reinterpretation (float→uint/compressed/subsampled) is correctness-sensitive; FMASK/EQAA limitations; DCC/FMASK interactions can force extra passes.
- **Study notes:** Follow `dst_access/src_access` flags to understand when block-format-as-uint mode is required.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_cp_reg_shadowing.c`
- **Purpose:** Initializes CP register shadowing for context preemption/restore on user queues and kernel queues.
- **Important symbols/config:** `si_init_cp_reg_shadowing`; userq path (`userq_f32_*` hooks, LOAD_* packets), kernelq path (shadow buffer allocation, shadowing preamble creation, preemption setup).
- **Dependencies:** PM4 builder (`ac_pm4_*`), winsys queue-specific hooks, shadowed-reg constants (`ac_shadowed_regs.h`), CP DMA/buffer barriers.
- **Integration role:** Invoked during gfx context init before normal command submission state is finalized.
- **Risks:** Firmware/generation quirks (explicit handling for GFX11.5/11.7); failure paths are fatal to context init; behavior differs significantly by queue mode.
- **Study notes:** Compare userq vs kernelq flows; note when preamble state is freed or re-emitted.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_debug_gfx_compute.c`
- **Purpose:** Debug/log infrastructure for shader binaries, descriptor snapshots, framebuffer state, and wave-annotated disassembly during hangs.
- **Important symbols/config:** `si_replace_shader` (`RADEON_REPLACE_SHADERS`), `si_log_draw_state`, `si_log_compute_state`, `si_dump_annotated_shaders`, descriptor log chunk types.
- **Dependencies:** `ac_rtld` disasm section parsing, `ac_get_wave_info`, `u_log` chunk framework, winsys BO map/unmap for binary dumps.
- **Integration role:** Used when tracing/logging is enabled; keeps shader/program references alive across deferred log printing.
- **Risks:** Debug code can be expensive; environment-driven shader replacement can abruptly `exit(1)` on malformed input; mostly non-production paths but high diagnostic value.
- **Study notes:** The descriptor dump compares CPU list vs uploaded GPU list to detect corruption.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_gfx.h`
- **Purpose:** Public gfx-side interface header for radeonsi context/screen/compute/blit/sqtt modules.
- **Important symbols/config:** `enum si_blitter_op`; declarations for blit/decompress/copy/sqtt/screen/context init; inline helpers `si_need_gfx_cs_space` and `si_select_draw_vbo`.
- **Dependencies:** `si_pipe.h`, blake3/NIR/sqtt-related shared headers/macros (`MESAPROC`, `TAIL*`).
- **Integration role:** Contract surface tying together multi-file gfx implementation.
- **Risks:** Inline CS-space heuristic (`reserve_dw`) is conservative and can influence flush frequency; declaration drift can break cross-module integration.
- **Study notes:** Use as navigation index when mapping where each path is implemented.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_gfx_context.c`
- **Purpose:** Per-context setup/teardown for gfx/compute functionality, command streams, shaders, state objects, and caches.
- **Important symbols/config:** `si_init_gfx_context`, `si_fini_gfx_context`, `si_init_aux_async_compute_ctx`, LLVM compiler helpers.
- **Dependencies:** winsys CS creation/destruction, module init functions (`si_init_*_functions`), reg shadowing init, SQTT/utrace, resource allocations (rings/scratch/blitter/hash tables).
- **Integration role:** Main runtime bootstrap for a context; chooses gfx vs compute queue mode and wires Gallium callbacks.
- **Risks:** Large init sequence with many allocation points and hardware-family conditionals; queue-selection quirks (e.g., Raven path) are fragile; cleanup must match partial init correctly.
- **Study notes:** Initialization order matters: CS creation -> module hooks -> reg shadowing -> begin CS -> runtime caches.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_gfx_screen.c`
- **Purpose:** Screen-wide capability/config initialization: compiler choice (ACO/LLVM), shader cache, NIR options, driver caps, compile thread pools.
- **Important symbols/config:** `radeonsi_shader_debug_options`, `si_init_screen_nir_options`, `si_init_*_caps`, `si_init_gfx_screen`, `si_fini_gfx_screen`, disk-cache key construction.
- **Dependencies:** disk cache, LLVM/ACO detection, util queues, CPU caps, debug env parsing, shader/perfcounter subsystems.
- **Integration role:** One-time driver screen bring-up; publishes Gallium caps and shader compilation services used by contexts.
- **Risks:** Extensive env/debug option matrix can alter behavior significantly; feature gating by gfx generation/family is dense; thread-queue sizing influences compile latency.
- **Study notes:** Correlate reported caps with generation gates and debug flags (`AMD_DEBUG`, `AMD_FORCE_SHADER_USE_ACO`, `EQAA`).

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_mesh_shader.c`
- **Purpose:** Task/Mesh shader pipeline execution on radeonsi, including task+mesh dual-queue flows, packet emission, rings/scratch management, and dispatch variants.
- **Important symbols/config:** `si_create_ts_state`/`bind`/`delete`, `si_draw_mesh_tasks`, `si_emit_draw_mesh_tasks_*_packets`, `si_emit_draw_mesh_shader_only_packets`, task ring/preamble/scratch helpers.
- **Dependencies:** compute shader infrastructure, PM4 packet helpers, shader selection/update path, texture decompress hooks, SQTT markers, winsys gang CS.
- **Integration role:** Enabled via `si_init_task_mesh_shader_functions`; plugs task/mesh APIs into context and reuses NGG-centric gfx state.
- **Risks:** Complex generation-specific SGPR/register layouts and packet forms; gang-CS synchronization (`task_wait_count`) correctness is critical; indirect path cache/barrier handling must be exact.
- **Study notes:** Follow the two execution modes separately: task+mesh (ACE + gfx coordination) vs mesh-only direct/indirect dispatch.

