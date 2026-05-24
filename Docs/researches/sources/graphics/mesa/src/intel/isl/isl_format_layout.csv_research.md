# Research: sources/graphics/mesa/src/intel/isl/isl_format_layout.csv

Source group: `group-021538-6789386f3327`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/intel/isl/isl_format_layout.csv`
- **Purpose**: Canonical format metadata table for Intel ISL formats (bit size, block geometry, channel typing/order, color space, compression class).
- **Important symbols/config**:
  - Core columns: `bpb`, `bw/bh/bd`, per-channel type-width (`un8`, `sf16`, etc.), `order`, `space`, `txc`.
  - Includes standard color, depth/stencil-like typeless encodings, compressed formats (BC/ETC/ASTC), media/YUV, and auxiliary/meta formats (`HIZ`, `MCS_*`, `GFX*_CCS_*`).
- **Dependencies**: Consumed by ISL format helpers (`isl_format_get_layout()` and related format capability checks); likely generation/input data for enum/layout lookup code.
- **Integration role**: Drives most layout/alignment/tiling logic in generation-specific code via `bpb`, block sizes, compression kind, and colorspace.
- **Risks**:
  - Data correctness is critical; a single typo can miscompute pitch/alignment or enable illegal tilings.
  - Contains special cases (`bpb=0` placeholders like `PLANAR_420_*`, `RAW`) requiring explicit handling elsewhere.
  - Suspicious entries should be audited (example: `R16G16_SSCALED` shows `ss6` for `g`, likely nonstandard).
- **Study notes**: Trace any surprising runtime behavior back to this table first; especially check `bpb % 3` formats (24/48/96bpp) and `txc` class because many tiling/compression paths branch on those.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_genX_helpers.h`
- **Purpose**: Per-generation helper routines for encoding surface-state alignment enums, qpitch calculation, and render compression format mapping.
- **Important symbols/config**:
  - `isl_encode_halign`, `isl_encode_valign`: map numeric alignments to HW enum tokens with `#if GFX_VER*` gating.
  - `isl_get_image_alignment`: converts ISL surface alignment to the exact semantic units expected by each generation (samples/elements/bytes).
  - `isl_get_qpitch`: generation/layout-specific QPitch derivation with notable stencil/W-tiling workaround on Gfx9+.
  - `isl_get_render_compression_format`: two major implementations (`GFX_VER >= 20` vs `GFX_VERx10 >= 125`) with explicit format→CMF mapping.
- **Dependencies**: `isl_surf`, tiling helpers (`isl_tiling_is_*`), format layout lookup, genxml enum constants (`HALIGN_*`, `CMF_*`), compile-time `GFX_VER` macros.
- **Integration role**: Shared by gen-specific surface-state packers; centralizes tricky encoding policy and avoids duplicating PRM-rule translations.
- **Risks**:
  - Large switch tables must stay in sync with supported formats; missing entries hit `UNREACHABLE`.
  - Unit interpretation changes by gen (bytes vs elements vs samples) can silently break rendering if misapplied.
  - Workarounds/documented oddities are embedded here; refactors can regress hardware quirks.
- **Study notes**: When debugging wrong alignment/QPitch/compression on a given platform, inspect this header under the active compile-time `GFX_VER` path first.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_genX_priv.h`
- **Purpose**: Declares gen-specialized ISL entry points for state emission/fill routines via `isl_genX(...)` naming.
- **Important symbols/config**:
  - Declares `surf_fill_state_s`, `buffer_fill_state_s`, `emit_depth_stencil_hiz_s`, `null_fill_state_s`, `emit_cpb_control_s`.
- **Dependencies**: Included repeatedly through macro expansion from `isl_priv.h`; relies on `genX`/`isl_genX` macro naming scheme.
- **Integration role**: Interface contract between generic dispatch and per-generation implementations.
- **Risks**: Signature drift between declaration and generated/implemented functions can break builds across multiple inclusion passes.
- **Study notes**: This file is intentionally “include-multiple-times”; include discipline matters.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_gfx12.c`
- **Purpose**: Gfx12/Gfx12.5 policy for tiling compatibility filtering and image alignment selection.
- **Important symbols/config**:
  - `isl_gfx125_filter_tiling`: applies usage/format/dimension/sample constraints to tiling flags.
  - `isl_gfx125_choose_image_alignment_el`: detailed alignment rules for Tile64, depth/stencil/CPB, NPOT bpb, CCS/linear paths.
  - `isl_gfx12_choose_image_alignment_el`: Gfx12 path, delegates fallback to `isl_gfx9_choose_image_alignment_el`.
