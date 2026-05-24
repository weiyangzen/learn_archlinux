# Research: sources/multimedia/ffmpeg/libavcodec/mips/hevc_mc_biw_msa.c

Source group: `group-023446-a637cf1ae528`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/mips/hevc_mc_biw_msa.c`

- **Purpose**
  - MIPS MSA-optimized HEVC **bidirectional weighted motion compensation** for 8-bit output.
  - Blends an 8-bit predictor (`src`) with a 16-bit predictor (`src_16bit`), with weighted rounding/clipping, for:
    - direct copy (`pel_pixels`)
    - horizontal (`h`)
    - vertical (`v`)
    - 2D (`hv`) filtering
    - both `qpel` (8-tap) and `epel` (4-tap).

- **Important symbols/configuration**
  - `ff_hevc_mask_arr[32]`: byte shuffle masks used by MSA `VSHF` paths; first/second 16-byte halves cover different lane layouts.
  - Core blend macros:
    - `HEVC_BIW_RND_CLIP2/4`
    - `HEVC_BIW_RND_CLIP2_MAX_SATU/4_MAX_SATU`
  - Rounding/scaling setup:
    - public wrappers compute `log2Wd = denom + 6` (via two equivalent formulas in wrappers).
    - common offset path: `(offset0 + offset1) << rnd_val`, often plus `((128 * weight1) << 6)` for filtered paths because source bytes are XOR-shifted by 128 before filtering.
  - Width-specialized kernels (`4/6/8/12/16/24/32/48/64`) reduce branches and maximize SIMD packing/store efficiency.

- **Dependencies**
  - `libavutil/mips/generic_macros_msa.h`: load/store, pack/unpack, arithmetic/vector helper macros.
  - `libavcodec/mips/hevc_macros_msa.h`: HEVC filter macros (`HEVC_FILT_8TAP_SH`, `HEVC_FILT_4TAP_SH`, etc.).
  - `libavcodec/mips/hevcdsp_mips.h`: DSP integration constants/types (`MAX_PB_SIZE`, declarations).
  - Filter tables referenced via `ff_hevc_qpel_filters[]` / `ff_hevc_epel_filters[]`.

- **Integration role**
  - Bottom macro generators export FFmpeg entrypoints:
    - `ff_hevc_put_hevc_bi_w_pel_pixels..._msa`
    - `ff_hevc_put_hevc_bi_w_{qpel|epel}_{h|v|hv}..._msa`
  - These are architecture-specific implementations selected by HEVC DSP init on MIPS+MSA builds.

- **Risks / maintenance concerns**
  - Very high complexity and duplication across width/tap/direction variants; easy to introduce subtle regressions.
  - Correctness depends on strict caller/kernel contracts for valid heights and block shapes; some kernels use fixed loop counts or special-case height handling.
  - Arithmetic constants and pre-biasing (`+128*weight1<<6`) are easy to misread; wrong edits can break weighted prediction precision.
  - Heavy macro usage hides dataflow and can complicate debugging or static analysis.

- **Study notes**
  - Read bottom-up: start at generated public wrappers, then map to `hevc_{biwgt copy|hz|vt|hv}_...` internals.
  - Track one representative path end-to-end (e.g., `qpel hv 8w`) to understand the shared pattern:
    - load + XOR preconditioning
    - tap filter
    - blend with `src_16bit`
    - shift/round/clip
    - packed store.
  - Compare 8-tap vs 4-tap families to see which logic is common vs filter-specific.


