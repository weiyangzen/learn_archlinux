# Research: sources/multimedia/ffmpeg/libavcodec/rv34_parser.c

Source group: `group-023374-91ea74b1707a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/rv30dsp.c`

- **Purpose**: Implements RV30-specific luma motion-compensation kernels (third-pel interpolation) and wires them into `RV34DSPContext`.
- **Important symbols/config**:
  - Macro generators: `RV30_LOWPASS`, `RV30_MC` create many `put_/avg_` + `8/16` + `mcXY` variants.
  - Pixel ops: `op_put` (overwrite) and `op_avg` (blend with existing dst).
  - Init entrypoint: `ff_rv30dsp_init(RV34DSPContext *c)`.
- **Dependencies**:
  - Uses `ff_crop_tab + MAX_NEG_CROP` for clamped sample writes.
  - Reuses H.264 DSP init products: `ff_h264qpel_init`, `ff_h264chroma_init`.
  - Extends base RV34 DSP via `ff_rv34dsp_init(c)`.
- **Integration role**:
  - Fills `c->put_pixels_tab`/`avg_pixels_tab` entries for RV30 third-pel positions while keeping `[...][0]` from H.264 qpel.
  - Assigns chroma MC from H.264 chroma tables.
- **Risks**:
  - Heavy macro expansion reduces readability and increases maintenance error risk.
  - Filters read beyond immediate block (`src[-1]`, `src[9]` etc.); correctness depends on caller edge emulation.
  - Integer filter constants are hand-coded; accidental drift vs spec is hard to detect.
- **Study notes**:
  - Start from `ff_rv30dsp_init` table mapping (`mc10`, `mc20`, `mc11`, etc.) to understand motion-vector fractional index semantics.

---

### `sources/multimedia/ffmpeg/libavcodec/rv34.c`

- **Purpose**: Core RV30/RV40 decoder pipeline: VLC table construction, macroblock/slice parsing, MV prediction and MC, inverse-transform application, frame lifecycle.
- **Important symbols/config**:
  - Static VLC state: `intra_vlcs`, `inter_vlcs`, `table_data[117592]`, builders `rv34_gen_vlc[_ext]`, `rv34_init_tables`.
  - MB decode path: `rv34_decode_intra_mb_header`, `rv34_decode_inter_mb_header`, `rv34_decode_mv`, `rv34_decode_block`.
  - MC path: `rv34_mc`, `rv34_mc_1mv`, `rv34_mc_2mv`, `rv34_mc_2mv_skip`, RV4 weighting `rv4_weight`.
  - Public API: `ff_rv34_decode_init`, `ff_rv34_decode_frame`, `ff_rv34_decode_end`, thread-context update.
- **Dependencies**:
  - FFmpeg MPEG decode framework (`MpegEncContext`, ER, frame threading/progress, bitstream helpers).
  - RV tables/defs from `rv34data.h`, `rv34vlc.h`, `rv34.h`.
  - DSP and prediction via `RV34DSPContext`, H.264 intra pred (`ff_h264_pred_init`), qpel/chroma callbacks.
- **Integration role**:
  - Bridges codec-specific syntax (slice headers, RV MB types, RV VLCs) into generic FFmpeg decode/motion-recon infrastructure.
  - Handles packetized multi-slice frame assembly and output frame selection (B vs reference display behavior).
- **Risks**:
  - Complex state machine across partial slices and threading; easy to regress with reinit/dimension changes.
  - Many edge-dependent pointer calculations in `rv34_mc`; safety relies on emulated-edge path being correctly triggered.
  - B-frame timing/weight arithmetic (`GET_PTS_DIFF`, `mv_weight*`) is subtle and wraparound-sensitive.
  - Large static VLC table must be sized correctly for all generated tables; overflow would be catastrophic.
- **Study notes**:
  - Read flow in order: `ff_rv34_decode_frame` -> `rv34_decode_slice` -> macroblock decode functions.
  - For motion behavior, compare RV30 (`r->rv30`) branches vs RV40 branches; they differ in MV prediction and weighting.

---

### `sources/multimedia/ffmpeg/libavcodec/rv34.h`

- **Purpose**: Shared RV30/RV40 decoder declarations and core context/type contracts.
- **Important symbols/config**:
  - MB type enum `RV40BlockTypes`.
  - VLC container `RV34VLC`, slice descriptor `SliceInfo`.
  - Main decoder state `RV34DecContext` with parser hooks (`parse_slice_header`, `decode_mb_info`, `decode_intra_types`, `loop_filter`).
  - API exports: `ff_rv34_decode_init/frame/end/update_thread_context`, `ff_rv34_get_start_offset`.
- **Dependencies**:
  - FFmpeg codec core (`AVCodecContext`, `MpegEncContext`, `GetBitContext`).
  - DSP/prediction headers (`rv34dsp.h`, `h264pred.h`).
- **Integration role**:
  - Defines the interface between generic RV34 core (`rv34.c`) and RV30/RV40-specific front-ends (header parsing, MB mode decode, filtering).