- **Dependencies**: `isl_priv.h`, `isl_gfx9.h`, format helpers, usage predicates, `_isl_surf_info_supports_ccs`.
- **Integration role**: Selected by surface init path for modern gens; determines legal tiling and memory footprint.
- **Risks**:
  - Strict coupling to PRM rules and edge-case bans (`YUV + Tile64`, multisample requiring Tile64).
  - Incorrect alignment causes invalid programming or corruption.
- **Study notes**: Compare with gfx20 implementation to see what remained stable vs changed (mostly Tile64 token and workaround behavior).

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_gfx12.h`
- **Purpose**: Public prototypes for Gfx12/Gfx12.5 helpers.
- **Important symbols/config**: function declarations for `filter_tiling` and `choose_image_alignment_el`.
- **Dependencies**: `isl.h`, C/C++ extern guards.
- **Integration role**: Header boundary for callers/dispatch code.
- **Risks**: Minimal; mostly ABI/compile consistency.
- **Study notes**: Keep in lockstep with `isl_gfx12.c`.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_gfx20.c`
- **Purpose**: Xe2+ (`GFX_VERX10 >= 200`) tiling filtering and alignment policy.
- **Important symbols/config**:
  - `isl_gfx20_filter_tiling`: near-gfx125 logic but uses `ISL_TILING_64_XE2_BIT`.
  - `isl_gfx20_choose_image_alignment_el`: includes Xe2 workaround `WA_22018390030` forcing `VALIGN=8` for certain fast-clearable Tile4 color surfaces unless debug-disabled.
- **Dependencies**: `intel_debug`, `isl_priv.h`, workaround query (`intel_needs_workaround`), format/layout helpers.
- **Integration role**: Generation-specific policy layer for newer hardware capabilities/quirks.
- **Risks**:
  - Workaround predicates are complex (debug flags, dim, tiling, fast-clear capability).
  - Tile64 alias changes across generations can cause subtle mismatches in shared code.
- **Study notes**: Audit all code paths that still key on old Tile64 constants when adding Xe2 features.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_gfx20.h`
- **Purpose**: Prototypes for Xe2 tiling/alignment helpers.
- **Important symbols/config**: `isl_gfx20_filter_tiling`, `isl_gfx20_choose_image_alignment_el`.
- **Dependencies**: `isl.h`.
- **Integration role**: Declared interface consumed by dispatch/initialization logic.
- **Risks**: Low; declaration correctness only.
- **Study notes**: Keep synchronized with `.c` and dispatch switches in `isl_priv.h`.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_gfx4.c`
- **Purpose**: Gfx4/5 legacy policies for MSAA, tiling, and image alignment.
- **Important symbols/config**:
  - `isl_gfx4_choose_msaa_layout`: no MSAA support (`ISL_MSAA_LAYOUT_NONE`).
  - `isl_gfx4_filter_tiling`: depth/stencil requires `Y0`; display disallows Y; high-bpp RT limits.
  - `isl_gfx4_choose_image_alignment_el`: fixed alignments (compressed `1x1`, else `4x2`).
- **Dependencies**: `isl_priv.h`, usage predicates, format layout checks.
- **Integration role**: Old-gen compatibility path for surface initialization.
- **Risks**: Legacy constraints are brittle; accidental modernization can break old platforms.
- **Study notes**: Alignment is non-programmable here; many later assumptions don’t apply.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_gfx4.h`
- **Purpose**: Declarations for gfx4 helpers.
- **Important symbols/config**: `choose_msaa_layout`, `filter_tiling`, `choose_image_alignment_el`.
- **Dependencies**: `isl.h`.
- **Integration role**: Interface exposure for legacy generation logic.
- **Risks**: Low.
- **Study notes**: Ensure callers pass `tiling` (not `tile_info`) in this older API shape.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_gfx6.c`
- **Purpose**: Sandy Bridge generation MSAA/layout alignment rules.
- **Important symbols/config**:
  - `isl_gfx6_choose_msaa_layout`: multisample only on 2D, non-linear tiled, no mips; uses interleaved layout.
  - `isl_gfx6_choose_image_alignment_el`: rule table derivation with special handling for compressed, stencil, depth, and multisample.
