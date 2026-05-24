# Research: sources/multimedia/v4l-utils/utils/qv4l2/video-television.png

Source group: `group-026324-2e0d0ce21a37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/utils/qv4l2/v4l2-tpg-core.c`

**Purpose**
- Core Test Pattern Generator (TPG) engine: configures pixel format, precomputes colors/lines, and fills output buffers for many V4L2 formats (RGB/YUV/HSV/luma/Bayer), including field/interlaced behavior and overlays (text, border, square, SAV/EAV, HDMI guard band).

**Important symbols/configuration**
- Public setup/lifecycle: `tpg_init`, `tpg_alloc`, `tpg_free`, `tpg_s_fourcc`, `tpg_reset_source`, `tpg_s_crop_compose`.
- Render path: `tpg_recalc` -> `tpg_precalculate_colors`/`tpg_precalculate_line` -> `tpg_fill_plane_buffer`/`tpg_fillbuffer`.
- Format/pattern mapping:
  - `tpg_pattern_strings`, `tpg_aspect_strings`.
  - Large `switch` tables in `tpg_s_fourcc` and `gen_twopix` define plane layout, downsampling, packing, and per-format byte encoding.
- Color science logic:
  - `color_to_ycbcr`, `ycbcr_to_color`, `color_to_hsv`, Rec.601/709/2020/SMPTE240M handling, quantization/range conversions.
- Text rendering:
  - Global `font8x16` via `tpg_set_font`; drawing through `tpg_gen_text` + `tpg_print_str_*` specializations.

**Dependencies**
- Internal headers: `compiler.h`, `v4l2-tpg-colors.h` (color tables, transfer LUTs).
- V4L2 enums/macros/types (`V4L2_PIX_FMT_*`, field/quantization/colorspace maps).
- Kernel-style alloc/helpers (`vzalloc`, `vfree`, `WARN_ON_ONCE`, `clamp`, random helpers, `pr_info`).

**Integration role**
- Acts as reusable pixel generator backend for qv4l2/v4l-utils paths that need synthetic frames and diagnostics across format pipelines.
- Provides deterministic per-format data to validate color conversion, memory layout, field order, cropping/composition, and decoder robustness.

**Risks**
- High maintenance surface: duplicated format knowledge across multiple big `switch` blocks can drift (e.g., `tpg_s_fourcc` vs `gen_twopix` vs size/downsample assumptions).
- Global `font8x16` is shared state (not instance-local), so concurrent multi-instance use may race/change behavior.
- Complex field/downsampling interactions (`SEQ_TB/BT`, interleaved Bayer planes, pattern averaging) are regression-prone.
- Subtle range/quantization transforms may introduce clipping/rounding mismatches for edge encodings (XV, BT.2020 const-luma).

**Study notes**
- Read in this order: `tpg_s_fourcc` -> `precalculate_color` -> `gen_twopix` -> `tpg_fill_plane_buffer`.
- Build a small matrix mapping `{fourcc -> planes,buffers,twopixelsize,h/v downsample}`; this file’s correctness hinges on that table.


## `sources/multimedia/v4l-utils/utils/qv4l2/vbi-tab.cpp`

**Purpose**
- Qt UI tab for displaying decoded sliced/raw VBI lines per field, with protocol-aware labels/tooltips (TXT/VPS/CC/WSS).

**Important symbols/configuration**
- `VbiTab::rawFormat`, `VbiTab::slicedFormat`, `VbiTab::tableFormat`: configure row counts/start lines and table headers for field 1/2.
- `VbiTab::slicedData`: maps incoming `v4l2_sliced_vbi_data[]` into table cells and clears stale entries.
- Decoders:
  - `decode_wss`: parity check and WSS semantic tooltip.
  - `decode_vps`: CNI/PCS/PTY/PIL extraction and human-readable tooltip.
  - `dump_pil`: PDC/PIL special values and timestamp formatting.
- Static lookup tables: `formats`, `subtitles`, `pcs_text`, `pty_text`, `vbi_bit_reverse`.

**Dependencies**
- Qt widgets/layout (`QGridLayout`, `QTableWidget`, `QTableWidgetItem`, `QString`).
- V4L2 VBI structs/constants (`v4l2_vbi_format`, `v4l2_sliced_vbi_format`, `V4L2_SLICED_*`).
- Standard C (`memset`, `sprintf`).

**Integration role**
- Presentation layer between V4L2 sliced VBI capture and operator-visible diagnostics in qv4l2.
- Helps verify broadcast metadata transport (teletext, WSS, VPS, captions) line-by-line.

**Risks**
- `char found[m_countF1 + m_countF2];` is a VLA (compiler-extension dependent in C++).
- Tooltip/status handling inconsistency: `decode_wss` clears status tip on parity failure but may leave prior tooltip unless overwritten.
- Assumes table items already created by format setup; wrong call order can yield null item access.

**Study notes**
- Validate lifecycle: `rawFormat/slicedFormat` must run before `slicedData`.
- Cross-check line offset logic (`m_offsetF2` 263/313) when debugging PAL/NTSC field-2 mapping.


## `sources/multimedia/v4l-utils/utils/qv4l2/vbi-tab.h`

**Purpose**
- Declares `VbiTab` Qt layout class and VBI update API used by qv4l2 UI code.

**Important symbols/configuration**
- Public API: `rawFormat`, `slicedFormat`, `slicedData`.
- Internal state: field starts/counts (`m_startF*`, `m_countF*`), field-2 offset (`m_offsetF2`), two `QTableWidget*`.
- Inline reporting hooks: `info()` and virtual `error()` forwarding to global main window `g_mw`.

**Dependencies**
- Includes `qv4l2.h` for app globals/types.
- Qt meta-object system (`Q_OBJECT`) and `QGridLayout` inheritance.

**Integration role**
- Interface contract between capture/decoder flow and VBI tab widget update logic.

**Risks**
- Tight coupling to global `g_mw` from `qv4l2.h` reduces testability and reuse.
- Destructor is trivial; relies on Qt parent ownership for widget cleanup.

**Study notes**
- Check where `VbiTab` is instantiated and how `slicedData` timing is synchronized with capture thread/UI thread.


## `sources/multimedia/v4l-utils/utils/qv4l2/video-television.png`

**Purpose**
- Binary PNG asset, likely an icon used by qv4l2 UI (filename suggests TV/video symbol).

**Important symbols/configuration**
- PNG header indicates:
  - Dimensions: `32x32` (`IHDR` width/height `0x20`).
  - Color type: RGBA (`8-bit`, type `6`).
  - Metadata contains `Software: www.inkscape.org`.

**Dependencies**
- Consumed by UI resource loading/theme/icon paths (exact loader not shown in provided files).

**Integration role**
- Visual asset for interface affordance (likely menu/tab/button icon).

**Risks**
- No source vector or resource manifest shown here; hard to update consistently across themes/scales.
- If not routed through Qt resource system, path packaging/install issues can break icon display.

**Study notes**
- Find references to `video-television.png` in project resources (`.qrc`/UI setup) to confirm usage and fallback behavior.

