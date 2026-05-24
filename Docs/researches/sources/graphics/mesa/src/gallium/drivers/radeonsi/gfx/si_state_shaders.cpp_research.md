# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_state_shaders.cpp

Source group: `group-021130-5a2596762489`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_state_shaders.cpp`

**Purpose**
- Central radeonsi graphics-shader state orchestration: shader variant selection/compilation, per-stage PM4 register programming, shader-key derivation from pipeline state, and runtime GPU resource setup (rings, scratch, tessellation IO layout).
- Bridges NIR/TGSI shader selectors to hardware-specific executable state across legacy GS and NGG paths (GFX6 through GFX12).

**Important symbols/configuration**
- Wave size policy: `si_determine_wave_size` (subgroup API constraints, divergent loops, workgroup divisibility, debug/profile overrides, GFX-specific heuristics).
- Stage PM4 builders: `si_shader_ls/hs/es/gs_legacy/vs_legacy/ps`, `gfx10_shader_ngg`, plus emitters for GFX10/11/12 (`gfx10_emit_shader_ngg`, `gfx11_dgpu_emit_shader_ngg`, `gfx12_emit_shader_ngg`, PS emit variants).
- Variant system: `si_shader_select_with_key` (templated key compare with/without inlined uniforms), async optimized variants, fallback to unoptimized variant, per-selector variant arrays and fences.
- Key mutation paths: VS/PS/TES/GS key updates (`si_vs_key_update_inputs`, `si_get_vs_key_outputs`, PS prolog/epilog updates from blend/DSA/rasterizer/sample shading).
- Tessellation layout: `si_update_tess_io_layout_state`, `si_shader_lshs_vertex_stride`, patch-vertex handling.
- Runtime buffers/rings: `si_update_gs_ring_buffers`, `si_update_spi_tmpring_size`, `si_update_scratch_relocs`, `si_emit_spi_ge_ring_state`.
- Binding lifecycle: `si_bind_*_shader`, `si_update_ngg`, `si_update_common_shader_state`, `si_destroy_shader_selector`.

**Dependencies**
- AMD common/register helpers: `ac_pm4_*`, `ac_shader_*`, `sid.h` register field macros, `si_build_pm4.h`.
- NIR and translation/serialization: `nir.h`, `nir_serialize.h`, `tgsi_to_nir.h`, `si_nir_gather_info`.
- Mesa/util infra: async queue/fence (`util_queue_*`), hash table (fixed-function TCS cache), BLAKE3 (shader/IR cache key paths), debug callback plumbing.
- Context-wide state from `si_context` and `si_screen` drives all decisions (gfx level, debug/profile flags, pipeline/raster/blend state, streamout/tess/ngg toggles).

**Integration role**
- Called from Gallium state creation/bind hooks (`create_*_state`, `bind_*_state`, `delete_*_state`) and atom emit pipeline.
- Produces hardware-ready PM4 packets and tracked register state for command submission.
- Ensures shader executable/variant coherence with dynamic API state (primitive type, interpolation, clip/cull, streamout, dual-source blend, alpha-to-coverage, etc.).
- Coordinates cross-stage behavior (merged LS-HS, ES-GS, NGG vertex/mesh/geometry paths).

**Risks**
- High generation-conditional complexity (GFX10/11/12 register differences) makes regressions easy when touching shared logic.
- Async compilation + variant caching correctness relies on fence/mutex ordering; subtle race hazards if altered.
- Wrong PS input/VGPR/interp programming can hard hang GPU (asserts explicitly guard this).
- NGG/legacy transitions require strict flush/barrier sequencing (`VGT_FLUSH` workarounds); missing barriers can corrupt draws.
- Shader-key explosion risk (inlined uniform variants); code caps variants and disables inlining adaptively.
- Scratch/ring relocation paths modify uploaded shader binaries and PM4 state dynamically; stale binding risk if update order changes.

**Study notes**
- Trace critical runtime path: `si_bind_*` -> key update -> `si_shader_select` -> compile/select variant -> `si_shader_init_pm4_state` -> atom emit.
- Compare legacy GS vs NGG split first; then compare GFX10/11/12 emitter differences.
- Focus on `union si_shader_key` fields (`mono`, `opt`, `part`) and where each field is consumed.
- Pay attention to comments documenting hardware hazards/bugs (`#6457`, NGG/legacy flush, PS interpolation constraints).

