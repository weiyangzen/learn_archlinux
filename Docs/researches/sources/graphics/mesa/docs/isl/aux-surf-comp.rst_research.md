# Research: sources/graphics/mesa/docs/isl/aux-surf-comp.rst

Source group: `group-020602-186a45d5f90b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/docs/isl/aux-surf-comp.rst`
- **Purpose:** Conceptual overview of Intel auxiliary-surface-based lossless compression (CCS/MCS/HiZ), why it saves bandwidth, and why resolves are needed for incompatible hardware access paths.
- **Important symbols/configuration:** `isl_aux_usage` enum family, capability predicates (`isl_aux_usage_has_*`), aux-surface creation helpers (`isl_surf_get_*_surf`, `isl_surf_supports_ccs`), state machine types `isl_aux_state`/`isl_aux_op`, transition helpers (`isl_aux_prepare_access`, `isl_aux_state_transition_*`).
- **Dependencies:** Sphinx C-domain auto-doc pulls definitions from `src/intel/isl/isl.h`; semantics depend on hardware behavior and render/sampler unit capabilities.
- **Integration role:** Bridge between hardware compression concepts and driver-side state tracking/resolve scheduling in ISL.
- **Risks:** Misusing aux state transitions or skipping required resolves can produce stale/incorrect reads; doc is conceptual and relies on linked API docs for exact behavior.
- **Study notes:** Treat this as the entry point for aux compression lifecycle, then map each helper to implementation in ISL code.

## `sources/graphics/mesa/docs/isl/ccs.rst`
- **Purpose:** Deep dive into single-sample color compression evolution (IVB fast-clears vs SKL CCS compression), data interpretation, and layout strategy.
- **Important symbols/configuration:** Distinction among `ISL_AUX_USAGE_MCS` vs `ISL_AUX_USAGE_CCS_D/CCS_E`; CCS tiling `ISL_TILING_CCS`; CCS-specific `isl_format` variants; reuse of `isl_surf_init_s` with CCS tiling/format; generation-specific alignment/QPitch rules.
- **Dependencies:** Heavy on PRM references and reverse-engineered behavior; assumes prior understanding of tiling and cache-line pairs.
- **Integration role:** Explains how ISL models CCS as a normal surface with special tiling/format so generic layout machinery still works.
- **Risks:** Documentation includes empirically derived rules and at least one PRM inconsistency (SKL vertical alignment wording), so implementation must be validated per generation.
- **Study notes:** Key takeaway is “CCS as format+tiling transform,” not a bespoke allocator path; note explicit deprecation scope for pre-GFX12 CCS-surface model.

## `sources/graphics/mesa/docs/isl/formats.rst`
- **Purpose:** Defines ISL’s surface format model (encoding + layout), sRGB behavior context, and format introspection APIs.
- **Important symbols/configuration:** `isl_format`, `isl_base_type`, `isl_format_get_layout`, `isl_format_layout`, `isl_channel_layout`, support query helpers (`isl_format_supports_*`, CCS compatibility/read-write checks), `isl_format_for_pipe_format`.
- **Dependencies:** C API definitions in `isl.h` and support tables in `isl_format.c`; ties to GL/Vulkan format semantics.
- **Integration role:** Central reference for converting external API formats into ISL formats and gating operations by hardware capability.
- **Risks:** Bit-order conventions differ across ecosystems (GL/Vulkan vs Mesa/Intel), creating high risk of channel-order and packed-format mistakes.
- **Study notes:** For debugging format issues, first inspect introspection helpers/table behavior, then verify API-side packed/array assumptions and sRGB conversion path.

