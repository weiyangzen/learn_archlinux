# Research: sources/multimedia/ffmpeg/libavcodec/wrapped_avframe.c

Source group: `group-023406-5f94f67aa87c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/wmavoice_data.h`
- **Purpose**: Static codec tables for WMAVoice (speech codec) decoding/processing; no executable logic, only constants.
- **Important symbols/config**:
  - Large quantization/dequantization/codebook tables: `wmavoice_dq_lsp*`, `wmavoice_std_codebook`, `wmavoice_gain_*`, `wmavoice_energy_table`, `wmavoice_denoise_power_table`.
  - Interpolation/filter coeffs: `wmavoice_ipol1_coeffs`, `wmavoice_ipol2_coeffs`.
  - Model priors/statistics: `wmavoice_mean_lsf10`, `wmavoice_mean_lsf16`, `wmavoice_lsp*_intercoeff_*`.
- **Dependencies**: `<stdint.h>` only; consumed by WMAVoice implementation files elsewhere.
- **Integration role**: Core numerical backbone for LSP/LSF reconstruction, gain decoding, denoise/energy shaping, interpolation filters.
- **Risks**:
  - Extremely table-heavy; accidental edits silently break bit-exact decoding quality.
  - Memory footprint and cache pressure.
  - Hard to review correctness without reference vectors.
- **Study notes**:
  - Treat as normative data from spec/reverse-engineering.
  - Map each table to the exact decode stage in `wmavoice*.c` before modifying anything.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/wmv2.h`
- **Purpose**: Small WMV2 shared definitions/helpers.
- **Important symbols/config**:
  - Skip mode constants: `SKIP_TYPE_NONE/MPEG/ROW/COL`.
  - `wmv2_get_cbp_table_index(qscale, cbp_index)`: maps CBP VLC set based on quantizer bands (`qscale > 10`, `> 20`).
- **Dependencies**: `libavutil/attributes.h`, `<stdint.h>`.
- **Integration role**: Used by encoder/decoder to stay in sync on CBP VLC table selection.
- **Risks**:
  - Tiny function but protocol-critical; mismatch causes entropy decode failure.
- **Study notes**:
  - Verify this mapping against `ff_wmv2_inter_table` usage in both encode/decode paths.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/wmv2data.c`
- **Purpose**: Defines WMV2 alternate scan tables.
- **Important symbols/config**:
  - `ff_wmv2_scantableA`, `ff_wmv2_scantableB`.
- **Dependencies**: `wmv2data.h`.
- **Integration role**: Used when ABT (adaptive block transform) modes select non-default coefficient ordering.
- **Risks**:
  - Table corruption gives severe block artifacts and decode mismatch.
- **Study notes**:
  - Compare table intent with ABT type handling in `wmv2_decode_inter_block`.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/wmv2data.h`
- **Purpose**: Public declarations for WMV2 scan tables.
- **Important symbols/config**: extern declarations of `ff_wmv2_scantableA/B`.
- **Dependencies**: `<stdint.h>`.
- **Integration role**: Shared contract between WMV2 data and decode logic.
- **Risks**: Minimal; mostly ABI/header consistency.
- **Study notes**: Keep declaration sizes/types aligned with `wmv2data.c`.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/wmv2dec.c`
- **Purpose**: Main WMV2 decoder implementation (header parse, MB decode, motion compensation, ABT handling, codec registration).
- **Important symbols/config**:
  - `WMV2DecContext`: extends `MSMP4DecContext` + `IntraX8Context`; tracks ABT/mspel flags and per-frame/per-MB state.
  - MSPel filters and dispatch: `wmv2_mspel8_*`, `put_mspel8_mc*`, `wmv2_mspel_init`, `ff_mspel_motion`.
  - MB reconstruction: `wmv2_add_block`, `ff_wmv2_add_mb`.
  - Skip parsing: `parse_mb_skip` with skip types from `wmv2.h`.
  - Headers: `decode_ext_header`, `wmv2_decode_picture_header`, `ff_wmv2_decode_secondary_picture_header`.
  - MB entropy/residual decode: `wmv2_decode_mb`, `wmv2_decode_inter_block`, motion pred/decode helpers.
- **Dependencies**:
  - Heavy reuse of FFmpeg MPEG/H.263/MSMPEG4 infra (`mpegvideo*`, `h263dec`, `msmpeg4dec`, `intrax8`, DSP helpers).
  - `wmv2.h`, `wmv2data.h`, `wmv2dec.h`.
- **Integration role**:
  - Registered as `ff_wmv2_decoder`.
  - Hooks into generic H.263 frame pipeline via `ff_h263_decode_frame`.
- **Risks**:
  - Bitstream safety is guarded by many `get_bits_left` checks, but complexity is high.
  - Cast-based context layering (`(WMV2DecContext*)`) depends on strict struct layout assumptions.
  - ABT/MSPel edge handling is error-prone (border emulation, halfpel/quarterpel state).
  - Slice threading assumptions explicitly noted in MB decode path.
- **Study notes**:
  - Trace decode order: picture header → secondary header → per-MB mode/motion/residual.
  - Focus first on `parse_mb_skip`, `wmv2_decode_mb`, and MSPel path for practical debugging.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/wmv2dec.h`
- **Purpose**: Exposes WMV2 decoder-side helper APIs.
- **Important symbols/config**:
  - `ff_wmv2_decode_secondary_picture_header`
  - `ff_wmv2_add_mb`
  - `ff_mspel_motion`
- **Dependencies**: `mpegvideo.h`, forward declaration of `H263DecContext`.
- **Integration role**: Links WMV2 logic with shared decode pipeline modules.
- **Risks**: Signature drift would break cross-file integration.
- **Study notes**: Keep API aligned with call sites in H.263/MSMPEG4 decode flow.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/wmv2dsp.c`
- **Purpose**: WMV2-specific IDCT implementation and DSP context init.
- **Important symbols/config**:
  - Integer IDCT constants `W0..W7`.
  - 1D transforms: `wmv2_idct_row`, `wmv2_idct_col`.
  - Pixel ops: `wmv2_idct_add_c`, `wmv2_idct_put_c`.
  - Init entry: `ff_wmv2dsp_init` (+ optional MIPS override).