- **Dependencies**: `isl_priv.h`, format MSAA capability checks.
- **Integration role**: Mid-generation transition point where MSAA appears but is still heavily constrained.
- **Risks**: Any mismatch with PRM restrictions can produce invalid surface states.
- **Study notes**: Vertical alignment semantics differ from later gens; keep historical context when comparing bugs across platforms.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_gfx6.h`
- **Purpose**: Prototypes for gfx6 MSAA/alignment helpers.
- **Important symbols/config**: `isl_gfx6_choose_msaa_layout`, `isl_gfx6_choose_image_alignment_el`.
- **Dependencies**: `isl.h`.
- **Integration role**: Compile-time contract.
- **Risks**: Low.
- **Study notes**: No separate filter function declared here (gfx6+ filtering lives in gfx7 file).

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_gfx7.c`
- **Purpose**: Ivybridge/Haswell-era MSAA, tiling filtering (shared gfx6+ function), and alignment policy.
- **Important symbols/config**:
  - `gfx7_format_needs_valign2`: format restriction helper (YUV, IVB `R32G32B32_FLOAT`).
  - `isl_gfx7_choose_msaa_layout`: chooses array vs interleaved with multiple PRM-driven constraints.
  - `isl_gfx6_filter_tiling`: despite name, handles IVB+ filtering with many generation-conditional rules/workarounds.
  - `isl_gfx7_choose_image_alignment_el`: explicit depth/stencil/compressed table + HALIGN/VALIGN decisions.
- **Dependencies**: `isl_priv.h`, platform checks (`ISL_DEV_IS_HASWELL`, SKL GT checks), usage predicates.
- **Integration role**: Central policy node reused across several generations for tiling eligibility.
- **Risks**:
  - Dense set of conditional workarounds (3D storage TileYs/Yf issue, 16K width RT corruption, VALIGN restrictions).
  - Function naming (`isl_gfx6_filter_tiling` in gfx7 file) can mislead maintainers.
- **Study notes**: This is high-value for regression triage; many “policy exceptions” accumulated here.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_gfx7.h`
- **Purpose**: Declarations for gfx7 logic, including shared `isl_gfx6_filter_tiling`.
- **Important symbols/config**: exposes `isl_gfx6_filter_tiling`, `isl_gfx7_choose_msaa_layout`, `isl_gfx7_choose_image_alignment_el`.
- **Dependencies**: `isl.h`.
- **Integration role**: Header bridge for mixed naming historical reasons.
- **Risks**: Naming confusion may cause wrong include/expectation.
- **Study notes**: Keep callsites clear on which generation actually uses each function.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_gfx8.c`
- **Purpose**: Broadwell+ MSAA layout choice and alignment rules with aux/compression considerations.
- **Important symbols/config**:
  - `isl_gfx8_choose_msaa_layout`: render targets force array MSAA, depth/stencil/HIZ force interleaved.
  - `isl_gfx8_choose_image_alignment_el`: CCS alignment special case; otherwise depth/stencil/compressed/general HALIGN/VALIGN with aux and bug workaround (`GEN_BUG_1406667188`).
- **Dependencies**: `isl_priv.h`, format/tiling helpers.
- **Integration role**: Base logic later reused/extended by gfx9.
- **Risks**:
  - HALIGN defaults plus auxiliary restrictions can conflict if not carefully ordered.
  - Implicit assumptions about cache alignment are noted in comments as uncertain.
- **Study notes**: Compare with gfx9 for semantic shift in compressed format alignment units.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_gfx8.h`
- **Purpose**: gfx8 function declarations.
- **Important symbols/config**: `choose_msaa_layout`, `choose_image_alignment_el`.
- **Dependencies**: `isl.h`.
- **Integration role**: Interface for dispatch and gfx9 fallback paths.
- **Risks**: Low.
- **Study notes**: Widely reused by later gen code.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_gfx9.c`
- **Purpose**: Skylake+ alignment logic layered on top of gfx8 behavior.
- **Important symbols/config**:
  - `isl_gfx9_choose_image_alignment_el`: handles CCS alignments, std-Y tile alignment, special 1D layout (`64x1x1`), compressed format alignment in block units (`4x4`), otherwise delegates to gfx8.
- **Dependencies**: `isl_gfx8.h`, `isl_priv.h`, tile info structures.
- **Integration role**: Transitional model where alignment unit semantics change for compressed formats and tiled-resource modes.
- **Risks**:
  - Mixing pixel vs block units is easy to mis-handle.
  - Delegation to gfx8 means behavior depends on call ordering and earlier guards.
