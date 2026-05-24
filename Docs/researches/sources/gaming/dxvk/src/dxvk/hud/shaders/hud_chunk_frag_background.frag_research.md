# Research: sources/gaming/dxvk/src/dxvk/hud/shaders/hud_chunk_frag_background.frag

Source group: `group-017820-1f8ceb1ff94d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk/src/dxvk/hud/shaders/hud_chunk_frag_background.frag`
- **Purpose:** Draws the chunk panel background; inactive chunks get a subtle checker pattern, active chunks stay solid.
- **Key symbols/config:** `v_active` (flat input), push constants (`surface_size`, `opacity`, `scale`, `samplerIndex`), `o_color`.
- **Dependencies:** Includes `hud_frag_common.glsl` and always runs `linear_to_output`.
- **Integration role:** Fragment pair for `hud_chunk_vert_background.vert`; expects premultiplied-alpha output (`rgb *= a`) before final color-space conversion.
- **Risks/notes:** Pattern depends on `gl_FragCoord` integer truncation and fixed `8`-pixel cadence; only `opacity` is used from push constants here.

### `sources/gaming/dxvk/src/dxvk/hud/shaders/hud_chunk_frag_visualize.frag`
- **Purpose:** Visualizes page occupancy from packed bitmasks by counting set bits over the pixel footprint.
- **Key symbols/config:** Inputs `v_coord`, `v_color`, `v_mask_index`, `v_page_count`; SSBO `masks[]` at binding `1`; derivative-based sampling via `dFdx`.
- **Dependencies:** `hud_frag_common.glsl`; bit ops (`bitfieldExtract`, `bitCount`, shifts), `unpackUnorm4x8`.
- **Integration role:** Works with `hud_chunk_vert_visualize.vert` outputs; discards empty regions (`bitsSet == 0`) and blends toward white based on occupancy density.
- **Risks/notes:** Assumes valid `v_page_count` and mask bounds; `v_active` is passed but unused in this shader; derivative-based range selection can vary with rasterization scale.

### `sources/gaming/dxvk/src/dxvk/hud/shaders/hud_chunk_vert_background.vert`
- **Purpose:** Builds instanced quad geometry for chunk backgrounds and emits active/inactive state.
- **Key symbols/config:** `draw_info_t` from SSBO binding `0`; `o_active = bitfieldExtract(draw.packed_range, 31, 1)`; signed unpack helper `unpack_u16`.
- **Dependencies:** Push constants for surface sizing/scaling; GLSL built-ins `gl_InstanceIndex`, `gl_VertexIndex`.
- **Integration role:** Vertex stage for `hud_chunk_frag_background.frag`; handles negative packed positions as offsets from surface end.
- **Risks/notes:** Relies on packed data layout contract; no bounds checks on instance index; adds `(+/-1)` pixel expansion unlike visualize path (intentional border behavior).

### `sources/gaming/dxvk/src/dxvk/hud/shaders/hud_chunk_vert_visualize.vert`
- **Purpose:** Emits chunk visualization quad plus packed metadata (color/mask/page range/active flag) to fragment stage.
- **Key symbols/config:** `o_mask_index` bits `[0..15]`, `o_page_count` bits `[16..30]`, `o_active` bit `31` from `packed_range`; `o_coord` from quad corners.
- **Dependencies:** Same SSBO draw format and push constants as background vertex shader.
- **Integration role:** Feeds `hud_chunk_frag_visualize.frag` with per-instance mask location and page count.
- **Risks/notes:** Bit-width limits are hard-coded by packing scheme; no +1/-1 border offset here, so geometry differs slightly from background variant.

### `sources/gaming/dxvk/src/dxvk/hud/shaders/hud_frag_common.glsl`
- **Purpose:** Shared fragment helper for output color-space conversion.
- **Key symbols/config:** Specialization constants `s_color_space` and `s_srgb`; function `linear_to_output(vec4)`.
- **Dependencies:** `../../shaders/dxvk_color_space.glsl` for transfer/matrix helpers and constants (`SDR_NITS`, `rec709_to_rec2020`, etc.).
- **Integration role:** Centralizes SDR/extended-sRGB/HDR10 output transforms for HUD fragment shaders.
- **Risks/notes:** Incorrect specialization values can cause gamma/transfer mismatch; default branch is pass-through for unknown color spaces.