- **Dependencies**: `idctdsp.h`, `wmv2dsp.h`, `libavutil/common.h`, `mathops.h`.
- **Integration role**: Populates `IDCTDSPContext` for WMV2 decode/recon paths.
- **Risks**:
  - Integer rounding/scaling choices are bit-exact sensitive.
  - Architecture-specific overrides may diverge behavior/perf.
- **Study notes**:
  - Verify output against reference vectors when touching constants/shifts.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/wmv2dsp.h`
- **Purpose**: Header for WMV2 DSP init hooks.
- **Important symbols/config**:
  - `ff_wmv2dsp_init`
  - `ff_wmv2dsp_init_mips`
- **Dependencies**: forward declaration `IDCTDSPContext`.
- **Integration role**: Allows codec init path to choose generic/arch DSP.
- **Risks**: Low; mostly linkage/portability.
- **Study notes**: Ensure new arch ports mirror API and permutation expectations.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/wmv2enc.c`
- **Purpose**: WMV2 encoder implementation and registration.
- **Important symbols/config**:
  - `WMV2EncContext` state mirrors decode-side bitstream flags.
  - `encode_ext_header`: writes 4-byte extradata (`WMV2_EXTRADATA_SIZE`).
  - `wmv2_encode_picture_header`: per-frame syntax emission.
  - `wmv2_encode_mb`: MB coding (CBP, motion, blocks) using MSMPEG4 tools.
  - `wmv2_encode_init`: hooks callbacks into MPEG encoder core.
- **Dependencies**:
  - MPEG/MSMPEG4 encode infrastructure (`mpegvideoenc`, `msmpeg4enc`, tables).
  - `wmv2.h` for CBP table index logic.
- **Integration role**:
  - Registered as `ff_wmv2_encoder`.
  - Reuses shared MPV encode engine via callback wiring.
- **Risks**:
  - Comment notes feature parity is intentionally limited vs full WMV2 bitstream variants.
  - Header/flag mismatch vs decoder would break interoperability.
  - Writes fixed-size extradata; assumes expected container/decoder handling.
- **Study notes**:
  - Compare emitted bits against decode parser (`decode_ext_header`, secondary header) for strict symmetry.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/wnv1.c`
- **Purpose**: Decoder for Winnov WNV1 video.
- **Important symbols/config**:
  - VLC table bootstrap: `code_tab`, `code_vlc`, `wnv1_init_static`.
  - `wnv1_get_code`: delta/value reconstruction helper with shift logic.
  - `decode_frame`: decodes packed YUV422P stream with predictor state (`prev_y/u/v`).
  - `decode_init`: validates width and sets pixfmt `AV_PIX_FMT_YUV422P`.
- **Dependencies**: bitreader/VLC decode core (`get_bits`, `VLC_INIT_STATIC_TABLE...`), threading one-time init.
- **Integration role**: Registered as `ff_wnv1_decoder`.
- **Risks**:
  - Header nibble interpretation (`buf[2] >> 4`) has fallback heuristics; malformed streams can behave oddly.
  - Predictor-based decode can amplify bitstream errors spatially.
- **Study notes**:
  - Keep an eye on shift/path selection and boundary checks (`buf_size`, `init_get_bits8`).

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/wrapped_avframe.c`
- **Purpose**: Passthrough codec wrapping an `AVFrame` into `AVPacket` and back.
- **Important symbols/config**:
  - Encoder: clones frame, stores serialized `AVFrame` struct in packet buffer managed by custom release callback.
  - Decoder: requires `AV_PKT_FLAG_TRUSTED`, then `av_frame_ref` from packet payload.
  - `wrapped_avframe_release_buffer`: frees embedded frame when packet buffer released.
- **Dependencies**: frame/buffer utilities (`av_frame_clone/ref/move_ref/free`, `av_buffer_create`).
- **Integration role**: Provides `ff_wrapped_avframe_encoder` and `ff_wrapped_avframe_decoder` (utility/internal transport codec).
- **Risks**:
  - Security-sensitive: decoder explicitly rejects untrusted packets (`EPERM`).
  - Relies on in-memory FFmpeg `AVFrame` layout contract; not portable wire format for external interchange.
- **Study notes**:
  - Intended for intra-process/trusted paths, not archival/network format.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/ws-snd1.c`
- **Purpose**: Decoder for Westwood SND1 audio codec.
- **Important symbols/config**:
  - Initializes mono + `AV_SAMPLE_FMT_U8`.
  - Core decode loop interprets block commands (`code` from top 2 bits, `count` from low 6):
    - 2-bit ADPCM, 4-bit ADPCM (`ws_adpcm_4bit`), raw copy, run, and “big delta”.
  - Packet starts with little-endian `out_size`, `in_size`.
- **Dependencies**: FFmpeg audio decode framework + endian helpers.
- **Integration role**: Registered as `ff_ws_snd1_decoder`.
- **Risks**:
  - Mixed command semantics; malformed packets may truncate output (guarded by bounds checks).
  - Stateful sample predictor (`sample`) means local corruption can cascade within frame.
- **Study notes**:
  - Verify command parsing against reference VQA docs when debugging compatibility.

