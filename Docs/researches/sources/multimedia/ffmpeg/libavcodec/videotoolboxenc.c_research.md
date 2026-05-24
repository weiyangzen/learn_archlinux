# Research: sources/multimedia/ffmpeg/libavcodec/videotoolboxenc.c

Source group: `group-023393-902c5b94110a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/videotoolboxenc.c`
- Purpose: FFmpeg VideoToolbox encoder backend for H.264/HEVC/ProRes on Apple platforms, including session setup, frame submission, async output handling, Annex B conversion, and codec registration.
- Important symbols/configuration: `VTEncContext`, `BufNode` queue, dynamic `compat_keys` via `dlsym`, profile/level mappers (`get_vt_h264_profile_level`, `get_vt_hevc_profile_level`), options (`allow_sw`, `require_sw`, `constant_bit_rate`, `spatial_aq`, `max_ref_frames`, `a53cc`, etc.), pixel-format tables per codec.
- Dependencies: Apple frameworks (`VideoToolbox`, `CoreMedia`, `CoreVideo`, CoreFoundation), FFmpeg internals (`encode.h`, `hwcontext_videotoolbox.h`, `h264_sei.h`, `atsc_a53.h`), pthread sync.
- Integration role: Main bridge between FFmpeg `AVCodecContext` and VTCompressionSession; maps FFmpeg settings to VT properties, supports both hardware frames (`AV_PIX_FMT_VIDEOTOOLBOX`) and software frames, inserts/merges A53 SEI, and emits codec-specific extradata/global headers.
- Risks: Complex async queue/state transitions (`flushing`, `async_error`, frame counters) can be fragile; many platform/property feature gates may silently degrade behavior; bitstream rewriting paths (length-code to Annex B + SEI insertion) are high-risk for boundary bugs; device/session invalidation restart logic is platform-specific.
- Study notes: Trace lifecycle in order: `vtenc_init` → `vtenc_configure_encoder` → `vtenc_send_frame`/callback queue → `vtenc_cm_to_avpacket` → `vtenc_close`; verify option-to-property mapping and per-codec profile constraints first when debugging quality/compatibility issues.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vima.c`
- Purpose: Decoder for LucasArts ADPCM VIMA audio.
- Important symbols/configuration: global `predict_table` (built once via `ff_thread_once`), `size_table` + `step_index_tables`, `decode_frame` dual path (`IMA4` tag path vs VIMA bit-coded path), dynamic mono/stereo inference from header hint.
- Dependencies: FFmpeg bitreader (`get_bits`), ADPCM helpers (`ff_adpcm_step_table`, `ff_adpcm_ima_qt_expand_nibble`), channel layout utilities.
- Integration role: Converts packet payload into `AV_SAMPLE_FMT_S16` PCM frame and publishes channel config (`AV_CODEC_CAP_CHANNEL_CONF`).
- Risks: Heavy trust in packet-contained metadata (sample count, channel hint); malformed bitstreams can trigger invalid-data exits; uncommon branch differences between IMA4 and VIMA paths may hide edge bugs.
- Study notes: Validate header parse assumptions first (`samples`, channel hint, predictor init), then inspect step-index evolution and run through known-good samples for each branch.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vlc.c`
- Purpose: Core FFmpeg utility to build variable-length-code decode tables (single and multi-symbol forms) used by many codecs.
- Important symbols/configuration: `VLC`, `VLCElem`, `VLCcode`, `alloc_table`, recursive `build_table`, initializers `ff_vlc_init_sparse` / `ff_vlc_init_from_lengths`, multi-table generation (`ff_vlc_init_multi_from_lengths`, `vlc_multi_gen`), flags (`VLC_INIT_*`).
- Dependencies: `vlc.h`, libavutil memory/assert/log/qsort/reverse helpers.
- Integration role: Infrastructure layer used by codec decoders/encoders that consume Huffman/VLC bitstreams via `get_vlc2`/multi variants.
- Risks: Invalid or non-canonical code specs produce hard failures; static-table mode can `abort()` if caller under-allocates; recursive subtable build is sensitive to ordering/contiguity assumptions.
- Study notes: For troubleshooting, inspect generated `VLCcode` ordering and `flags` (`INPUT_LE`/`OUTPUT_LE`) first; many downstream decode bugs are actually table-construction mismatches.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vlc.h`
- Purpose: Public/internal interface for VLC table structures, flags, and initialization helpers/macros.
- Important symbols/configuration: `VLCElem`, `VLC`, `VLC_MULTI_ELEM`, `VLC_MULTI`, `VLCInitState`, init/free APIs, static-init wrapper macros, `VLC_INIT_*` flags.
- Dependencies: used with bitreader consumers (`get_vlc2`, RL VLC helpers) and implemented by `vlc.c`.
- Integration role: Contract between codecs and generic VLC builder code; standardizes memory model for dynamic vs static tables.
- Risks: Misconfigured wraps/sizes/flags or undersized static arrays cause invalid tables or assertions; macro-heavy usage can hide errors at call sites.
- Study notes: Keep `INPUT_LE` vs `OUTPUT_LE` semantics clear; review `VLC_INIT_STATIC_OVERLONG` behavior when chaining multiple tables in shared buffers.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vmdaudio.c`
- Purpose: Decoder for Sierra VMD audio blocks (supports 8-bit raw-like path and 16-bit DPCM path).
- Important symbols/configuration: `VmdAudioContext` (`out_bps`, `chunk_size`), `vmdaudio_table`, block types (`AUDIO`, `INITIAL`, `SILENCE`), `decode_audio_s16`.
- Dependencies: FFmpeg frame allocation/channel layout, basic byte parsing/intreadwrite helpers.
- Integration role: Consumes VMD packet format with 16-byte per-chunk preheader; outputs PCM (`U8` or `S16`) for demuxed VMD streams.
- Risks: Assumes packet framing correctness; silent/audio chunk accounting can overflow without guards (some guards exist); 8-bit path mostly copies payload and is format-sensitive.
- Study notes: Confirm demuxer supplies expected prepended frame-info records; debug by verifying `block_align`, `bits_per_coded_sample`, and computed `chunk_size`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vmdvideo.c`
- Purpose: Decoder for Sierra VMD video to PAL8 frames with palette updates and interframe region updates.
- Important symbols/configuration: `VmdVideoContext`, `lz_unpack`, `rle_unpack`, `vmd_decode` method switch (`meth`), persistent `prev_frame`, `palette`, optional `unpack_buffer` from extradata header.
- Dependencies: requires VMD file header in `extradata` (`0x330`), FFmpeg bytestream/frame APIs.
- Integration role: Handles VMD frame records + palette deltas; reconstructs full frame by patching regions over previous frame and exposes palette plane.
- Risks: Multiple custom compression modes and region offsets increase invalid-data surface; correctness depends on exact extradata/header semantics from demuxer.
- Study notes: Start from `vmdvideo_decode_init` extradata validation, then trace per-frame rectangle coordinates and method-specific decode paths.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vmixdec.c`
- Purpose: Decoder for `AV_CODEC_ID_VMIX` video into `YUV422P`, using per-slice DC/AC Golomb-coded DCT coefficients plus IDCT reconstruction.
- Important symbols/configuration: `VMIXContext` (`nb_slices`, `lshift`, `factors`, `scan`, `slices`), quant scaling tables (`quality`, `quant`), `decode_dcac`, threaded `decode_slices`.
- Dependencies: Golomb/bitreader, IDCT DSP (`idctdsp`), FFmpeg threading (`execute2`, frame threads/slice threads).
- Integration role: Parses packet header/slice tables, decodes each 16-line slice (parallelizable), reconstructs planes with quantization + inverse transform.
- Risks: Bitstream bounds and slice-size arithmetic are critical; decode thread return values are not aggregated in caller here, so failures in worker path may be harder to surface robustly.
- Study notes: Verify header `offset`/`lshift` logic and slice size tables first; then inspect DC/AC run handling and scan permutation consistency.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vmnc.c`
- Purpose: Decoder for VMware Screen Codec (VMnc), effectively RFB rectangle updates plus cursor compositing.
- Important symbols/configuration: `VmncContext` framebuffer/cursor state, encoding magic enums (`MAGIC_WMV*`), hextile flags (`HT_*`), rectangle painters (`paint_rect`, `paint_raw`), cursor loaders/compositor.
- Dependencies: FFmpeg bytestream/frame APIs, pixel-format selection by input bit depth.
- Integration role: Applies incremental screen update chunks to persistent frame (`c->pic`), handles cursor shape/position updates, outputs complete display frame.
- Risks: Complex stateful cursor restore/overlay logic can desync on malformed streams; many chunk types are partially documented (`unknown`), so compatibility relies on observed behavior; strict bounds checks are essential and present in many spots.
- Study notes: Debug as state machine: restore previous cursor-covered area → process chunks by encoding → save underlying pixels → overlay cursor.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vorbis.c`
- Purpose: Shared Vorbis helper routines for encoder/decoder (math helpers, Huffman code construction, floor1 preparation/rendering).
- Important symbols/configuration: `ff_vorbis_nth_root`, `ff_vorbis_len2vlc` (lengths→codes with validation), `ff_vorbis_ready_floor1_list` (neighbor/sort setup), `ff_vorbis_floor1_render_list` + line renderer using inverse-dB table.
- Dependencies: `vorbis_data.h` lookup tables and FFmpeg common/log/error utilities.
- Integration role: Reused utility layer backing Vorbis setup parsing and floor curve reconstruction.
- Risks: Invalid code lengths or duplicate floor X coordinates correctly hard-fail; line rendering correctness depends on sorted/validated floor points.
- Study notes: For bitstream issues, inspect `ff_vorbis_len2vlc` failures first (over/under-specified trees); for tonal artifacts, inspect floor1 point prep and render segment ordering.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vorbis.h`
- Purpose: Header for shared Vorbis helpers and `vorbis_floor1_entry` structure.
- Important symbols/configuration: exported helpers (`ff_vorbis_len2vlc`, floor1 prep/render, nth-root), `ilog` macro.
- Dependencies: consumed by Vorbis codec modules and implemented in `vorbis.c`.
- Integration role: Small API boundary for Vorbis common logic across encode/decode components.
- Risks: `ilog` macro relies on `av_log2` behavior; callers must ensure valid domains.
- Study notes: Treat as lightweight contract; most behavioral detail lives in `vorbis.c` and `vorbis_data.h`.

