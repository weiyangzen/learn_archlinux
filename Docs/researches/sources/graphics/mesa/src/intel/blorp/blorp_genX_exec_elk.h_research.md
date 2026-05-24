# Research: sources/graphics/mesa/src/intel/blorp/blorp_genX_exec_elk.h

Source group: `group-021463-c6f3c6e5aebb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/blorp/blorp_elk.c`

- **Purpose:** ELK-specific BLORP compiler bridge: wires NIR shader compilation (FS/VS/CS), legacy SF program handling, and special layered-clear VS generation into `blorp_context`.
- **Important symbols/configuration:**
  - `blorp_nir_options_elk` returns stage-specific NIR options from `elk_compiler`.
  - `blorp_compile_fs_elk` builds `elk_fs_prog_key`, preprocesses NIR, sets pre-gen6 WM fields (`iz_lookup`, `input_slots_valid`), compiles via `elk_compile_fs`.
  - `blorp_compile_vs_elk` computes VUE map with `elk_compute_vue_map`, compiles via `elk_compile_vs`.
  - `blorp_compile_cs_elk` lowers uniforms/intrinsics, enforces `blorp_wm_inputs` layout assumptions, rewrites `load_base_workgroup_id` to zero.
  - `blorp_ensure_sf_program_elk` builds/compiles legacy SF pass-through shader for `< gfx6`.
  - `blorp_params_get_layer_offset_vs_elk` synthesizes a VS in NIR that computes `VARYING_SLOT_LAYER = base_layer + instance`.
  - `blorp_init_elk` installs ELK callbacks into `blorp->compiler`.
- **Dependencies:** `blorp_priv.h`, `blorp_nir_builder.h`, ELK compiler APIs (`elk_compile_*`, `elk_preprocess_nir`), Intel NIR lowering (`elk_nir_lower_cs_intrinsics`), debug flags.
- **Integration role:** Backend specialization layer used by generic BLORP codepaths to obtain ELK machine kernels and prog_data blobs.
- **Risks:** heavy generation-dependent behavior (`ver < 6` paths), strict struct-layout coupling (`STATIC_ASSERT` on `blorp_wm_inputs`), manual lifetime handling (`base.param` temp buffer freed/reset), and shader-key correctness impacts cache reuse.
- **Study notes:** Compare with BRW init path to see backend-neutral vs backend-specific boundaries; trace `params_get_layer_offset_vs` callers during layered clears.

## FILE: `sources/graphics/mesa/src/intel/blorp/blorp_genX_exec_brw.h`

- **Purpose:** Gen-templated BRW BLORP batch emitter implementing full execution paths: 3D rectangle draw, compute walker, and Gfx12+ blitter ops.
- **Important symbols/configuration:**
  - Helper contract: host driver must provide alloc/emit/reloc/flush/measurement and dynamic-state hooks.
  - Emission macros (`blorp_emit`, `blorp_emitn`, `blorp_emit_dynamic`) abstract packet construction from `genX_pack`.
  - `emit_urb_config`, `blorp_emit_*_config` build 3D pipeline state (VS/SF/SBE/PS/depth/blend/sampler/viewport).
  - Surface/binding setup: `blorp_emit_surface_state`, `blorp_setup_binding_table`, depth/stencil state emission.
  - HiZ sequence: `blorp_emit_gfx8_hiz_op` includes required command ordering and workaround `PIPE_CONTROL`s.
  - Compute path: `blorp_exec_compute` handles push constants, interface descriptors, and version split (`COMPUTE_WALKER` vs `MEDIA_VFE` + `GPGPU_WALKER`).
  - Blitter path: `blorp_xy_block_copy_blt` / `blorp_xy_fast_color_blt` for Gfx12+ with aux/compression/tile handling.
- **Dependencies:** Intel devinfo/workaround tables, ISL surface/state helpers, BRW prog_data/dispatch helpers, genxml packet definitions.
- **Integration role:** Core execution engine for modern Intel backend; consumed by per-gen wrappers that expose concrete `blorp_exec`.
- **Risks:** extremely stateful command sequencing, many generation/workaround assertions, aux/clear-address corner cases, and conditional packet field semantics that can hang GPU if misordered.
- **Study notes:** Read in three passes: (1) helper contract/macros, (2) 3D+HiZ path, (3) compute/blitter path; keep PRM comments as authoritative rationale for required barriers.

## FILE: `sources/graphics/mesa/src/intel/blorp/blorp_genX_exec_elk.h`

- **Purpose:** ELK-oriented execution header (Gfx <= 8) for BLORP 3D/compute emission with legacy packet differences; explicitly no blitter mode.
- **Important symbols/configuration:**
  - Compile-time guard: `#if GFX_VER > 8` error.
  - Same emitter macro pattern as BRW, but uses ELK state headers and older packet variants.
  - URB setup diverges for `<7` vs `>=7`; includes IVB-specific pre-VS `PIPE_CONTROL` rule.
  - Vertex element setup handles pre-gfx6 NDC slot and generation-specific component controls.
  - PS/WM configuration split across `>=8`, `>=7`, `<=6` with different dispatch/control fields.
  - Compute supported only `>=7` via MEDIA pipeline (`MEDIA_VFE_STATE`, CURBE, IDD, `GPGPU_WALKER`).
  - HiZ optimized path only for `>=8`.
