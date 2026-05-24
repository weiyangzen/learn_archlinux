# Research: sources/multimedia/ffmpeg/libavcodec/wmalosslessdec.c

Source group: `group-023405-c8491c36aa26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/wmalosslessdec.c`
- **Purpose**: Implements `AV_CODEC_ID_WMALOSSLESS` decoding, including packet reassembly, frame/subframe parsing, entropy/residual decode, inverse prediction/filter stages, and planar PCM output (`S16P` or `S32P` for 24-bit).
- **Important symbols/config**: `WmallDecodeCtx`, `WmallChannelCtx`; limits like `WMALL_MAX_CHANNELS=8`, `MAX_SUBFRAMES=32`, `MAX_ORDER=256`; feature flags in `decode_flags` (`len_prefix`, DRC, V3RTM); per-tile tools (`do_ac_filter`, `do_mclms`, `do_inter_ch_decorr`, `do_lpc`).
- **Dependencies**: FFmpeg bit I/O (`GetBitContext`, `PutBitContext`), `lossless_audiodsp` for scalarproduct+madd paths, `wma_common` helpers (`ff_wma_get_frame_len_bits`), channel-layout utilities, frame allocation/buffer APIs.
- **Integration role**: Registered as `ff_wmalossless_decoder`; `decode_packet()` handles reservoir/cross-packet assembly, `decode_frame()` and `decode_subframe()` produce decoded samples and fill `AVFrame`; supports flush/close lifecycle.
- **Risks/limitations**: Explicitly unsupported/partial paths (`Arithmetic coding` => `PATCHWELCOME`, LPC inverse flagged as likely wrong output); many bitstream-dependent loops and adaptive predictor state transitions are fragile on malformed streams; heavy statefulness across packets (`num_saved_bits`, `frame_offset`) means packet-loss handling correctness is critical.
- **Study notes**: Trace decode order: `decode_tilehdr` → `decode_subframe` → `decode_channel_residues` → `revert_cdlms/mclms/inter_ch/acfilter`; compare with `wmaprodec.c` for shared packet/framing patterns and different transform domain.

## `sources/multimedia/ffmpeg/libavcodec/wmaprodata.h`
- **Purpose**: Static data tables for WMA Pro decoding (band definitions, VLC/Huffman/run-level/vector tables, and default decorrelation matrices).
- **Important symbols/config**: `critical_freq[]`, `scale_table`, `scale_rl_table` + `scale_rl_run/level`, coefficient tables (`coef0_*`, `coef1_*`), vector tables (`vec4_*`, `vec2_table`, `vec1_table`), `default_decorrelation_matrices` and channel-count offsets via `default_decorrelation[]`.
- **Dependencies**: Included by `wmaprodec.c`; data consumed by VLC table init macros and decode paths (`decode_coeffs`, scale-factor decode, multichannel transform decode).
- **Integration role**: Central codec-constant source; no executable logic, but decoding correctness and bitstream compatibility depend on these exact table values.
- **Risks/limitations**: Any accidental table corruption silently breaks decode quality/bitstream sync; mixed table encodings (length/symbol pairs vs run-level arrays) require careful matching with consuming code assumptions.
- **Study notes**: Map each table to its consumer in `decode_init_static()`, `decode_coeffs()`, and `decode_scale_factors()` to validate symbol/range semantics.

## `sources/multimedia/ffmpeg/libavcodec/wmaprodec.c`
- **Purpose**: Main WMA Pro/XMA1/XMA2 decoder: packet/frame/subframe parsing, coefficient decode, scale-factor handling, channel decorrelation transforms, inverse quantization, IMDCT, window/overlap-add, plus XMA multi-stream assembly.
- **Important symbols/config**: `WMAProDecodeCtx`, `WMAProChannelCtx`, `WMAProChannelGrp`, `XMADecodeCtx`; codec limits (`WMAPRO_MAX_CHANNELS=8`, block sizes 2^6..2^13); static VLC tables (`sf_vlc`, `vec4_vlc`, `coef_vlc[]`); per-block TX contexts/windows.
- **Dependencies**: Uses `wmaprodata.h` tables, `AVTX` MDCT API, `AVFloatDSPContext`, sine-window init, WMA helpers (`ff_wma_get_large_val`, run-level decode), audio FIFO for XMA stream interleave/output.
- **Integration role**: Registers three decoders (`ff_wmapro_decoder`, `ff_xma1_decoder`, `ff_xma2_decoder`); shared core `decode_packet()/decode_frame()/decode_subframe()` with codec-id-specific init/packet-header handling; flush/end manage persistent overlap and packet state.
- **Risks/limitations**: Multiple `PATCHWELCOME` branches (reserved transform bits, unknown transform types, >6 coupled channels fallback limits, oversized/unsupported configs); complex state machine across packets and stream variants increases desync risk; many malformed-bitstream branches return partial output or reset state.
- **Study notes**: Follow initialization math first (`sfb_offsets`, `sf_offsets`, subwoofer cutoffs), then subframe path (`decode_channel_transform` → `decode_scale_factors` → `decode_coeffs` → inverse transform/IMDCT/window). XMA path is best studied separately via `XMADecodeCtx` + FIFO flow.

## `sources/multimedia/ffmpeg/libavcodec/wmavoice.c`
- **Purpose**: CELP-style WMAVoice decoder for mono float output, including packet/superframe framing, LSP dequantization, pitch/fixed/adaptive codebook synthesis, and optional postfilter chain (APF/Wiener/DC/AGC/Kalman smoothing).
- **Important symbols/config**: `WMAVoiceContext`; frame taxonomy `frame_descs[]` with ACB/FCB modes; limits (`MAX_FRAMESIZE=160`, `MAX_FRAMES=3`, superframe 480 samples); VBM tree decode (`decode_vbmtree`); spillover cache (`sframe_cache`, `spillover_nbits`).
- **Dependencies**: ACELP/CELP helpers (`celp_filters`, `acelp_vectors`, `acelp_filters`, `lsp`), `wmavoice_data.h` lookup tables, `AVTX` RDFT/IRDFT/DCT/DST for postfilter, sine windows, FFmpeg bitstream and buffer APIs.
- **Integration role**: `ff_wmavoice_decoder` entry; parses packet headers and superframes, handles cross-packet superframe spillover, synthesizes 3 frames per superframe, updates excitation/synthesis/LSP history, outputs `AV_SAMPLE_FMT_FLT` mono.
- **Risks/limitations**: Explicit unsupported mode (`WMAPro-in-WMAVoice`); strict extradata assumptions (`extradata_size==46`); sensitive pitch/range constraints and many bitfield-derived branches; cache/spillover bit-copy path can desync on malformed packets.
- **Study notes**: Start from `wmavoice_decode_init()` (flags/extradata), then `parse_packet_header()` and `synth_superframe()` orchestration; for signal quality behavior, inspect `synth_frame()` + `postfilter()` + `wiener_denoise()` together.