- **Risks**:
  - Context is densely packed and highly stateful; incorrect init/reset of fields can create nonlocal bugs.
  - Function-pointer contract must match per-codec implementations exactly.
- **Study notes**:
  - Track `RV34DecContext` fields by lifecycle: alloc/init, per-frame, per-slice, per-MB.

---

### `sources/multimedia/ffmpeg/libavcodec/rv34_parser.c`

- **Purpose**: Lightweight parser to derive frame type and reconstruct PTS/DTS alignment for RV30/RV40 packets.
- **Important symbols/config**:
  - `RV34ParseContext { key_dts, key_pts }` tracks reference timing anchor.
  - `rv34_parse(...)` reads slice table layout and extracts header bits (`type`, `pts`) with RV30 vs RV40 bit offsets.
  - Parser registration: `ff_rv34_parser`.
- **Dependencies**:
  - FFmpeg parser API (`AVCodecParserContext`, `FFCodecParser`), endian helpers (`AV_RB32`).
- **Integration role**:
  - Supplies `s->pict_type` and synthesized `s->pts` before decode stage; essential for B-frame timestamp ordering.
- **Risks**:
  - Assumes packet header structure (`13 + *buf * 8` minimum) and fixed bit packing; malformed streams may bypass rich validation.
  - 13-bit timestamp wrap math is intentional but easy to misread/alter incorrectly.
- **Study notes**:
  - Verify parser timestamp outputs against decoder-side `GET_PTS_DIFF` behavior when debugging A/V sync issues.

---

### `sources/multimedia/ffmpeg/libavcodec/rv34data.h`

- **Purpose**: Static tables for RV34 entropy decoding, quantization mapping, and slice-offset coding.
- **Important symbols/config**:
  - Entropy helpers: `rv34_count_ones`, `rv34_cbp_code`, `modulo_three_table`.
  - Quantization maps: `rv34_chroma_quant`, `rv34_qscale_tab`, `rv34_quant_to_vlc_set`.
  - Slice offset coding: `rv34_mb_max_sizes`, `rv34_mb_bits_sizes`.
- **Dependencies**:
  - Consumed directly by `rv34.c` VLC generation/coeff decode and slice start-offset parsing.
- **Integration role**:
  - Acts as codec model data; decode behavior is table-driven from here.
- **Risks**:
  - Any table corruption or mismatch with bitstream spec causes systematic decode failures/artifacts.
  - `quant_to_vlc_set` has noted invalid tail entries for intra; callers must keep quant bounds logic correct.
- **Study notes**:
  - `modulo_three_table` is central to packed 4-tuple symbol expansion in VLC generation.

---

### `sources/multimedia/ffmpeg/libavcodec/rv34dsp.c`

- **Purpose**: C-reference RV34 inverse transform/IDCT-add primitives and DSP context initialization with arch overrides.
- **Important symbols/config**:
  - Transform core: `rv34_row_transform`.
  - Reconstruction: `rv34_idct_add_c`, `rv34_idct_dc_add_c`.
  - DC-block inverse transforms: `rv34_inv_transform_noround_c`, `rv34_inv_transform_dc_noround_c`.
  - Init: `ff_rv34dsp_init`.
- **Dependencies**:
  - `RV34DSPContext` contract from `rv34dsp.h`.
  - Arch-specific init hooks (`*_arm`, `*_riscv`, `*_x86`).
- **Integration role**:
  - Provides default scalar implementation and function-pointer population used by macroblock reconstruction in `rv34.c`.
- **Risks**:
  - Fixed-point constants/rounding behavior are codec-specific; small changes can break conformance.
  - Block zeroing side effect in `rv34_idct_add_c` is relied upon by caller logic.
- **Study notes**:
  - Compare with SVQ3-style transform comments; useful when validating integer-transform correctness.

---

### `sources/multimedia/ffmpeg/libavcodec/rv34dsp.h`

- **Purpose**: DSP interface definition for RV30/40 decode (MC, chroma MC, weighting, transforms, loop filters).
- **Important symbols/config**:
  - Function typedefs: `rv40_weight_func`, `rv34_inv_transform_func`, `rv34_idct_add_func`, loop-filter funcs.
  - `RV34DSPContext` function tables for luma/chroma put+avg, weighting, transform, filtering.
  - Init APIs: `ff_rv30dsp_init`, `ff_rv34dsp_init`, `ff_rv40dsp_init` + arch-specific variants.
- **Dependencies**:
  - H.264 chroma/qpel function types (`h264chroma.h`, `qpeldsp.h`).
- **Integration role**:
  - Central ABI between codec core (`rv34.c`) and optimized DSP backends (C/ASM/arch).
- **Risks**:
  - Width/alignment expectations are encoded in comments, not types; backend mismatch can cause memory faults or corruption.
  - Multi-dimensional tables require strict index semantics (`[blocksize][dxy]`, etc.).
- **Study notes**:
  - When tracing MC bugs, verify both function-table assignment (init path) and call-site indexing (especially `dxy` and width selector).