- **Dependencies:** ELK compiler/prog_data APIs, ISL helpers, Intel compute/L3/sample-position utilities, genxml packets.
- **Integration role:** Legacy Intel backend execution implementation parallel to BRW header, selected by ELK builds.
- **Risks:** dense generation forks increase regression risk; several paths rely on legacy hardware quirks (SNB/IVB offsets, register copy fallback); no blitter fallback path here.
- **Study notes:** Diff against BRW header to isolate true backend differences vs shared BLORP concepts.

## FILE: `sources/graphics/mesa/src/intel/blorp/blorp_nir_builder.h`

- **Purpose:** Small NIR utility layer for BLORP shader construction.
- **Important symbols/configuration:**
  - `blorp_nir_init_shader`: initializes a simple NIR shader with backend-provided options and sets FS origin upper-left.
  - `blorp_nir_txf_ms_mcs`: emits Intel MCS texture fetch intrinsic (`nir_texop_txf_ms_mcs_intel`), with coord width and u16 conversion for newer gens.
  - `blorp_nir_mcs_is_clear_color`: decodes MCS clear-color encoding for sample counts 2/4/8/16.
- **Dependencies:** `nir_builder`, `intel_device_info`, `blorp_priv`.
- **Integration role:** Shared helper used by BLORP shader generators (clear/blit/resolve and ad-hoc shaders like layer-offset VS).
- **Risks:** sample-count-specific bit tests must match hardware encoding; incorrect coord typing/path on new gens can break MCS resolves.
- **Study notes:** Cross-check callers to see where MCS predicate controls fast-clear/resolve behavior.

## FILE: `sources/graphics/mesa/src/intel/blorp/blorp_priv.h`

- **Purpose:** Internal BLORP contract header: core structs, keys, shader input layouts, compiler callback interface, and utility helpers.
- **Important symbols/configuration:**
  - `struct blorp_compiler` function table (`nir_options`, `compile_fs/vs/cs`, optional `ensure_sf_program`, `params_get_layer_offset_vs`).
  - Binding table indices (`BLORP_RENDERBUFFER_BT_INDEX`, `BLORP_TEXTURE_BT_INDEX`, `BLORP_TEXBUF_BT_INDEX`).
  - `struct blorp_surface_info` and `struct blorp_params` define the full operation state (surfaces, aux ops, shader payloads, program handles/data).
  - `struct blorp_wm_inputs` layout (includes required trailing `subgroup_id`).
  - Key types: `blorp_base_key`, `blorp_blit_prog_key`, shader/pipeline enums.
  - Inline helpers: operation-type predicates, CS local size policy, callback wrappers.
- **Dependencies:** BLORP public API (`blorp.h`), NIR types, ISL types, Intel measure.
- **Integration role:** Shared ABI-like backbone between BLORP frontend setup, shader compilation, and backend emitters.
- **Risks:** layout/offset coupling across CPU-side structs and GPU shader expectations; key-structure evolution affects shader cache behavior; many booleans/enums encode subtle format/aux workarounds.
- **Study notes:** Treat this as the map before reading other BLORP files; most cross-file assumptions originate here.

## FILE: `sources/graphics/mesa/src/intel/blorp/blorp_shaders.cl`

- **Purpose:** OpenCL source for BLORP shared shader helpers compiled into SPIR-V for NIR ingestion.
- **Important symbols/configuration:**
  - `blorp_check_in_bounds(uint4 bounds_rect, uint2 pos)` performs rectangle inclusion test `[x0,x1) x [y0,y1)`.
- **Dependencies:** Mesa libcl headers, NIR define headers, shader enum headers.
- **Integration role:** Provides reusable shader-side utility logic (likely for kill/discard bounds checks in blit/clear programs).
- **Risks:** minimal; correctness hinges on inclusive/exclusive boundary convention matching CPU setup.
- **Study notes:** Verify generated `blorp_shaders.{h,cpp}` usage sites to confirm where the helper is inlined.

## FILE: `sources/graphics/mesa/src/intel/blorp/meson.build`

- **Purpose:** Build orchestration for BLORP libraries and generated shader artifacts.
- **Important symbols/configuration:**
  - Builds `blorp_shaders.spv` via `prog_mesa_clc`, then generates `blorp_shaders.cpp/.h` via `prog_vtn_bindgen2`.
  - `libblorp` (BRW path) includes common files + `blorp_genX_exec_brw.h`/`blorp_brw.c`.
  - Optional `libblorp_elk` gated by `with_intel_elk`, includes ELK-specific files.
  - Exposes dependencies `idep_intel_blorp` and `idep_intel_blorp_elk`.
- **Dependencies:** NIR headers, genxml, mesautil, intel device libs, generated BLORP shaders.
- **Integration role:** Connects source layout to final static libraries and generated shader code consumed by runtime BLORP.
- **Risks:** mismatch between generated shader headers and consumers, or feature-gated ELK build divergence when `with_intel_elk` is toggled.
- **Study notes:** Useful pivot for understanding component boundaries: common BLORP core vs backend-specific compilation units.

