# Research: sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l2-tpg-colors.c

Source group: `group-026332-a3fc0e8d191b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l2-tpg-colors.c`

- **Purpose**
  - Defines canonical test colors (`tpg_colors`) and precomputed conversion LUTs used by the test pattern generator for fast colorspace/xfer conversion.
  - Supports two build modes:
    - Normal mode: ships generated constant tables.
    - `COMPILE_APP` mode: standalone generator that recomputes those tables.

- **Important symbols/configuration**
  - `tpg_colors[TPG_COLOR_MAX]`: base sRGB 8-bit palette, including CSC-safe colors (first 8), 75%, 100%, and random placeholder.
  - `tpg_rec709_to_linear[]`, `tpg_linear_to_rec709[]`: 12-bit domain LUTs (`0..0xff0`) for Rec.709 transfer roundtrips.
  - `tpg_csc_colors[colorspace][xfer][color]`: precomputed 12-bit RGB results for CSC color bar subset.
  - Generator-side transfer functions: sRGB, Rec.709, SMPTE240M, OPRGB, DCI-P3 gamma, SMPTE2084 PQ.
  - Primary-conversion matrices from Rec.709 to SMPTE170M/240M, EBU, NTSC1953, OPRGB, BT.2020, DCI-P3.

- **Dependencies**
  - V4L2 enums from `<linux/videodev2.h>` for colorspace/xfer indexing.
  - Local ABI/types from `v4l2-tpg-colors.h` (e.g., `tpg_rbg_color8`, `tpg_rbg_color16`).
  - `math.h` only in generator mode.

- **Integration role**
  - `v4l2-tpg-core.c` consumes `tpg_colors`, `tpg_csc_colors`, and Rec.709 LUTs during per-color precalculation and BT.2020 constant-luminance math.
  - Avoids runtime floating-point color transforms in the hot rendering path.

- **Risks**
  - Table/index coupling to V4L2 enum numeric layout; enum additions/reordering can silently invalidate indexing.
  - Generator and committed tables can drift if regenerated with changed formulas/matrices but not updated consistently.
  - Clamp behavior in generator (`0..1`) intentionally clips out-of-gamut values; changing this alters expected CSC bars.

- **Study notes**
  - The key design is “precompute once, integer lookup at runtime”.
  - The first 8 CSC colors are chosen to reduce out-of-gamut behavior across transforms.
  - Precision convention is fixed-point scaled by 16 (`0..4080`).

---

## `sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l2-tpg-core.c`

- **Purpose**
  - Main software Test Pattern Generator engine: initializes state, configures pixel formats, converts colors, precalculates pattern lines, and fills output buffers for many V4L2 formats.

- **Important symbols/configuration**
  - Public pattern/aspect name arrays (`tpg_pattern_strings`, `tpg_aspect_strings`) must stay in sync with enums.
  - `tpg_init`, `tpg_alloc`, `tpg_free`, `tpg_s_fourcc`: lifecycle and format capability setup.
  - `tpg_s_fourcc` is central: maps FOURCC to `color_enc`, plane/buffer counts, downsampling, masks, and `twopixelsize`.
  - Color pipeline:
    - `precalculate_color` -> optional CSC-table path -> quality/range/brightness/contrast/saturation/hue transforms.
    - Conversion helpers: `color_to_ycbcr`, `ycbcr_to_color`, `color_to_hsv`, plus BT.2020 const-luma handling using Rec.709 linear LUTs.
  - Rendering pipeline:
    - `gen_twopix` encodes one/two pixels into target format bytes (huge FOURCC switch).
    - `tpg_precalculate_line` builds reusable line templates.
    - `tpg_fill_plane_buffer` + helpers apply scaling, movement, interlace/field handling, borders/square/extras, and per-plane writes.
  - Text overlay:
    - Global font pointer (`tpg_set_font`), per-format print backends via `PRINTSTR` macro.

- **Dependencies**
  - `compiler.h` and `v4l2-tpg-colors.h` (types/macros/LUTs/color tables).
  - V4L2 constants/macros for field semantics, default mapping, quantization/xfer/ycbcr defaults.
  - Kernel-style alloc/free/random/log utilities (`vzalloc`, `vfree`, `get_random_u*`, `pr_info`, `WARN_ON_ONCE`).

- **Integration role**
  - Acts as the runtime core used by `v4l2-ctl` TPG path to synthesize frame data in requested format/colorspace/field mode.
  - Bridges high-level controls (pattern, motion, aspect, quantization, colorspace) to byte-exact pixel buffers.

- **Risks**
  - Large FOURCC switch surface is error-prone; adding new formats requires consistent updates in multiple places (`tpg_s_fourcc`, `gen_twopix`, sizing/downsampling).
  - Several “must remain in sync” tables and enum-index assumptions can break behavior silently.
  - Mixed fixed-point arithmetic and clamping paths can produce subtle rounding differences across encodings.
  - Global font pointer is process-global state; misuse can affect concurrent usage patterns.
  - Interlaced/downsampled path complexity (field modes + plane interleave + pattern averaging) is a regression hotspot.

- **Study notes**
  - Best mental model: `state setup -> color precalc -> line precalc -> per-line compose/fill`.
  - `tpg_recalc()` is the gatekeeper; flags (`recalc_colors`, `recalc_lines`, `recalc_square_border`) determine when expensive recomputation occurs.
  - `gen_twopix` is the format ABI truth source for byte layout; review there first when debugging wrong colors/order/endian issues.

