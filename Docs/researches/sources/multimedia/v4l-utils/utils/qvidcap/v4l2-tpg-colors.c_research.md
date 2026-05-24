# Research: sources/multimedia/v4l-utils/utils/qvidcap/v4l2-tpg-colors.c

Source group: `group-026326-821890a1e5c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/utils/qvidcap/v4l2-tpg-colors.c`

- **Purpose:** Defines the canonical TPG color palette and precomputed color-conversion lookup tables used to render color-accurate test patterns across V4L2 colorspaces/transfer functions.
- **Key symbols/config:**
  - `tpg_colors[]`: base sRGB palette; first 8 entries are CSC-safe reference colors.
  - `tpg_rec709_to_linear[]` and `tpg_linear_to_rec709[]`: 12-bit-ish (`0x000..0xff0`) LUTs used to avoid repeated transfer math.
  - `tpg_csc_colors[colorspace][xfer][8]`: precomputed converted CSC bar colors.
  - `#ifndef COMPILE_APP` ships generated constants; `#else` contains the generator (`main`) and conversion math.
- **Dependencies:** `linux/videodev2.h` enums (`V4L2_COLORSPACE_*`, `V4L2_XFER_FUNC_*`) and local `v4l2-tpg-colors.h` structs/enums.
- **Integration role:** `v4l2-tpg-core.c` consumes `tpg_colors`, LUTs, and `tpg_csc_colors` during per-color precalculation and BT.2020 constant-luminance conversions.
- **Risks/maintenance concerns:**
  - Table dimensions/indexing assume enum ranges and sentinel values remain compatible.
  - Generated-data file can silently drift from generator logic if edited manually.
  - Conversion path clamps after gamut matrix; intentional but may hide out-of-gamut behavior differences.
- **Study notes:**
  - Generator pipeline is explicit: sRGB decode → Rec.709-linear primaries transform → clamp → target transfer encode.
  - Rebuild command is documented in-file (`gcc ... -DCOMPILE_APP ...`), useful to verify tables after math changes.

## `sources/multimedia/v4l-utils/utils/qvidcap/v4l2-tpg-core.c`

- **Purpose:** Main test-pattern engine: state init, format configuration, color conversion, line precomputation, text overlay, and full-frame fill for a very large set of pixel formats.
- **Key symbols/config:**
  - `tpg_pattern_strings[]`, `tpg_aspect_strings[]`: must stay enum-synchronized.
  - `tpg_s_fourcc()`: central format map (encoding class, planes/buffers, subsampling, interleaving, pixel packing sizes).
  - `precalculate_color()`: resolves logical color → encoded channel values with CSC mode, quantization/range handling, brightness/contrast/saturation/hue adjustments.
  - `color_to_ycbcr()` / `ycbcr_to_color()`: matrix-based conversions for 601/709/240M/2020 incl. BT.2020 constant luminance path using LUTs.
  - `gen_twopix()`: per-FOURCC two-pixel packer (RGB/YUV/HSV/gray/Bayer variants).
  - `tpg_precalculate_line()` and `tpg_fill_plane_buffer()`: render pipeline with scaling, pattern selection, motion, borders/square overlays, optional SAV/EAV and HDMI guard-band insertion.
- **Dependencies:** `compiler.h` helpers/macros (`clamp`, `max3`, `min3`, alloc/free/random/WARN`), `v4l2-tpg-colors.h` for shared colors/LUTs/types, V4L2 pixel/color enums.
- **Integration role:** This is the operational core called by qvidcap to synthesize frame buffers per requested media format and timing/field mode.
- **Risks/maintenance concerns:**
  - Very large switch-based format handling is regression-prone when adding/changing FOURCCs.
  - Enum-sync assumptions (pattern/aspect string tables, colorspace/xfer mapping) can break silently.
  - Complex pointer arithmetic/macros (`PRINTSTR`, per-plane/subsampled writes) raise correctness risk for uncommon formats/field modes.
  - Global `font8x16` and random-based paths are stateful and not inherently thread-safe.
- **Study notes:**
  - Read flow in this order: `tpg_init`/`tpg_s_fourcc` → `tpg_recalc` → `precalculate_color`/`tpg_precalculate_line` → `tpg_fill_plane_buffer`.
  - For debugging format bugs, `gen_twopix()` + `tpg_s_fourcc()` is the highest-value pair to inspect first.

