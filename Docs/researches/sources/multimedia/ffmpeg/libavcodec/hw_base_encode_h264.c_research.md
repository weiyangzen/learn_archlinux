# Research: sources/multimedia/ffmpeg/libavcodec/hw_base_encode_h264.c

Source group: `group-023342-65d326bd5e5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/hw_base_encode_h264.c`
- **Purpose:** Builds baseline H.264 parameter sets (SPS/PPS + optional HRD/SEI timing state) for hardware encoders from generic codec context and HW encode options.
- **Important symbols/config:** `ff_hw_base_encode_init_params_h264()`, `FFHWBaseEncodeH264{raw_sps,raw_pps,sei_buffering_period,dpb_frames}`, `FF_HW_H264_SEI_TIMING`, profile/constraint flags, `pic_order_cnt_type`, cropping/VUI fields, CABAC toggle, fixed QP (`fixed_qp_idr`), HRD fields from bitrate/buffer.
- **Dependencies:** `h2645data.h` (SAR table), `h264_levels.h` (`ff_h264_guess_level`), `pixdesc` (`av_pix_fmt_desc_get`), AVCodecContext color/rate/timebase metadata.
- **Integration role:** Shared helper for multiple HW backends so backend-specific encoders can emit consistent SPS/PPS/VUI defaults and level signaling.
- **Risks:** Assumes 4:2:0 input only; framerate inference uses integer divide; HRD value scaling/bit shifts are sensitive; level fallback to 6.2 may hide non-conformance.
- **Study notes:** Trace callsites in VAAPI/QSV/NVENC wrappers to see which opts are populated and whether backend overwrites SPS/PPS later.

## `sources/multimedia/ffmpeg/libavcodec/hw_base_encode_h264.h`
- **Purpose:** Declares shared H.264 HW-encode state/options and init API.
- **Important symbols/config:** `FFHWBaseEncodeH264`, `FFHWBaseEncodeH264Opts`, flag `FF_HW_H264_SEI_TIMING`, and `ff_hw_base_encode_init_params_h264()`.
- **Dependencies:** `hw_base_encode.h`, `cbs_h264.h` raw bitstream structs.
- **Integration role:** Contract between generic HW encode framework and codec-specific backend.
- **Risks:** Option semantics (e.g., `cabac`, `fixed_qp_idr`, HRD sizes) must match backend expectations exactly.
- **Study notes:** Compare with H.265 opts for parity gaps (e.g., tile/slice controls exist only on H.265 side).

## `sources/multimedia/ffmpeg/libavcodec/hw_base_encode_h265.c`
- **Purpose:** Initializes HEVC VPS/SPS/PPS (including PTL/VUI/tile config) for HW encoders.
- **Important symbols/config:** `ff_hw_base_encode_init_params_h265()`, `ptl` flags, level guess via `ff_h265_guess_level`, conformance window, CTB/transform defaults, tile layout detection (`uniform_spacing_flag`), `init_qp_minus26`, `cu_qp_delta_enabled_flag`.
- **Dependencies:** `h2645data.h`, `h265_profile_level.h`, pixel format descriptor for chroma/bit depth.
- **Integration role:** Common HEVC parameter bootstrap for backend encoders; centralizes default profile/level/timing/tiling behavior.
- **Risks:** Hardcoded SPS capability comments note Intel i965-era assumptions; may mismatch newer drivers/hardware. Tile arrays rely on caller-provided dimensions consistency.
- **Study notes:** Validate backend overrides of CTB/SAO/temporal MVP; this file intentionally disables some tools for compatibility.

## `sources/multimedia/ffmpeg/libavcodec/hw_base_encode_h265.h`
- **Purpose:** Declares HEVC shared init structs and API.
- **Important symbols/config:** `FFHWBaseEncodeH265` with raw VPS/SPS/PPS, `FFHWBaseEncodeH265Opts` (tier, QP delta, tiles, slices, column/row widths), `ff_hw_base_encode_init_params_h265()`.
- **Dependencies:** `hw_base_encode.h`, `cbs_h265.h`.
- **Integration role:** Shared schema for codec-independent HW encode core and HEVC backends.
- **Risks:** Fixed-size tile arrays (`22`) require caller bounds discipline.
- **Study notes:** Review who sets `nb_slices/slice_block_*` to understand level guess inputs.

## `sources/multimedia/ffmpeg/libavcodec/hwaccel_internal.h`
- **Purpose:** Internal extension of public `AVHWAccel` with FFmpeg-private callbacks/capabilities.
- **Important symbols/config:** `FFHWAccel` struct; callbacks `start_frame/decode_params/decode_slice/end_frame`, `alloc_frame`, `init/uninit/frame_params/update_thread_context/flush/free_frame_priv`; caps `HWACCEL_CAP_ASYNC_SAFE`, `HWACCEL_CAP_THREAD_SAFE`; helper macros `FF_HW_CALL`, `FF_HW_HAS_CB`.
- **Dependencies:** `avcodec.h`, `refstruct`.
- **Integration role:** Core glue enabling codec parsers to dispatch decoded syntax units into hardware-specific implementations.
- **Risks:** Callback contract complexity (threading, lifetime, optionality) is error-prone for new hwaccels.
- **Study notes:** Cross-read a concrete hwaccel implementation to map mandatory vs optional callbacks in practice.

