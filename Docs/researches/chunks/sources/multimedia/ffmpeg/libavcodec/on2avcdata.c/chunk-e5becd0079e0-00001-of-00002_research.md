## `sources/multimedia/ffmpeg/libavcodec/on2avcdata.c` (chunk `00001/00002`)

- **Purpose**
  - Static data blob for the FFmpeg On2 AVC decoder: scalefactor-band layouts, Huffman/codebook metadata, MDCT windows, and transform/filter coefficient tables.
  - This chunk is data-only (no functions), meant to be indexed by decode logic elsewhere.

- **Important symbols/config**
  - `on2avc_swb_start_*` arrays: scalefactor band start indices for long/short blocks and mode-specific variants (`mode_4/5/6` for 40k/44k profiles).
  - `ff_on2avc_modes_40`, `ff_on2avc_modes_44` (`On2AVCMode[8]`): per-mode descriptors (`grouping`, `num_swb`, `swb_start` pointer).
  - Scalefactor diff Huffman tables:
    - `ff_on2avc_scale_diff_syms`
    - `ff_on2avc_scale_diff_bits`
  - Codebook sizing macros:
    - `ON2AVC_CB_1_2_CODES` … `ON2AVC_CB_15_CODES`
  - Main codebook data:
    - `ff_on2avc_cb_lens[]` (code lengths; very large, segmented by codebook comments)
    - `ff_on2avc_cb_syms[]` (packed symbol values)
    - `ff_on2avc_cb_elems[]` (element count per codebook)
  - Window tables:
    - `ff_on2avc_window_long_32000[1024]`
    - `ff_on2avc_window_long_24000[1024]`
    - `ff_on2avc_window_short[128]`
  - Transform/filter tables:
    - `ff_on2avc_tab_10_*`, `ff_on2avc_tab_20_*`, `ff_on2avc_tab_40_*`, `ff_on2avc_tab_84_*`
    - grouped pointer tables: `ff_on2avc_tabs_4_10_*`, `ff_on2avc_tabs_9_20_*`, `ff_on2avc_tabs_19_40_*`
    - large internal `tabs_*` matrices used to expose per-bank pointers.

- **Dependencies**
  - Includes `on2avcdata.h` for type/constant declarations (`On2AVCMode`, `ON2AVC_SCALE_DIFFS`, exported symbol declarations).
  - Uses fixed-width integer types and floating-point constants expected by libavcodec decode routines.

- **Integration role**
  - Decoder-side entropy decode uses `*_bits`, `*_syms`, and codebook lengths/counts.
  - Spectral band parsing and block mode handling use `ff_on2avc_modes_*` + `swb_start` tables.
  - IMDCT/windowing and post-filter/transforms use long/short windows and `tab_*` coefficient sets.
  - Pointer indirection tables (`ff_on2avc_tabs_*`) let runtime pick one sub-table by mode/index without copying data.

- **Risks / maintenance concerns**
  - High risk of silent regressions from any manual edit: array lengths/order must match hardcoded codebook counts and decoder expectations.
  - `ff_on2avc_cb_lens` / `ff_on2avc_cb_syms` are huge and index-sensitive; off-by-one or reformat corruption would break bitstream decode.
  - Floating-point table precision/layout matters for output parity; accidental rounding/format changes can alter decoded audio.
  - Memory footprint is large; these are static const, so placement and linkage consistency matter for build size/startup behavior.

- **Study notes**
  - Treat this as a generated/authoritative table source, not hand-maintained logic.
  - Verify consistency via:
    - codebook segment lengths vs `ON2AVC_CB_*` macros,
    - `ff_on2avc_cb_elems[]` mapping order (15 codebooks),
    - mode table entries vs referenced `swb_start` array lengths.
  - This chunk ends mid-file (`tabs_20_84` region continues), so full table completeness must be checked against chunk `00002/00002`.
