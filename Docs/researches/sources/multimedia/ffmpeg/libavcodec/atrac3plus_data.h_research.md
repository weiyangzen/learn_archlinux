# Research: sources/multimedia/ffmpeg/libavcodec/atrac3plus_data.h

Source group: `group-023308-514892bac1fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/atrac3plus.c`
- **Purpose:** ATRAC3+ bitstream parser for one channel unit; decodes quant-unit metadata, spectrum, gain control, tone/wave data, and noise flags into `Atrac3pChanUnitCtx`.
- **Important symbols/config:** static VLC pools (`tables_data`, `*_vlc_tabs`), `build_canonical_huff()`, `ff_atrac3p_init_vlcs()`, main entry `ff_atrac3p_decode_channel_unit()`, many mode-switch parsers (`decode_channel_wordlen`, `decode_channel_sf_idx`, gain/tone decode helpers).
- **Dependencies:** `get_bits.h`/`get_vlc2`, FFmpeg logging/errors, tables from `atrac3plus_data.h`, structs from `atrac3plus.h`.
- **Integration role:** front-end parser feeding decode state used by `atrac3plusdec.c` reconstruction/DSP stages.
- **Risks:** very branch-heavy mode logic; many bounds/validity checks rely on table consistency; subtle master/slave stereo prediction paths; partial feature gap (`amplitude_mode==0` returns `AVERROR_PATCHWELCOME`).
- **Study notes:** trace decode order from `ff_atrac3p_decode_channel_unit`; focus on `used_quant_units` derivation and how table type/full-table flags affect spectrum decode.

## `sources/multimedia/ffmpeg/libavcodec/atrac3plus.h`
- **Purpose:** shared ATRAC3+ decoder API/types/constants.
- **Important symbols/config:** frame/subband constants (`ATRAC3P_SUBBANDS`, `ATRAC3P_FRAME_SAMPLES`), `Atrac3pChanParams`, `Atrac3pWaveSynthParams`, `Atrac3pChanUnitCtx`, public decode/DSP function prototypes.
- **Dependencies:** `atrac.h` (gain structs), `libavutil` DSP/tx headers, `avcodec`/bitreader.
- **Integration role:** contract between parser (`atrac3plus.c`), top-level decoder (`atrac3plusdec.c`), and DSP backend (`atrac3plusdsp.c`).
- **Risks:** many fixed-size arrays (32 qu, 2048 coeffs, 48 tones) assume spec-valid bounds; pointer-swapped history buffers require strict lifecycle discipline.
- **Study notes:** map history pointers (`*_prev`) and swap points in frame reconstruction to understand overlap/add behavior.

## `sources/multimedia/ffmpeg/libavcodec/atrac3plus_data.h`
- **Purpose:** static ATRAC3+ coding tables: Huffman codebook descriptors, symbol translation tables, shapes, weights, spectrum/gain/tone metadata.
- **Important symbols/config:** `atrac3p_*_cbs`, `*_xlats`, `atrac3p_spectra_tabs`, `atrac3p_ct_restricted_to_full`, shape/weight maps (`atrac3p_wl_shapes`, `atrac3p_sf_shapes`, `atrac3p_*_weights`).
- **Dependencies:** consumed by `ff_atrac3p_init_vlcs()` and per-field decoders.
- **Integration role:** declarative core of entropy decoding behavior; parser logic is largely table-driven.
- **Risks:** correctness is table-integrity sensitive; any mismatch between table ordering and parser assumptions can silently corrupt decode.
- **Study notes:** keep a mapping sheet: `(table_type, code_tab, wordlen) -> spectra tab index`; this is key for following `decode_spectrum()`.

## `sources/multimedia/ffmpeg/libavcodec/atrac3plusdec.c`
- **Purpose:** full ATRAC3+ decoder orchestration: init, per-packet frame decode, channel-block routing, spectral dequant+reconstruction, output channel mapping.
- **Important symbols/config:** `ATRAC3PContext`, `set_channel_params()`, `atrac3p_decode_init()`, `decode_residual_spectrum()`, `reconstruct_frame()`, `atrac3p_decode_frame()`, codec registrations (`ff_atrac3p_decoder`, `ff_atrac3pal_decoder`).
- **Dependencies:** parser API from `atrac3plus.c`, DSP API from `atrac3plusdsp.c`, `atrac.h` gain compensation, `libavutil/tx` MDCT/IDCT.
- **Integration role:** glue layer between container packets and audio frame output; coordinates parser state and DSP transforms.
- **Risks:** strict dependence on expected channel-unit sequence vs configured layout; unsupported extension units; stateful overlap buffers can desync after malformed frames.
- **Study notes:** read execution path in order: parse unit -> residual spectrum -> IMDCT/gain/tones/IPQF -> channel remap.

## `sources/multimedia/ffmpeg/libavcodec/atrac3plusdsp.c`
- **Purpose:** ATRAC3+ DSP backend: static tables, tone synthesis, power compensation, IMDCT windowing, IPQF synthesis filterbank.
- **Important symbols/config:** `ff_atrac3p_qu_to_spec_pos`, `ff_atrac3p_sf_tab`, `ff_atrac3p_mant_tab`, `ff_atrac3p_generate_tones()`, `ff_atrac3p_power_compensation()`, `ff_atrac3p_imdct()`, `ff_atrac3p_ipqf()`.
- **Dependencies:** float DSP ops (`AVFloatDSPContext`), tx functions, `atrac3plus.h` state structs, static coeff/noise tables.
- **Integration role:** converts parsed quantized spectral data into time-domain PCM subband output.
- **Risks:** numerics and table correctness are critical; envelope reconstruction for tones is subtle; IPQF ring-buffer indexing (`mod23_lut`) is easy to break in refactors.
- **Study notes:** treat this as four stages: dequant-related helpers, tones, MDCT+window, IPQF; verify buffer sizes/alignment assumptions.

## `sources/multimedia/ffmpeg/libavcodec/atrac9dec.c`
- **Purpose:** separate ATRAC9 decoder pipeline (not ATRAC3+), including bit allocation gradients, scalefactor/coeff decode, stereo tools, band extension, IMDCT overlap.
- **Important symbols/config:** `ATRAC9Context`, `ATRAC9BlockData`, `ATRAC9ChannelData`, `parse_gradient`, `parse_band_ext`, `read_scalefactors`, `read_coeffs_*`, `apply_band_extension`, `atrac9_decode_block/frame/init`.
- **Dependencies:** `atrac9tab.h` (all core tables/codebooks), FFmpeg VLC/bitreader/tx/fdsp/lfg infrastructure.
- **Integration role:** standalone decoder registered as `ff_atrac9_decoder`; shares FFmpeg framework patterns with ATRAC3+ but different syntax/tools.
- **Risks:** many mode-dependent parse paths; reused-parameter flag handling can invalidate state; band-extension and stereo coupling branches are error-prone.
- **Study notes:** start from `atrac9_decode_block()`; it is the control center for all tool stages and validates most invariants.