## `sources/multimedia/ffmpeg/libavcodec/hwaccels.h`
- **Purpose:** Central extern declaration list of all compiled `FFHWAccel` instances.
- **Important symbols/config:** Dozens of codec+backend symbols (`ff_h264_vaapi_hwaccel`, `ff_hevc_nvdec_hwaccel`, etc.).
- **Dependencies:** `FFHWAccel` type from internal headers via includers.
- **Integration role:** Link-time registry surface used by codec hw-config tables and selection logic.
- **Risks:** Declaration/definition mismatches or stale entries break build/link across feature configs.
- **Study notes:** Useful index for backend coverage by codec.

## `sources/multimedia/ffmpeg/libavcodec/hwconfig.h`
- **Purpose:** Internal hardware configuration descriptors and macros for codecs/encoders.
- **Important symbols/config:** `AVCodecHWConfigInternal { public, hwaccel }`, `ff_hwaccel_uninit()`, macros `HW_CONFIG_HWACCEL`, `HWACCEL_*`, `HW_CONFIG_INTERNAL`, encoder config macros.
- **Dependencies:** `avcodec.h`, `hwaccels.h`.
- **Integration role:** Normalizes how codecs expose supported hw pixel formats/methods/device types to `avcodec_get_hw_config()`.
- **Risks:** Macro-heavy API can hide incorrect method flags/device type pairings.
- **Study notes:** Check codec files that instantiate these macros to see runtime hardware negotiation behavior.

## `sources/multimedia/ffmpeg/libavcodec/idcinvideo.c`
- **Purpose:** Decoder for Quake II CIN intraframe Huffman video to `AV_PIX_FMT_PAL8`.
- **Important symbols/config:** `IdcinContext`, 256 Huffman trees (`huff_nodes`), init from 64KB extradata table, `idcin_decode_vlcs()`, per-packet palette update via `ff_copy_palette`.
- **Dependencies:** `decode.h` buffer API, palette helpers, packet extradata contract from demuxer.
- **Integration role:** Legacy game-media codec path in libavcodec.
- **Risks:** Strict extradata size requirement; bitstream decode can fail late; naive tree traversal is CPU-simple but unoptimized.
- **Study notes:** Demuxer-decoder contract is critical: extradata reused for both tables and palette signaling.

## `sources/multimedia/ffmpeg/libavcodec/idctdsp.c`
- **Purpose:** Generic IDCT DSP dispatch and C fallbacks for clamped pixel ops / IDCT variants.
- **Important symbols/config:** `ff_idctdsp_init()`, permutation setup (`ff_init_scantable_permutation`), lowres IDCT paths, bit-depth-specific simple IDCTs, optional FAAN/XVID selection, architecture-specific init hooks.
- **Dependencies:** `simple_idct`, `faanidct`, `xvididct`, arch backends (`*_init_x86/arm/...`), AVCodecContext `idct_algo/lowres/bits_per_raw_sample`.
- **Integration role:** Shared low-level transform backend used by multiple video decoders.
- **Risks:** Function-pointer matrix has many mode branches; mismatched permutation/type can corrupt output subtly.
- **Study notes:** For performance/bugs, inspect final function pointers after arch init override.

## `sources/multimedia/ffmpeg/libavcodec/idctdsp.h`
- **Purpose:** Public internal header for IDCTDSP context and API.
- **Important symbols/config:** `enum idct_permutation_type`, `IDCTDSPContext` function pointers (`idct_put/add/idct`, clamped ops), `idct_permutation[64]`, arch init prototypes.
- **Dependencies:** AVCodecContext forward declaration.
- **Integration role:** Interface consumed by decoders needing IDCT + pixel combine primitives.
- **Risks:** Callers must honor alignment and permutation contract.
- **Study notes:** Permutation comments explain how zigzag/dequant/IDCT ordering is co-designed.