- **Study notes**: Key file for understanding post-gfx9 element-based alignment semantics.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_gfx9.h`
- **Purpose**: Prototype for gfx9 alignment chooser.
- **Important symbols/config**: `isl_gfx9_choose_image_alignment_el`.
- **Dependencies**: `isl.h`.
- **Integration role**: Exported for use by gfx12 code and core selection logic.
- **Risks**: Low.
- **Study notes**: Single-function header; very focused.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_priv.h`
- **Purpose**: Internal ISL core header: utility math/helpers, generation dispatch macros, private function declarations, and repeated include machinery for genX declarations.
- **Important symbols/config**:
  - Function pointer typedefs for state emit/fill hooks.
  - `isl_genX_declare_get_func` dispatch macro mapping `ISL_GFX_VERX10` to concrete `isl_gfx*_*`.
  - Utility functions/macros: alignment, gcd/lcm, minify, extent conversion.
  - `notify_failure`/`print_info` diagnostics.
  - Multi-pass inclusion of `isl_genX_priv.h` with `genX` remaps for all supported gens.
- **Dependencies**: `intel_device_info`, `util/macros`, public `isl.h`.
- **Integration role**: Backbone of ISL internals; most generation-dependent behavior routes through this file.
- **Risks**:
  - Dispatch switch must stay updated for new generations.
  - Macro-heavy include pattern is powerful but fragile for refactors/tooling.
- **Study notes**: Start here to understand how generic APIs pick generation-specific implementations.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_query.c`
- **Purpose**: CLI utility to inspect ISL surface creation and derived parameters.
- **Important symbols/config**:
  - Argument parsing for platform, dim/format/size/samples/levels/pitch/usages.
  - `usages_control` maps usage strings to bitmask flags.
  - Calls `isl_device_init`, `isl_surf_init`, then prints computed surface/tile details.
  - `-F/--list-formats` enumerates formats with nonzero `bpb`.
- **Dependencies**: Intel device info/debug utilities, `isl/isl.h`, libc getopt.
- **Integration role**: Developer/tooling aid for validating layout decisions without full driver path.
- **Risks**:
  - Minimal input validation (`atoi` usage); invalid values may silently map to odd enums.
  - Defaults (`tgl`, RT|texture usage) can hide edge cases if users forget overrides.
- **Study notes**: Useful reproducibility tool for bugs in tiling/alignment/size calculations.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_storage_image.c`
- **Purpose**: Storage image format policy: support checks, format lowering for typed access, and image param packing for shader address calculations.
- **Important symbols/config**:
  - `isl_is_storage_image_format`: whitelist of supported image formats.
  - `isl_lower_storage_image_format`: generation-specific lowering strategy (typed format limitations on older gens).
  - `isl_has_matching_typed_storage_image_format`: quick capability test by `bpb`/gen.
  - `isl_surf_fill_image_param` and `isl_buffer_fill_image_param`: populate `isl_image_param` (sizes, strides, offsets, tiling/swizzle metadata).
- **Dependencies**: `isl_priv.h`, shader enums, surf offset helpers, tiling constants, bit6 swizzle properties.
- **Integration role**: Bridges Vulkan/OpenGL storage-image semantics to hardware-legal typed/untyped surface encoding.
- **Risks**:
  - Typed format lowering is hardware-sensitive and partly based on empirical behavior/comments.
  - Address-calculation parameters (`tiling[]`, `swizzling[]`) must exactly match compiler-side expectations.
- **Study notes**: Pair with compiler surface builder (`emit_address_calculation`) when debugging incorrect image load/store addressing.

---

### FILE: `sources/graphics/mesa/src/intel/isl/isl_surface_state.c`
- **Purpose**: Core per-generation encoding of `RENDER_SURFACE_STATE` (and buffer/null variants) from ISL surface/view descriptors.
- **Important symbols/config**:
  - Genxml pack infrastructure (`genX_pack.h`, `GENX(RENDER_SURFACE_STATE_pack)`).
  - Encoding tables: tiling, tiled-resource mode, multisample layout, aux mode.
  - Key helpers: `get_surftype`, `format_swizzle`, `isl_get_shader_channel_select`, media compression format mapping (125+).
  - Main emitters: `isl_genX(surf_fill_state_s)`, `isl_genX(buffer_fill_state_s)`, `isl_genX(null_fill_state_s)`.
  - Extensive generation-gated behaviors: aux usage validation, compression format programming, clear color encoding, sampler-route-to-LSC bits, offset constraints, WA handling.
- **Dependencies**: `isl_priv.h`, `isl_genX_helpers.h`, genxml macros/defines, Intel debug/workaround infrastructure.
- **Integration role**: Final translation layer from abstract ISL metadata to hardware command/state payload.
- **Risks**:
  - Extremely high complexity and gen-conditional branching; easy to introduce platform-specific regressions.
  - Many asserts rely on prior validation in upstream ISL init/filter paths.
  - Aux/compression and clear-color paths are particularly fragile and evolve across generations.
- **Study notes**: For state programming bugs, inspect this file with the exact compiled `GFX_VER` branch and verify assumptions made in earlier tiling/alignment selectors.

