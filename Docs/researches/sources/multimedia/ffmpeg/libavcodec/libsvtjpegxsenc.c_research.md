# Research: sources/multimedia/ffmpeg/libavcodec/libsvtjpegxsenc.c

Source group: `group-023350-957d9f7f5102`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/libopusenc.c`
- **Purpose**: FFmpeg audio encoder wrapper for libopus (multistream Opus), including header (`OpusHead`) construction, channel mapping validation/reordering, and packet timestamp/padding bookkeeping.
- **Important symbols/config**: `LibopusEncContext`, `LibopusEncOpts`; `libopus_encode_init/encode/close`; mapping tables (`opus_vorbis_channel_map`, `libavcodec_libopus_channel_map`); AVOptions: `application`, `frame_duration`, `vbr`, `packet_loss`, `fec`, `mapping_family`, `dtx`, optional `apply_phase_inv`.
- **Dependencies**: libopus (`opus_multistream_*`, ctl macros), FFmpeg `AudioFrameQueue`, Vorbis channel layout helpers (`ff_vorbis_ch_layouts`, offsets), `bytestream` for extradata serialization.
- **Integration role**: Bridges FFmpeg audio frames (`S16`/`FLT`) into libopus, normalizes layout constraints by mapping family, emits compliant extradata + per-packet skip-samples side data.
- **Risks**: Channel layout strictness can reject user layouts; unusual frame durations/cutoff rejected; bitrate bounds enforced; mapping-family `-1` dual-path behavior can surprise users; discard-padding overflow check is subtle.
- **Study notes**: Compare mapping family `-1` vs `1` behavior (surround masking tradeoff), and trace `ff_af_queue_remove` + `AV_PKT_DATA_SKIP_SAMPLES` for end padding correctness.

## `sources/multimedia/ffmpeg/libavcodec/librav1e.c`
- **Purpose**: FFmpeg video encoder wrapper for rav1e (AV1), with support for 1-pass/2-pass, opaque propagation, and optional reconstructed-frame extraction.
- **Important symbols/config**: `librav1eContext`, `FrameData`; init/close/receive functions; options `qp`, `speed`, `tiles`, `tile-rows`, `tile-columns`, `rav1e-params`.
- **Dependencies**: rav1e C API (`rav1e_config_*`, `rav1e_send_frame`, `rav1e_receive_packet`, twopass APIs), FFmpeg encode APIs (`ff_encode_get_frame`, `ff_get_encode_buffer`).
- **Integration role**: Translates FFmpeg codec context + frame planes into rav1e config/input, returns encoded packets with proper pts/duration/key flags and optional recon frame.
- **Risks**: Two-pass stats flow is stateful/base64-dependent; `RA_ENCODER_STATUS_ENOUGH_DATA` path stores `RaFrame` for retry and can be mishandled if modified; color-description failure behavior depends on `AV_EF_EXPLODE`.
- **Study notes**: Follow `retry:` path in receive loop; inspect how `frame_opaque` ownership is transferred and freed to avoid lifetime bugs.

## `sources/multimedia/ffmpeg/libavcodec/librsvgdec.c`
- **Purpose**: SVG rasterizer decoder using librsvg + cairo, outputting RGB32 video frames.
- **Important symbols/config**: `LibRSVGContext`; `librsvg_decode_frame`; options `width`, `height`, `keep_ar`; version-gated librsvg API paths (>=2.52 vs older).
- **Dependencies**: librsvg (`rsvg_handle_*`), cairo (`cairo_image_surface_create_for_data`, rendering ops), GLib error handling.
- **Integration role**: Converts one SVG packet into one raster frame with optional user dimension override and aspect-ratio preservation.
- **Risks**: Version-conditional behavior may diverge; malformed SVG or missing intrinsic size falls back to defaults; output always `AV_PIX_FMT_RGB32` (ARGB cairo surface assumptions).
- **Study notes**: Check scaling math and default size fallback paths; confirm alpha/operator semantics (`CAIRO_OPERATOR_CLEAR`) for transparent backgrounds.

## `sources/multimedia/ffmpeg/libavcodec/libshine.c`
- **Purpose**: MP3 encoder wrapper for libshine (fixed-point, low-complexity use case).
- **Important symbols/config**: `SHINEContext`; `libshine_encode_init/frame/close`; internal byte buffer + `AudioFrameQueue`.
- **Dependencies**: libshine (`shine_initialise`, `shine_encode_buffer`, `shine_flush`), MPEG audio header parser (`avpriv_mpegaudio_decode_header`) for frame slicing.
- **Integration role**: Accumulates libshine output bytes, parses MP3 frame boundaries, emits complete FFmpeg packets with PTS/duration via audio frame queue.
- **Risks**: Fixed `BUFFER_SIZE` overflow guarded but still hard limit; error returns sometimes raw `-1`; assumes header parse success for buffered data cadence.
- **Study notes**: Review buffer compaction (`memmove`) and latency/flush behavior, especially near EOS.

## `sources/multimedia/ffmpeg/libavcodec/libspeexdec.c`
- **Purpose**: Speex decoder wrapper using libspeex bitstream and decoder state.
- **Important symbols/config**: `LibSpeexContext`; init/decode/close/flush; special handling for `SPXN` tagged streams and optional Speex header extradata.
- **Dependencies**: libspeex core/stereo/callback APIs; FFmpeg channel layout reset and frame allocation.
- **Integration role**: Decodes packets into `S16` PCM, manages internal Speex bit reservoir across packet boundaries, applies stereo in-band requests if needed.
- **Risks**: Multiple init paths (`codec_tag`, extradata header, sample-rate fallback) can mask bad inputs; packet-size heuristics for `SPXN` are legacy-specific.
- **Study notes**: Inspect reset condition (`speex_bits_remaining` / 5-bit terminator) to understand when incoming packet data is consumed vs ignored.

## `sources/multimedia/ffmpeg/libavcodec/libspeexenc.c`
- **Purpose**: Speex audio encoder wrapper with CBR/VBR/ABR, VAD/DTX, multi-frame-per-packet support.
- **Important symbols/config**: `LibSpeexEncContext`; `encode_init/frame/close`; options `abr`, `cbr_quality`, `frames_per_packet`, `vad`, `dtx`.
- **Dependencies**: libspeex encoder/header/bitwriter APIs; FFmpeg `AudioFrameQueue` for packet timestamps.
- **Integration role**: Builds Speex header extradata, encodes frames into Speex bits, packs configured frame groups into output packets.
- **Risks**: Mode strictly tied to sample rates 8/16/32k; DTX usefulness depends on ABR/VAD/VBR combination; EOS path inserts terminator codes for incomplete final packet.
- **Study notes**: Validate bitrate/quality precedence and `AV_CODEC_FLAG_QSCALE` behavior; review packetization impact on latency and overhead.

## `sources/multimedia/ffmpeg/libavcodec/libsvtav1.c`
- **Purpose**: Full-featured SVT-AV1 encoder integration (rate control modes, profiles/levels, HDR metadata, Dolby Vision RPU, 2-pass stats).
- **Important symbols/config**: `SvtContext`; `config_enc_params`, `eb_enc_init`, `eb_send_frame`, `eb_receive_packet`; options `preset`, `crf`, `qp`, `svtav1-params`, `dolbyvision`.
- **Dependencies**: SVT-AV1 API (`svt_av1_enc_*`), FFmpeg DOVI helpers (`ff_dovi_configure`, `ff_dovi_rpu_generate`), CPB side data, base64 stats encode/decode.
- **Integration role**: Maps FFmpeg codec fields/options/side-data into SVT config and per-frame metadata, sends frames, receives access units, and exports optional pass stats.
- **Risks**: Heavy version-conditional logic (`SVT_AV1_CHECK_VERSION`) affects behavior; two-pass stats validity critical; profile forcing for 4:2:2/4:4:4/deep bit-depth may override user expectation.
- **Study notes**: Trace rc mode precedence (`bitrate` vs `crf` vs `qp`), EOS handling (`EOS_SENT/RECEIVED`), and dynamic output buffer pool sizing logic.

## `sources/multimedia/ffmpeg/libavcodec/libsvtjpegxsdec.c`
- **Purpose**: JPEG XS decoder wrapper for SVT-JPEG-XS.
- **Important symbols/config**: `SvtJpegXsDecodeContext`; `set_pix_fmt`; `svt_jpegxs_dec_decode/init/free`; `lowres` controls proxy mode.
- **Dependencies**: SVT JPEG XS decoder API (`*_get_single_frame_size_with_proxy`, `*_init`, `*_send_frame`, `*_get_frame`), FFmpeg threading/dimension/pixfmt helpers.
- **Integration role**: Validates packet as single-frame JPEG XS, initializes/reinitializes decoder on format changes, decodes directly into FFmpeg frame buffers.
- **Risks**: Strict one-packet/one-frame expectation rejects coalesced packets; reinit path on dimension/pixfmt changes needs careful state handling; blocking API usage can affect latency.
- **Study notes**: Check proxy-mode and stride-in-pixels handling for >8-bit paths.

## `sources/multimedia/ffmpeg/libavcodec/libsvtjpegxsenc.c`
- **Purpose**: JPEG XS encoder wrapper for SVT-JPEG-XS.
- **Important symbols/config**: `SvtJpegXsEncodeContext`; `svt_jpegxs_enc_init/encode/free`; options `decomp_v`, `decomp_h`, `quantization`, `coding-signs`, `coding-sigf`, `coding-vpred`.
- **Dependencies**: SVT JPEG XS encoder API (`load_default_parameters`, `encoder_init`, send/get packet), FFmpeg pixel format descriptors and encode buffer APIs.
- **Integration role**: Maps FFmpeg pixfmt/bitrate/framerate into JPEG XS bpp-driven config and emits one packet per frame.
- **Risks**: Requires valid framerate; bitrate default heuristic may be unsuitable for some content; output packet buffer pre-sized from bpp estimate could be tight if assumptions drift.
- **Study notes**: Understand bpp numerator/denominator derivation and how `slices` maps to `slice_height`.

## `sources/multimedia/ffmpeg/libavcodec/libtheoraenc.c`
- **Purpose**: Theora video encoder wrapper with optional 2-pass statistics and configurable speed level.
- **Important symbols/config**: `TheoraContext`; header assembly helper `concatenate_packet`; `get_stats`/`submit_stats`; options: `speed_level`.
- **Dependencies**: libtheora (`th_encode_*`, `th_encode_ctl`), ogg packet structures, FFmpeg base64 and encode buffer helpers.
- **Integration role**: Configures Theora params from AVCodecContext, serializes Theora headers into extradata, encodes frames and maps keyframe detection to packet flags.
- **Risks**: 2-pass support depends on libtheora feature macros; keyframe detection via `granulepos & keyframe_mask` is implementation-sensitive; cleanup path resets extradata size.
- **Study notes**: Inspect extradata concatenation format (16-bit length-prefixed packets) and pass1/pass2 stats lifecycle.

## `sources/multimedia/ffmpeg/libavcodec/libtwolame.c`
- **Purpose**: MP2 encoder wrapper using libtwolame.
- **Important symbols/config**: `TWOLAMEContext`; init/frame/close; options `mode`, `psymodel`, `energy_levels`, `error_protection`, `copyright`, `original`, `verbosity`.
- **Dependencies**: libtwolame encode APIs for multiple sample formats, FFmpeg packet/timestamp helpers.
- **Integration role**: Initializes twolame from FFmpeg settings, handles CBR/VBR setup, encodes audio frames and flush packets while maintaining continuous pts.
- **Risks**: VBR warning indicates weak MP2 VBR semantics; pts adjustment by `initial_padding` and flushed packet sequencing (`next_pts`) can be easy to break in refactors.
- **Study notes**: Verify default bitrate heuristic by mode/channel/sample-rate and sample-format-specific encode path parity.

## `sources/multimedia/ffmpeg/libavcodec/libuavs3d.c`
- **Purpose**: AVS3 decoder wrapper using uavs3d.
- **Important symbols/config**: `uavs3d_context`; start-code scanner `uavs3d_find_next_start_code`; output callback `uavs3d_output_callback`; sequence header handler `libuavs3d_on_seq_header`.
- **Dependencies**: uavs3d API (`create/decode/flush/reset/delete`, image copy/convert), FFmpeg AVS3 tables (`ff_avs3_*`) and decode buffer management.
- **Integration role**: Parses Annex-B-like start codes, feeds NAL segments to uavs3d, updates codec params from sequence headers, copies decoded image into FFmpeg frame.
- **Risks**: Start-code splitting is manual and sensitive; extradata parsing has custom branch for configVersion format; logs invalid color metadata but may continue.
- **Study notes**: Follow `got_seqhdr` gating and flush behavior when empty packets arrive; inspect callback safety (uses `av_log(NULL, ...)`).

## `sources/multimedia/ffmpeg/libavcodec/libvo-amrwbenc.c`
- **Purpose**: AMR-WB encoder wrapper around VisualOn `vo-amrwbenc`.
- **Important symbols/config**: `AMRWBContext`; bitrate-mode mapper `get_wb_bitrate_mode`; option `dtx`.
- **Dependencies**: VisualOn AMR-WB API (`E_IF_init/encode/exit`), FFmpeg packet and timestamp helpers.
- **Integration role**: Enforces AMR-WB constraints (mono, nominally 16 kHz), maps bitrate to codec mode, encodes fixed 20 ms frames (`frame_size=320`).
- **Risks**: Bitrate mapping is nearest-match with warning (silent mode changes possible); strict sample-rate behavior depends on compliance level; small fixed max packet size.
- **Study notes**: Check runtime bitrate-change handling (`last_bitrate`) and initial padding/PTS offset handling.

## `sources/multimedia/ffmpeg/libavcodec/libvorbisdec.c`
- **Purpose**: Vorbis decoder wrapper using libvorbis, with support for alternate extradata header layouts.
- **Important symbols/config**: `OggVorbisDecContext`; init parses 3 Vorbis headers, decode pulls PCM via `vorbis_synthesis_pcmout`.
- **Dependencies**: libvorbis decoder APIs; FFmpeg bytestream/extradata parsing and buffer allocation.
- **Integration role**: Converts Vorbis packets to planar float audio (`AV_SAMPLE_FMT_FLTP`) and updates stream parameters from parsed headers.
- **Risks**: Manual extradata parsing has multiple boundary checks but still fragile; decode preallocates large sample buffer (`8192*4`) each call; no explicit flush decode path.
- **Study notes**: Compare the two accepted extradata formats (`0,30...` vs Xiph lacing format starting with `2`).

## `sources/multimedia/ffmpeg/libavcodec/libvorbisenc.c`
- **Purpose**: Vorbis encoder wrapper with VBR/managed bitrate modes, Vorbis header generation, and timestamp/duration reconciliation.
- **Important symbols/config**: `LibvorbisEncContext`; setup helpers (`libvorbis_setup`, `libvorbis_get_priming_samples`); `pkt_fifo`; option `iblock`.
- **Dependencies**: libvorbis encode APIs, FFmpeg `AudioFrameQueue`, Vorbis parser (`av_vorbis_parse_frame`) for duration/priming handling, FIFO utilities.
- **Integration role**: Configures libvorbis from AVCodecContext + options, builds Xiph-laced extradata, buffers emitted ogg packets, outputs aligned AVPackets with skip-samples side data when needed.
- **Risks**: FIFO fixed size (`BUFFER_SIZE`) can overflow under extreme packetization; complex channel-layout validation/warnings for >2ch; duration depends on parser success.
- **Study notes**: Important to study channel reorder table (`vorbis_encoding_channel_layout_offsets`) and how granulepos/AFQ combine for accurate pts.

## `sources/multimedia/ffmpeg/libavcodec/libvpx.h`
- **Purpose**: Tiny shared header for libvpx wrappers.
- **Important symbols/config**: `MAX_VPX_THREADS 64`.
- **Dependencies**: None beyond compile inclusion.
- **Integration role**: Centralizes thread cap used by libvpx decoder (and likely encoder wrappers elsewhere).
- **Risks**: Hard cap may lag modern systems/library behavior.
- **Study notes**: Cross-check all libvpx wrappers for consistent use of this cap.

## `sources/multimedia/ffmpeg/libavcodec/libvpxdec.c`
- **Purpose**: VP8/VP9 decoder wrappers using libvpx, including optional alpha-plane decode path and external frame-buffer integration.
- **Important symbols/config**: `VPxContext`; pool callbacks `get_frame_buffer/release_frame_buffer`; `set_pix_fmt`; `vpx_decode`; codec entries for VP8 (`libvpx`) and VP9 (`libvpx-vp9`).
- **Dependencies**: libvpx decode APIs (`vpx_codec_decode/get_frame`), FFmpeg side-data (`AV_PKT_DATA_MATROSKA_BLOCKADDITIONAL`) for VP9 alpha, buffer pool + image copy helpers.
- **Integration role**: Decodes primary frame and optional alpha bitstream, maps libvpx image formats/depth/range/colorspace to FFmpeg pixel formats/profiles, outputs frames with either zero-copy refs or copied buffers.
- **Risks**: Alpha stream must match dimensions/bit depth; many pixfmt branches gated by libvpx build/features; dynamic resolution changes handled midstream and may affect downstream filters/muxers.
- **Study notes**: Trace external-frame-buffer path versus copy path; review side-data protocol for alpha (`additional_id == 1`).

