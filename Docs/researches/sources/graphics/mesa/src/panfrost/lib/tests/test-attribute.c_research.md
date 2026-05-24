# Research: sources/graphics/mesa/src/panfrost/lib/tests/test-attribute.c

Source group: `group-021740-aa7c5b6cd72b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/panfrost/lib/tests/test-attribute.c`
- **Purpose:** Validates NPOT-divisor math used for attribute instance/offset ID computation, including prior regressions.
- **Important symbols/config:** `attribute_tests[]` (sanity + regression vectors), `pan_compute_npot_divisor()`, local `compute_effective_id()` fixed-point reconstruction formula, `ASSERT_EQ`.
- **Dependencies:** `pan_encoder.h` for divisor helper and Mesa utility macros/types (`ARRAY_SIZE`, `UINT32_MAX`).
- **Integration role:** Guards correctness of reciprocal/division lowering used by Panfrost attribute fetch logic.
- **Risks:** Highly tied to exact arithmetic formulation; subtle 32/64-bit overflow or rounding changes can break test vectors.
- **Study notes:** Compare `compute_effective_id()` against the implementation contract of `pan_compute_npot_divisor()`; regression IDs indicate historically failing corner cases.

### `sources/graphics/mesa/src/panfrost/lib/tests/test-blend.c`
- **Purpose:** Checks blend equation classification and hardware packing for fixed-function blending.
- **Important symbols/config:** `blend_tests[]` covers replace/alpha/add/subtract/modulate/masked/mixed modes; validates `pan_blend_constant_mask`, `pan_blend_reads_dest`, `pan_blend_is_opaque`, `pan_blend_can_fixed_function`, `pan_blend_alpha_zero_nop`, `pan_blend_alpha_one_store`, and `pan_pack_blend`.
- **Dependencies:** `pan_blend.h`, Gallium blend enums (`PIPE_BLEND_*`).
- **Integration role:** Ensures API blend state maps consistently to Panfrost fixed-function eligibility and encoded hardware words.
- **Risks:** Some comments note equivalent encodings, but assertions pin one canonical value; refactors in canonicalization may fail tests without behavior regressions.
- **Study notes:** `arch = 10` is intentionally arbitrary for consistency checks; this is mostly internal-consistency validation rather than per-arch matrix validation.

### `sources/graphics/mesa/src/panfrost/lib/tests/test-clear.c`
- **Purpose:** Verifies color clear packing across formats, dithering modes, rounding behavior, swizzles, and raw integer formats.
- **Important symbols/config:** `clear_tests[]` (large coverage table), `pan_pack_color(pan_blendable_formats_v7, ...)`, helpers `F/UI/RRRR/RGRG`, and per-format expected packed words.
- **Dependencies:** `pan_image.h`, `pan_util.h`, `util_format_short_name()`, `enum pipe_format`.
- **Integration role:** Protects tilebuffer clear encoding correctness for blendable and raw formats, including sRGB and packed/planar edge behavior.
- **Risks:** Golden values are strict; any intended packing-rule change (dither thresholds, rounding mode, swizzle policy) requires synchronized fixture updates.
- **Study notes:** Good reference for round-to-even behavior and “dithered vs non-dithered” semantics; includes invariance tests for blendable swizzled formats and non-invariance for raw formats.

### `sources/graphics/mesa/src/panfrost/lib/tests/test-earlyzs.cpp`
- **Purpose:** Tests public composition of early-ZS analysis/classification (`analyze` + `get`) for Bifrost/Valhall paths.
- **Important symbols/config:** Flag bitfield macros (`DISCARD`, `WRITES_Z`, `SIDEFX`, `API_EARLY`, `SHADER_READS_ZS`, arch capability flags), helper `test(...)`, `CASE`/`CASE_RO_ZS`, expected `mali_pixel_kill` update/kill and `shader_readonly_zs`.
- **Dependencies:** `pan_compiler.h`, `pan_earlyzs.h`, `genxml/gen_macros.h`, GoogleTest.
- **Integration role:** Validates externally observable early/late ZS decisions from combined shader metadata + draw-time state.
- **Risks:** Combinatorial state space is large; targeted scenarios may miss some interactions. Tests intentionally do not validate internal analysis state representation.
- **Study notes:** Arch switching inside helper models feature gates (`ARCH_HAS_READONLY_ZS_OPT`, `ARCH_HAS_STATE_TRACK_OPT`) and is central to expected behavior differences.

### `sources/graphics/mesa/src/panfrost/lib/tests/test-layout.cpp`
- **Purpose:** Broad regression suite for image layout math: row alignment, tile/superblock dimensions, AFBC/AFRC/linear layout, WSI import constraints, and AFBC packed-payload reconstruction.
- **Important symbols/config:**  
  - `layout_init()` wrapper around `pan_image_layout_init()` + `pan_mod_get_handler()`.  
  - Alignment/block-size tests (`pan_linear_or_tiled_row_align_req`, `pan_u_interleaved_tile_size_el`, `pan_afbc_superblock_size_*`).  
  - AFBC stride/layout tests (`pan_afbc_row_stride`, `pan_afbc_stride_blocks`, header/body sizing).  
  - WSI validation macros `EXPECT_IMPORT_SUCCESS` / `EXPECT_IMPORT_FAIL`; helpers `format_can_do_mod`, `offset_align_for_mod`, `row_align_for_mod`, `default_wsi_row_pitch`; `archs[] = {4,5,6,7,9,12,13}`.  
  - `AFBCP.PayloadLayout` uses a large captured header dump + expected extents for `pan_afbc_payload_layout_packed()`.
- **Dependencies:** `pan_afbc.h`, `pan_afrc.h`, `pan_format.h`, `pan_image.h`, `pan_layout.h`, `pan_mod.h`, DRM modifier macros, util-format helpers, GoogleTest.
- **Integration role:** Core guardrail for memory layout ABI correctness between Panfrost internals and external consumers (WSI/import/export, modifiers).
- **Risks:** Extremely golden-data-heavy and strict; legitimate algorithmic/canonical changes can trigger large diffs. Uses many asserts and format/modifier sweeps, so failures may be noisy and harder to localize.
- **Study notes:** The AFBC payload test is especially valuable as a real-world fixture (Weston-derived) and includes a manual edge case for “all subblocks size=1 => uncompressed conversion.”

