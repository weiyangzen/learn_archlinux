# Research: sources/multimedia/ffmpeg/libavcodec/rv34vlc.h

Source group: `group-023375-0b329ec83dff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/rv34vlc.h`

- **Purpose**: Static VLC lookup data for FFmpeg’s RealVideo 3/4 decoder path. This header is a data bank, not executable logic.
- **What it defines**:
  - Table-count and size macros: `NUM_INTRA_TABLES=5`, `NUM_INTER_TABLES=7`, `CBPPAT_VLC_SIZE=1296`, `CBP_VLC_SIZE=16`, `FIRSTBLK_VLC_SIZE=864`, `OTHERBLK_VLC_SIZE=108`, `COEFF_VLC_SIZE=32`, `MAX_VLC_SIZE=1296`.
  - Intra table sets: `rv34_table_intra_cbppat`, `rv34_table_intra_cbp`, `rv34_table_intra_firstpat`, `rv34_table_intra_secondpat`, `rv34_table_intra_thirdpat`, `rv34_intra_coeff`.
  - Inter table sets: `rv34_inter_cbppat`, `rv34_inter_cbp`, `rv34_table_inter_firstpat`, `rv34_table_inter_secondpat`, `rv34_table_inter_thirdpat`, `rv34_inter_coeff`.
- **Data characteristics**:
  - All tables are `static const uint8_t`; values are mostly small bit-length-like integers (frequent `16` entries for long/rare cases).
  - Multi-dimensional layouts encode multiple context families (intra vs inter, table index, pattern type, block position class, coefficient class).
- **Dependencies**:
  - Only `<stdint.h>` and include guard `AVCODEC_RV34VLC_H`.
  - No external runtime dependency in this file; decoder code that includes it owns interpretation and VLC initialization.
- **Integration role**:
  - Acts as the canonical source of RV34 entropy coding parameters.
  - Decoder modules use these arrays to build VLC decode tables and drive block-pattern/coefficient parsing for intra/inter macroblocks.
- **Risks / maintenance concerns**:
  - Extremely high typo risk: large literal arrays with minimal semantic labels.
  - Shape-coupling risk: decoder loops must exactly match macro sizes and dimensions; any mismatch can silently corrupt bitstream decoding.
  - Reviewability is low: behavioral regressions are hard to spot without generated diffs/tests.
- **Study notes**:
  - Start by mapping each macro size to the consuming loop bounds in RV34 decoder init/parse code.
  - Treat this file as spec-like constants; avoid manual edits unless regenerating from a trusted source.
  - For debugging decode issues, validate selected table index/context selection first, then symbol decode results.