## `sources/graphics/mesa/docs/isl/hiz.rst`
- **Purpose:** Notes on HiZ/stencil specifics for Sandy Bridge, especially LOD limitations and required layout workaround.
- **Important symbols/configuration:** `ISL_DIM_LAYOUT_GFX6_STENCIL_HIZ`; reliance on manual offset via `isl_surf_get_image_offset_B_tile_sa`; interaction with `3DSTATE_*` packets lacking independent LOD/state fields.
- **Dependencies:** Hardware packet behavior and BLORP usage pattern; references PRM excerpts.
- **Integration role:** Documents why drivers (not pure ISL abstraction) must apply per-miplevel address offsets on GFX6 HiZ/stencil paths.
- **Risks:** Incomplete doc (`TODO`) and hardware quirks mean easy regressions if offset logic is omitted or generalized incorrectly to other gens.
- **Study notes:** Treat as a generation-specific exception path; verify any refactor preserves GFX6 manual relocation/offset semantics.

## `sources/graphics/mesa/docs/isl/index.rst`
- **Purpose:** ISL chapter index and top-level framing for the docs set.
- **Important symbols/configuration:** Toctree ordering (`units`, `formats`, `tiling`, `aux-surf-comp`, `ccs`, `hiz`); highlights `isl_surf` as core representation.
- **Dependencies:** Sphinx toctree and C auto-struct extraction from `src/intel/isl/isl.h`.
- **Integration role:** Navigation root that defines learning order from fundamental units to specialized aux topics.
- **Risks:** Minimal technical risk; primary risk is stale chapter ordering if docs evolve.
- **Study notes:** Use this as the canonical reading sequence for onboarding into ISL docs.

## `sources/graphics/mesa/docs/isl/tiling-basic.svg`
- **Purpose:** Visual aid for `tiling.rst` showing tiled-memory mapping concepts (tile grid and index progression).
- **Important symbols/configuration:** Static SVG with labeled cells and guide lines; Inkscape-generated metadata; dimensions `800x402`.
- **Dependencies:** Referenced by `.. image:: tiling-basic.svg` in `tiling.rst`.
- **Integration role:** Supports conceptual understanding of linear-vs-tiled ordering without code.
- **Risks:** Maintenance/editability risk from verbose Inkscape XML; semantic drift if diagram not updated with text changes.
- **Study notes:** Read alongside “Basics” in `tiling.rst`; numeric labels help reason about address traversal patterns.

## `sources/graphics/mesa/docs/isl/tiling.rst`
- **Purpose:** Comprehensive explanation of tiling theory and Intel-specific tilings (X, Y, W, Tile4), including bit-6 swizzling and bit-pattern mappings.
- **Important symbols/configuration:** `isl_tiling`, `isl_tile_info`, `isl_tiling_get_info`; logical vs physical tile extents; explicit formulas for byte-size computation; per-tiling address tables; bit-6 swizzle formulas.
- **Dependencies:** PRM behavior across generations, format bits-per-block input, and cross-links to W-tiling/stencil and CCS/HiZ implications.
- **Integration role:** Core technical foundation for ISL layout math and for any component doing address/offset computation.
- **Risks:** High risk area for off-by-unit errors (logical vs physical extents), especially W-tiling and pitch handling; generation-specific swizzling behavior can be misapplied.
- **Study notes:** Internalize the “3-part tiling model” (logical size, physical size, bit mapping); verify calculations using `isl_tiling_get_info` instead of PRM shortcuts.

## `sources/graphics/mesa/docs/isl/units.rst`
- **Purpose:** Defines ISL’s unit system and rationale for unit-tagged fields to keep layouts generation-agnostic.
- **Important symbols/configuration:** Units (`px`, `sa`, `el`, `tl`, `B`, `<unit>_rows`), `isl_surf.samples`, `isl_surf.msaa_layout`, `isl_surf.phys_level0_sa`, `isl_surf.array_pitch_el_rows`; conversion rule “pixels↔elements must go through samples.”
- **Dependencies:** ISL data model in `isl_surf`; hardware emission stage (`RENDER_SURFACE_STATE`) for final unit conversion.
- **Integration role:** Foundational invariant layer that keeps surface math coherent across hardware generations and compression modes.
- **Risks:** Unit confusion is a primary correctness hazard; direct pixel↔element shortcuts or generation-specific reinterpretations can break layout and QPitch handling.
- **Study notes:** Use suffixes as strict contracts; audit any math by checking unit transitions explicitly.