### `sources/gaming/dxvk/src/dxvk/hud/shaders/hud_frame_time_eval.comp`
- **Purpose:** Computes frame interval samples, reduces avg/min/max over history, and generates draw/text data for min/max labels.
- **Key symbols/config:** `NUM_FRAME_TIME_STAMPS=420`, `MAX_TEXT_LENGTH=16`, `MAX_TEXT_DRAWS=2`, `local_size_x=256`; push constants include `ms_per_tick`, `curr_data_point`, text anchor positions.
- **Dependencies:** SSBOs for timestamps/stats, draw params, draw infos; `uimageBuffer text_buffer`; `GL_KHR_memory_scope_semantics`.
- **Integration role:** Producer stage for graph/text HUD rendering: updates timing stats used by graph shader and emits indirect draw metadata/text content for text shaders.
- **Risks/notes:** Assumes dispatch model consistent with single logical reduction domain; manual 64-bit timestamp diff can lose precision when cast to float (accepted by comment); hard-coupled to packed buffer schemas and fixed string format.

### `sources/gaming/dxvk/src/dxvk/hud/shaders/hud_graph_frag.frag`
- **Purpose:** Renders frame-time graph line over translucent background from circular interval buffer.
- **Key symbols/config:** `NUM_FRAME_TIME_STAMPS=420`, helper functions `compute_real_index`, `sample_at`; push constant `frame_index`.
- **Dependencies:** Timestamp/stats SSBO binding `0`; `hud_frag_common.glsl`; derivative ops `dFdx/dFdy`.
- **Integration role:** Consumes compute-produced `frame_interval_ms` and reduced stats; anti-aliased line is built by sampling local x-range and comparing against `v_coord.y`.
- **Risks/notes:** Depends on valid `frame_index` wrap assumptions; `ms_y` is computed but unused (possible leftover); graph normalization clamps dynamic range to `[20, 200] ms`, which may hide extremes.

### `sources/gaming/dxvk/src/dxvk/hud/shaders/hud_graph_vert.vert`
- **Purpose:** Emits graph quad positioned/scaled in screen space and normalized graph UV (`o_coord`).
- **Key symbols/config:** Push constants include packed position/size and `frame_index`; `o_coord.y` is flipped (`1.0 - coord.y`).
- **Dependencies:** Shared signed unpack pattern (`unpack_u16`); built-ins `gl_VertexIndex`.
- **Integration role:** Vertex stage for graph fragment shader; transforms packed HUD rectangle to clip space with scale-aware surface size.
- **Risks/notes:** Uses packed signed coordinates contract; no explicit clipping/guarding for off-screen rectangles.

### `sources/gaming/dxvk/src/dxvk/hud/shaders/hud_text_frag.frag`
- **Purpose:** Renders SDF-like text with soft edge and shadow contribution from two alpha samples.
- **Key symbols/config:** Sampler array `s_samplers[]` (set0/binding0), font texture `s_font` (set1/binding3), push-constant `samplerIndex`; `sampleAlpha(...)` using `fwidth`.
- **Dependencies:** `GL_EXT_nonuniform_qualifier`; `hud_frag_common.glsl`; `textureLod` on combined `sampler2D`.
- **Integration role:** Consumes interpolated texcoords/color from text vertex shader; outputs premultiplied color then applies output color-space conversion.
- **Risks/notes:** Requires valid `samplerIndex` and descriptor setup; edge quality depends on font distance field calibration (`alpha_bias`, `dist_range` constants).

### `sources/gaming/dxvk/src/dxvk/hud/shaders/hud_text_vert.vert`
- **Purpose:** Expands draw/text buffers into per-glyph triangle vertices and positions text in HUD space.
- **Key symbols/config:** SSBO `font_data/glyph_data` (set1/binding0), `draw_infos` (binding1), `text_buffer` (binding2); `gl_DrawID` selects draw record; `coord_mask` encodes 6-vertex quad topology.
- **Dependencies:** Packed glyph/text schemas, `unpack_u16`, `unpackUnorm4x8`, push constants for surface/scale.
- **Integration role:** Bridge between compute-generated text records and text fragment sampling; supports dynamic text size via `text_length_and_size` high bits.
- **Risks/notes:** Assumes monospace (`font_data.advance`) and valid glyph indices from text buffer; correctness depends on indirect draw counts matching text length (`6 * len`).