## `sources/multimedia/ffmpeg/libavcodec/iff.c`
- **Purpose:** Large multi-format IFF bitmap/animation decoder (ACBM/ANIM/DEEP/ILBM/PBM/RGB8/RGBN), including many plane and delta compression schemes.
- **Important symbols/config:** `IffContext` state (`planebuf`, HAM/mask palettes, ANIM frame buffers), palette/header parsing (`extract_header`, `cmap_read_palette`), decode primitives (`decodeplane8/32`, `decode_byterun*`, many `decode_delta_*`), main `decode_frame()` compression switch.
- **Dependencies:** `bytestream` APIs, image utils, FFmpeg frame buffer/pixdesc, codec tag dispatch.
- **Integration role:** Handles broad historical Amiga/IFF family variants with both intra and delta-frame ANIM paths.
- **Risks:** Very high complexity and many format branches; partial support with `AVERROR_PATCHWELCOME`; heavy bounds-sensitive pointer math; masking/HAM edge cases.
- **Study notes:** Best read by codec-tag then compression-mode matrix; ANIM paths maintain persistent `video[0]/video[1]` state and palette evolution.

## `sources/multimedia/ffmpeg/libavcodec/ilbcdata.h`
- **Purpose:** Static tables/constants for iLBC decoder (LSF codebooks, gains, PLC tuning, cosine tables).
- **Important symbols/config:** `lsf_codebook`, `ilbc_gain` tables, PLC-related `kPlc*`, synthesis chirp table, trigonometric lookup tables.
- **Dependencies:** Included by `ilbcdec.c`.
- **Integration role:** Encapsulates codec normative/derived constants separate from algorithmic code.
- **Risks:** Large table integrity is critical; accidental edits silently degrade decode quality.
- **Study notes:** Origin attributed to WebRTC; compare with upstream WebRTC iLBC for validation.

## `sources/multimedia/ffmpeg/libavcodec/ilbcdec.c`
- **Purpose:** Full fixed-point iLBC decoder with packet unpacking, LSF/LPC reconstruction, residual codebook synthesis, PLC, and output high-pass filtering.
- **Important symbols/config:** `ILBCContext/ILBCFrame`, `unpack_frame()`, `lsf_*` pipeline, `decode_residual()`, PLC core `do_plc()`, synthesis `filter_arfq12()`, output `hp_output()`, mode init from `block_align` (20ms/30ms).
- **Dependencies:** `get_bits`, `ilbcdata.h`, FFmpeg frame/buffer APIs, mono 8kHz s16 output setup.
- **Integration role:** Voice codec decoder with built-in concealment when frame invalid/lost.
- **Risks:** Fixed-point overflow/scale handling is delicate; many magic constants and duplicated macro defines increase maintenance risk; enhancer path marked TODO.
- **Study notes:** Understand control flow as: unpack -> decode parameters/residual -> PLC merge -> synthesis -> HP filter.

## `sources/multimedia/ffmpeg/libavcodec/imc.c`
- **Purpose:** Decoder for IMC/IAC MDCT-based audio (mono/stereo for IAC), including Huffman level coding, bit allocation, inverse quantization, MDCT overlap-add.
- **Important symbols/config:** `IMCContext/IMCChannel`, static VLC init (`imc_init_static`), bark/weight table generation for IAC, block decode pipeline (`imc_decode_block`), bit allocation/refinement/skip flags, `inverse_quant_coeff`, MDCT via `av_tx`, stereo butterflies.
- **Dependencies:** `imcdata.h` tables, `AVFloatDSP`, `BswapDSP`, `get_bits`, `av_tx`, sine window.
- **Integration role:** Specialized legacy audio decoder with per-channel 64-byte coded blocks -> 256 float samples.
- **Risks:** Complex allocation heuristics and legacy assumptions; many floating-point heuristics can fail on malformed data; some comments indicate incomplete/unknown original logic.
- **Study notes:** Main failure points are header/format code parsing, bit allocation consistency, and inverse quantization bounds.

## `sources/multimedia/ffmpeg/libavcodec/imcdata.h`
- **Purpose:** IMC/IAC static data tables for band layout, psychoacoustic weights, quantizers, Huffman trees, and exponent helpers.
- **Important symbols/config:** `band_tab`, `cyclTab/cyclTab2`, `imc_weights*`, `imc_quantizer*`, `xTab`, `imc_exp_tab`, Huffman lens/symbols/select maps.
- **Dependencies:** Used by `imc.c`.
- **Integration role:** Codec constants backing Huffman decode and quantization/bit-allocation behavior.
- **Risks:** Table corruption yields hard-to-debug artifacts; tightly coupled with decoder assumptions.
- **Study notes:** Pair with `imc_decode_block` to map each table to decode stage.

## `sources/multimedia/ffmpeg/libavcodec/imgconvert.c`
- **Purpose:** Thin compatibility helper to choose best destination pixel format from a list.
- **Important symbols/config:** `avcodec_find_best_pix_fmt_of_list()` loops `pix_fmt_list` and calls `av_find_best_pix_fmt_of_2`.
- **Dependencies:** `libavutil/pixdesc/pixfmt`.
- **Integration role:** Legacy convenience API wrapper in avcodec layer.
- **Risks:** Minimal; only subtlety is cumulative `loss` handling across candidate iteration.
- **Study notes:** Modern callers often use libavutil-side APIs directly; this remains a bridge function.

