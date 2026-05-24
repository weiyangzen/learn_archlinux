# Research: sources/graphics/mesa/src/intel/vulkan_hasvk/gfx8_cmd_buffer.c

Source group: `group-021579-26a678edd818`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/genX_gpu_memcpy.c`
- **Purpose:** Implements lightweight GPU-side memcpy using fixed-function vertex fetch + streamout (SOL), avoiding shader programs for small/internal copies.
- **Important symbols/config:** `gcd_pow2_u64` picks transfer granularity (`bs` = 4/8/16 bytes); `emit_common_so_memcpy` programs minimal 3D pipeline state; `emit_so_memcpy` binds src as VB index `32`, dst as SO buffer, emits `3DPRIMITIVE` pointlist with `VertexCountPerInstance = size / bs`.
- **Gen-specific behavior:** Heavy `#if GFX_VER` split for VF/SGVS/topology packets, SO offset reset semantics, and legacy register clear (`SO_WRITE_OFFSET0`) on <=7.
- **Dependencies:** `anv_batch_emit*`, `genX_pack` command structs, `intel_l3_config`, MOCS helpers, pipeline flush helpers, Vulkan command buffer state tracking.
- **Integration role:** Used both as standalone memcpy batch path (`emit_so_memcpy_init/fini`) and inline cmd-buffer path (`cmd_buffer_so_memcpy`) with L3 setup, VB flush workaround tracking, and dirty-state invalidation.
- **Risks/study notes:** Requires alignment (`size % 4 == 0`); only supports 4/8/16-byte element formats; correctness depends on required cache flush/workaround paths for gfx8/9 VB cache hazards.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/genX_pipeline.c`
- **Purpose:** Core pipeline state emission for graphics and compute pipelines on HasVK Intel gens, translating Vulkan pipeline state + shader metadata into GEN command packets.
- **Important symbols/config:** `emit_vertex_input`, `emit_urb_setup`, `emit_3dstate_*` family (VS/HS/TE/DS/GS/SBE/WM/PS/PS_EXTRA/CLIP/STREAMOUT), conversion tables (`vk_to_intel_*`), raster mode helpers (`raster_polygon_mode`, `rasterization_mode`, `ms_rasterization_mode`), blend setup (`emit_cb_state`), PMA-related `compute_kill_pixel`.
- **Gen-specific behavior:** Extensive `GFX_VER` paths for packet formats and workarounds (e.g., gen7 multisample/raster behavior, gen8 PS split packets, DG2 streamout WA).
- **Dependencies:** Shader prog-data structures (`elk_*_prog_data`), NIR XFB info, ISL formats/layouts, L3/URB config helpers, Vulkan state structs (`vk_*_state`), batch pack macros.
- **Integration role:** Central “compile-to-command-stream” layer invoked by higher-level pipeline creation (`graphics_pipeline_emit`, `compute_pipeline_emit`), producing prepacked state blobs consumed later by command buffer dynamic merges.
- **Risks/study notes:** Hardware constraints are encoded in subtle rules (64-bit vertex comp control padding, dual-source blend safety fallback, MIN/MAX blend-factor overrides, self-dependency depth/stencil ordering); regressions likely if dynamic-state and static prepack assumptions diverge.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/genX_query.c`
- **Purpose:** Implements Vulkan query pool lifecycle and query command emission/results for occlusion, timestamp, pipeline stats, transform feedback, primitives generated, and Intel/KHR performance queries.
- **Important symbols/config:** Query slot layout logic in `CreateQueryPool`; availability protocol (`query_is_available`, `wait_for_available`); CPU readback (`GetQueryPoolResults`); GPU-side resets/begin/end (`CmdResetQueryPool`, `CmdBeginQuery*`, `CmdEndQuery*`); GPU copy path (`CmdCopyQueryPoolResults` on >=75).
- **Performance-query specifics:** Separate layouts for `VK_QUERY_TYPE_PERFORMANCE_QUERY_INTEL` and `..._KHR`; KHR path uses multi-pass data and self-modifying MI relocations (`self_mod_locations`, `ANV_PERF_QUERY_OFFSET_REG`).
- **Dependencies:** `mi_builder`, PIPE_CONTROL/MI packet emitters, `intel_perf` query layout/result decode helpers, OS timing utilities, Vulkan device-loss/status checks.
- **Integration role:** Bridges GPU register snapshots and Vulkan query semantics, including availability/wait/partial behavior and multiview zero-fill requirements for extra indices.
- **Risks/study notes:** Synchronization-sensitive mixing of PIPE_CONTROL vs MI writes; explicit stalls added to avoid races; KHR copy-to-buffer path marked unimplemented (`UNREACHABLE`) and is a functional gap to track.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/genX_state.c`
- **Purpose:** Device/queue baseline state initialization plus shared state emitters (L3 config, multisample/sample patterns, sampler object creation).
- **Important symbols/config:** `init_render_queue_state` seeds render context packets; `emit_l3_config` programs partitioning registers per gen/platform; `emit_multisample`/`emit_sample_pattern` map Vulkan sample locations; `CreateSampler` builds `SAMPLER_STATE`, border color, optional YCbCr-plane-aware samplers.
- **Gen/platform behavior:** Distinct L3 register programming for >=8 vs <8 and HSW/BYT quirks; context-isolation register tweak on gfx8; sample pattern packet only for >=8.
- **Dependencies:** Intel L3/sample-position helpers, Vulkan sample-location utilities, format/ycbcr metadata, dynamic/reserved state pools, GEN register/packet packing.
- **Integration role:** Provides foundational state and object encoding consumed by pipeline/cmd paths; sampler encoding feeds descriptor sampling behavior across graphics/compute.
- **Risks/study notes:** Border color/custom color and format swizzle handling are easy regression points; L3 misprogramming can cause severe correctness/perf issues; queue init packets include hang-avoidance resets (e.g., WM_HZ_OP zeroing).

## `sources/graphics/mesa/src/intel/vulkan_hasvk/gfx7_cmd_buffer.c`
- **Purpose:** Gen7-specific dynamic graphics state flush/merge logic at command-buffer execution time.
- **Important symbols/config:** `get_depth_format`; `cmd_buffer_flush_dynamic_state` emits/merges dynamic SF, CC, line stipple, depth/stencil, index buffer, WM, multisample, blend state pointers; uses dynamic dirty-bit gating.
- **Dependencies:** Pipeline prepacked blobs (`pipeline->gfx7.*`), Vulkan dynamic graphics state (`MESA_VK_DYNAMIC_*` bits), helper conversion tables from `genX_pipeline.c`.
- **Integration role:** Applies per-draw/runtime dynamic overrides on top of precompiled pipeline state for gfx7/7.5 hardware semantics.
- **Risks/study notes:** Multiple state packets must remain consistent with pipeline static emission; primitive topology affects raster mode and WM settings; careful handling of integer RT AA restrictions and primitive-restart path differences for gfx75.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/gfx8_cmd_buffer.c`
- **Purpose:** Gen8+ dynamic graphics state flush path, including PMA fix control and gfx8 packet model differences.
- **Important symbols/config:** `cmd_buffer_enable_pma_fix` toggles `CACHE_MODE_1` with required pre/post PIPE_CONTROLs; `want_depth_pma_fix` encodes BDW PMA predicate; `cmd_buffer_flush_dynamic_state` emits/merges SF, RASTER, CC, WM_DEPTH_STENCIL, VF/IB, sample pattern, WM, PS_BLEND, BLEND_STATE pointers.
- **Dependencies:** Pipeline prepacked gfx8 state (`pipeline->gfx8.*`), dynamic state dirty tracking, depth/stencil optimization helper, extension checks (sample locations).
- **Integration role:** Runtime state specialization for gfx8 class hardware; ties depth/stencil dynamic state to PMA workaround enablement.
- **Risks/study notes:** PMA enable/disable sequencing is hazard-prone and flush-heavy; incorrect `ForceThreadDispatchEnable`/write-mask logic can affect fragment execution and queries; packet-field differences vs gfx7 are easy source of porting mistakes.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/meson.build`
- **Purpose:** Build orchestration for HasVK driver/library/tests, including generated Vulkan entrypoints and ICD manifests.
- **Important symbols/config:** `anv_hasvk_entrypoints` generator with device prefixes (`gfx7`, `gfx75`, `gfx8`, `doom64`); per-hw static libs built with `-DGFX_VERx10` and per-gen cmd buffer file selection; shared `libvulkan_intel_hasvk` links `libanv_hasvk_common` + per-hw libs.
- **Dependencies:** Mesa Vulkan generator scripts (`vk_entrypoints_gen`, `vk_icd_gen`), Intel/Mesa internal deps (`libisl`, `libintel_perf`, NIR/genxml/vulkan util/runtime/wsi libs), platform deps (X11/Wayland/Android switches).
- **Integration role:** Encodes multi-gen compilation strategy where common `genX_*` sources are specialized by preprocessor constants into separate static archives, then linked into one ICD.
- **Risks/study notes:** Build correctness depends on per-gen file matrix (`gfx7_cmd_buffer.c` for 70/75, `gfx8_cmd_buffer.c` for 80); entrypoint/device-prefix mismatch would break dispatch; ICD/devenv manifest generation is critical for runtime loader discovery.

