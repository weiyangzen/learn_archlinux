# Research: sources/graphics/mesa/src/amd/common/nir/ac_nir_prerast_utils.c

Source group: `group-020708-094649463a35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/amd/common/nir/ac_nir_prerast_utils.c`
- **Purpose:** Central AMD NIR utility layer for pre-raster stages (VS/TES/GS/NGG): collects output-store metadata, builds exports (position/params/primitive), manages LDS/shared output packing, and implements streamout + query accounting paths.
- **Important symbols/configuration:**
  - Output analysis/storage: `ac_nir_gather_prerast_store_output_info`, `ac_nir_compute_prerast_packed_output_info`, `ac_nir_create_output_phis`, `ac_nir_map_io_location`, `ac_nir_calc_io_off`.
  - Export paths: `ac_nir_export_position`, `ac_nir_export_parameters`, `ac_nir_export_primitive`, with `AC_EXP_FLAG_DONE`, `AC_EXP_FLAG_VALID_MASK`, `V_008DFC_SQ_EXP_*`.
  - Streamout/XFB: `ac_nir_get_sorted_xfb_info`, `ac_nir_emit_legacy_streamout`, `ac_nir_ngg_build_streamout_buffer_info`, `ac_nir_ngg_build_streamout_vertex`.
  - NGG/GS ops: `ac_nir_ngg_alloc_vertices_and_primitives` (+ GFX10 fully-culled workaround), `ac_nir_pack_ngg_prim_exp_arg`, `ac_nir_gs_shader_query`.
  - Const-output optimization: `ac_nir_is_const_output`, `ac_nir_get_const_output`, and skip-store/load helpers for GS/XFB shared memory.
- **Dependencies:** `ac_nir.h`, `ac_nir_helpers.h`, `amdgfxregs.h`, `nir_builder.h`, `nir_xfb_info.h`; heavily uses AMD-specific NIR intrinsics (exports, sendmsg, ordered atomics, query atomics, ring/shared/buffer ops).
- **Integration role:** Acts as shared backend lowering/runtime-emission logic tying frontend NIR output semantics to AMD hardware export/LDS/XFB/query mechanisms across gfx generations (notably GFX9/10/12 splits).
- **Risks/fragility:**
  - Many hard assumptions/asserts (e.g., `store_output`, no indirect indexing, lowered 64-bit, component/bit-size invariants).
  - Complex generation/stage conditionals (GS vs VS/TES, GFX9/10/12) are easy to regress.
  - Ordered XFB counter code (especially GFX12 fallback loop) is subtle and synchronization-heavy.
  - Packed-offset math depends on accurate masks (`components_mask`, `const_mask`, `xfb_lds_components_mask`); mismatch can corrupt LDS layout.
- **Study notes:** Trace in this order for comprehension: store-info gathering -> const/pack decisions -> position/param export emission -> XFB buffer accounting -> shared LDS access helpers.

### FILE: `sources/graphics/mesa/src/amd/common/nir/ac_nir_surface.c`
- **Purpose:** Computes metadata-surface addresses in NIR for DCC/CMASK/HTILE from pixel/texel coordinates, using hardware meta equations and address-config bits.
- **Important symbols/configuration:**
  - Core implementations: `gfx10_nir_meta_addr_from_coord`, `gfx9_nir_meta_addr_from_coord`.
  - Public wrappers: `ac_nir_dcc_addr_from_coord`, `ac_nir_cmask_addr_from_coord`, `ac_nir_htile_addr_from_coord`.
  - Key inputs: `gb_addr_config`, `gfx9_meta_equation`, `pipe_xor`, pitches/heights/slice sizes, coord defs.
  - Optional CMASK bit select out-param: `bit_position`.
- **Dependencies:** `ac_nir_surface.h`, `nir_builder.h`, `amdgfxregs.h`; uses register decode macros (e.g., pipe-interleave / num-pipes fields) and equation bit tables from `gfx9_meta_equation`.
- **Integration role:** Provides shader-side address generation primitives used when backend code must read/write compression metadata consistently with hardware tiling/swizzle rules.
- **Risks/fragility:**
  - Equation-driven bit assembly is sensitive to malformed equation data (`assert(num_bits <= 32)` etc.).
  - GFX split behavior is strict (HTILE path asserts `gfx_level >= GFX10`).
  - Arithmetic/shift assumptions (e.g., `util_logbase2(bpe)` usage) rely on valid power-of-two-like inputs and correct precomputed layout parameters.
- **Study notes:** Compare GFX9 vs GFX10 address construction: GFX9 builds per-bit XOR from equation coord descriptors; GFX10 iterates packed `gfx10_bits` masks and incorporates block/pipe xor differently.

### FILE: `sources/graphics/mesa/src/amd/common/nir/ac_nir_surface.h`
- **Purpose:** Public header declaring NIR helpers for metadata address computation (DCC, CMASK, HTILE).
- **Important symbols/configuration:** Prototypes for `ac_nir_dcc_addr_from_coord`, `ac_nir_cmask_addr_from_coord`, `ac_nir_htile_addr_from_coord`; requires `enum amd_gfx_level`, `gfx9_meta_equation`, and NIR defs/builders.
- **Dependencies:** `ac_surface.h`, `amd_family.h`, `nir_defines.h`; C/C++ linkage guards.
- **Integration role:** Stable interface boundary used by other AMD compiler/backend modules to call surface-address logic implemented in `ac_nir_surface.c`.
- **Risks/fragility:** Interface is small but parameter-heavy; callers must pass mutually consistent geometry/layout inputs and correct gfx generation.
- **Study notes:** Use this as the API map; implementation-specific behavior (generation split, bit_position semantics) lives entirely in the `.c` file.

