# Research: sources/multimedia/ffmpeg/libavcodec/amrnbdata.h

Source group: `group-023305-f6a313e0f190`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/amrnbdata.h`

- **Purpose**
  - Central constant/data header for AMR-NB decode/encode support: frame layout, mode enums, bit unpack maps, LPC/LSF/LSP codebooks, gain tables, anti-sparseness filters, and postfilter/high-pass coefficients.
- **Important symbols/configuration**
  - `enum Mode` (`MODE_4k75..MODE_12k2`, `MODE_DTX`, `NO_DATA`), `AMR_SUBFRAME_SIZE=40`, `LP_FILTER_ORDER=10`.
  - `AMRNBFrame`/`AMRNBSubframe` define the unpack target structure; `AMR_BIT`/`AMR_OF` use `offsetof` for compact bit-reorder descriptors.
  - `amr_unpacking_bitmaps_per_mode` + `frame_sizes_nb` are the core packet parsing metadata.
  - Large static tables drive math-heavy stages: `lsf_*` codebooks, `pred_fac`, `gains_*`, `qua_gain_pit`, `qua_gain_code`, `energy_*`, `ir_filter_*`, `highpass_*`.
- **Dependencies**
  - Includes `stdint.h` and `libavutil/common.h` (`offsetof`); consumed primarily by AMR-NB codec implementation units.
- **Integration role**
  - Acts as the spec-backed data backbone for AMR-NB parameter decoding and synthesis behavior in `amrnbdec.c`.
- **Risks**
  - Table/index coupling is strict; any mode/table size mismatch causes silent corruption.
  - `offsetof`-based bit mapping assumes stable struct packing and 16-bit parameter fields.
  - Hardcoded spec constants (and some ref-code quirks) are easy to regress when refactoring.
- **Study notes**
  - Trace usage from: bit unpack tables -> LSF/LSP codebooks -> gain tables -> synthesis/postfilter coefficients.
  - Validate understanding by mapping one mode end-to-end (e.g., `MODE_12k2`) through these tables.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/amrnbdec.c`

- **Purpose**
  - Float-based AMR-NB decoder implementation (not bit-exact), from RFC4867 payload to 8kHz mono/stereo FLTP PCM.
- **Important symbols/configuration**
  - Decoder state: `AMRContext` inside `AMRChannelsContext` (history buffers, LSP/LSF, gains, excitation, postfilter/high-pass memories).
  - Frame-level constants: `AMR_BLOCK_SIZE=160`, `AMR_SAMPLE_SCALE`, `MIN_ENERGY`, `SHARP_MAX`, postfilter/tilt constants.
  - Core pipeline functions:
    - Parsing: `unpack_bitstream`.
    - Spectral decode: `lsf2lsp_3`, `lsf2lsp_5`, interpolation helpers.
    - Pitch/fixed codebook: `decode_pitch_vector`, `decode_fixed_sparse`, `pitch_sharpening`.
    - Gain and excitation: `decode_gains`, `fixed_gain_smooth`, `anti_sparseness`.
    - Synthesis/post: `synthesis`, `postfilter`, final high-pass.
    - State rollover: `update_state`.
- **Dependencies**
  - FFmpeg CELP/ACELP utility modules (`celp_*`, `acelp_*`, `lsp.h`, `amr.h`) and `amrnbdata.h` tables.
- **Integration role**
  - Registered as `ff_amrnb_decoder`; called by libavcodec decode loop, outputs one 160-sample frame/channel per packet.
- **Risks**
  - Explicitly non-bit-exact float path; phase drift and reference mismatch are expected.
  - Error resilience is partial: `MODE_DTX` and bad-frame concealment are effectively unimplemented (`PATCHWELCOME` / minimal handling).
  - Tight dependency on table correctness and mode-conditional logic; off-by-one in pulse/lag unpacking is high impact.
  - Overflow handling reruns synthesis with pitch scaling; behavior differs from strict fixed-point reference flows.
- **Study notes**
  - Best reading order: `amrnb_decode_frame` call path, then dive into each stage.
  - Compare mode branches (`12k2`, `7k95`, low-rate modes) to see where algorithm changes are structural vs table-driven.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/amrwbdata.h`

- **Purpose**
  - Data/definition header for AMR-WB: frame/mode structures, bit reordering maps, quantizer/codebook tables, gain/filter constants, and high-band processing coefficients.
- **Important symbols/configuration**
  - Wideband core sizes/constants: `LP_ORDER=16`, `AMRWB_SFR_SIZE=64`, pitch delay bounds, spacing/prediction constants.
  - `enum Mode` (`MODE_6k60..MODE_23k85`, `MODE_SID`, `SP_LOST`, `NO_DATA`).
  - `AMRWBFrame`/`AMRWBSubFrame` and `AMR_BIT`/`AMR_OF` offset-indexed parsing scheme.
  - Per-mode bit maps `order_MODE_*` and dispatch table `amr_bit_orderings_by_mode`.
  - Major decode data: ISF dictionaries (`dico*`), means/init vectors, gain quantizers (`qua_gain_*`), anti-sparseness IR filters, high/low/band-pass coefficients, upsampling FIR, `cf_sizes_wb`.
- **Dependencies**
  - Standard integer/offset headers; designed to be consumed by AMR-WB codec source files.
- **Integration role**
  - Supplies all static codec tables needed for AMR-WB parameter unpacking and synthesis/post-processing.
- **Risks**
  - Same structural risk as AMR-NB: table-index correctness is critical and hard to validate by inspection.
  - `offsetof` mapping is sensitive to struct field layout assumptions.
  - Large static arrays increase maintenance burden and regression risk when syncing to spec/reference updates.
- **Study notes**
  - Start from `cf_sizes_wb` + bit ordering tables to understand packet structure, then follow ISF/gain/filter tables into synthesis stages.
  - For mode-dependent behavior, compare low-rate (`6k60`) and high-rate (`23k85`) tables to see added pulse/high-band parameters.

