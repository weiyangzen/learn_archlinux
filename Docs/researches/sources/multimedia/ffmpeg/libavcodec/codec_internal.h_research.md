# Research: sources/multimedia/ffmpeg/libavcodec/codec_internal.h

Source group: `group-023318-d9791c73e82c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/cljrdec.c`
- **Purpose:** Decoder for Cirrus Logic AccuPak (`AV_CODEC_ID_CLJR`) into planar `YUV411P`.
- **Important symbols/config:** `decode_frame()`, `decode_init()`, `ff_cljr_decoder`; fixed unpacking of 4 luma samples (5-bit each) + Cb/Cr (6-bit each), scaled to 8-bit.
- **Dependencies:** `get_bits.h` bitreader, `ff_get_buffer()` frame allocation, `FF_CODEC_DECODE_CB`.
- **Integration role:** Native intra-frame decoder registered as `"cljr"` with `AV_CODEC_CAP_DR1`.
- **Risks:** Assumes sane dimensions and enough input; width loop steps by 4 without explicit tail handling, so odd widths rely on container/encoder correctness.
- **Study notes:** Compare quantization scaling with encoder (`cljrenc.c`) to understand round-trip error characteristics.

## `sources/multimedia/ffmpeg/libavcodec/cljrenc.c`
- **Purpose:** Encoder for Cirrus Logic AccuPak from `YUV411P`.
- **Important symbols/config:** `CLJRContext` (`dither_type`), `encode_frame()`, `options[]`, `ff_cljr_encoder`; supports dither modes 0 fixed, 1 LCG pseudo-random, 2 ordered 2x2.
- **Dependencies:** `put_bits.h`, `ff_get_encode_buffer()`, AVOptions/`AVClass`, `CODEC_PIXFMTS(AV_PIX_FMT_YUV411P)`.
- **Integration role:** Pairs with decoder; emits packed 4-pixel groups and sets MPEG color range capability metadata.
- **Risks:** Width not divisible by 4 is treated as experimental unless `-strict -1`; last partial group pads luma only, so decoder compatibility varies by implementation.
- **Study notes:** Quantization constants (`249`, `253`) and dithering shifts are key to visual quality and should be validated against spec samples.

## `sources/multimedia/ffmpeg/libavcodec/cllc.c`
- **Purpose:** Decoder for Canopus Lossless Codec (`CLLC`) across YUV422P, RGB24, and ARGB coding types.
- **Important symbols/config:** `CLLCContext`, `read_code_table()`, per-format line restore functions, `cllc_decode_frame()`, `ff_cllc_decoder`; dynamic VLC table construction and predictive reconstruction.
- **Dependencies:** `get_bits.h`/VLC infra, `bswapdsp` (`bswap16_buf`), `canopus.h` (`ff_canopus_parse_info_tag`), frame threading (`ff_thread_get_buffer`).
- **Integration role:** Handles optional `INFO` tag parsing, endian-swapped bitstream preparation, then dispatch by `coding_type` (0..3).
- **Risks:** Unsupported “blocked YUV” path returns `AVERROR_PATCHWELCOME`; malformed VLC tables or offsets can fail decode; correctness depends on 16-bit word-swapped bitstream assumption.
- **Study notes:** Read with `canopus.h` and VLC internals to understand entropy table format and predictive state carry-over (`top_left` behavior).

## `sources/multimedia/ffmpeg/libavcodec/cngdec.c`
- **Purpose:** RFC 3389 comfort-noise decoder/generator for narrowband mono output.
- **Important symbols/config:** `CNGContext`, `cng_decode_init/frame/flush/close`, `make_lpc_coefs()`; fixed `sample_rate=8000`, `frame_size=640`, `order=12`.
- **Dependencies:** CELP synthesis filter (`ff_celp_lp_synthesis_filterf`), random generator `AVLFG`, math (`exp10`, `sqrt`), FFmpeg buffer API.
- **Integration role:** Converts SID-like parameters (energy + reflection coeffs) into synthetic PCM16 noise, smoothing toward target parameters over time.
- **Risks:** No explicit stability clamp on reflection coefficients before LPC conversion; extreme packet values could stress numerical stability.
- **Study notes:** Energy constant `1081109975` appears in both encoder/decoder; track its derivation for amplitude consistency.

## `sources/multimedia/ffmpeg/libavcodec/cngenc.c`
- **Purpose:** RFC 3389 comfort-noise encoder that emits SID parameters from mono PCM16 frames.
- **Important symbols/config:** `CNGContext` with `LPCContext`, `order=10`, `frame_size=640`, `cng_encode_frame()`; outputs 1-byte `qdbov` + `order` reflection bytes.
- **Dependencies:** LPC module (`ff_lpc_init`, `ff_lpc_calc_ref_coefs`), encode buffer API, math (`log10`, `floor`), sample format/channel layout constraints.
- **Integration role:** Produces compact comfort-noise descriptors for packet loss/silence substitution pipelines.
- **Risks:** Encoder order (10) differs from decoder default order (12); interoperability depends on decoder using packet length bounds correctly (it does via `FFMIN`).
- **Study notes:** Quantization mapping `ref*127+127` and `qdbov` clipping (`7-bit`) define wire compatibility.

## `sources/multimedia/ffmpeg/libavcodec/codec.h`
- **Purpose:** Public core codec API definitions (`AVCodec`, capabilities, discovery, HW config APIs).
- **Important symbols/config:** `AV_CODEC_CAP_*` flags, `AVCodec`, `AVProfile`, `AVCodecHWConfig`, lookup/iterate functions.
- **Dependencies:** `libavutil` base types and `codec_id.h`.
- **Integration role:** Contract between codec implementations and libavcodec users; informs feature negotiation and runtime behavior.
- **Risks:** Several fields are deprecated in favor of `avcodec_get_supported_config()`, so mixed old/new usage can cause maintenance drift.
- **Study notes:** Distinguish public capability flags here vs internal flags in `codec_internal.h`.

## `sources/multimedia/ffmpeg/libavcodec/codec2utils.h`
- **Purpose:** Shared helpers/macros for codec2 mode options and extradata encoding.
- **Important symbols/config:** `CODEC2_MODE_MAX` (8), `CODEC2_AVOPTIONS(...)` macro set, `CODEC2_EXTRADATA_SIZE`, `codec2_make_extradata()`, `codec2_mode_from_extradata()`.
- **Dependencies:** AVOptions consumers in codec2 encoder/demuxer, external `libcodec2` mode numbering.
- **Integration role:** Keeps CLI option mapping and stream extradata layout consistent across modules.
- **Risks:** Hardcoded mode ceiling can lag newer libcodec2 modes by design; intentional compatibility guard.
- **Study notes:** Comments document ABI/version assumptions (codec2 v0.8-era); verify if downstream code checks library-supported modes at runtime.

## `sources/multimedia/ffmpeg/libavcodec/codec_desc.c`
- **Purpose:** Static registry of `AVCodecDescriptor` metadata and descriptor lookup helpers.
- **Important symbols/config:** `codec_descriptors[]`, `descriptor_compare()`, `avcodec_descriptor_get/next/get_by_name()`, `avcodec_get_type()`.
- **Dependencies:** `codec_id.h`, `codec_desc.h`, profile tables (`profiles.h`), `bsearch`.
- **Integration role:** Central metadata source (name, long name, type, props, MIME, profiles) used by APIs/tools independent of specific encoder/decoder implementations.
- **Risks:** `avcodec_descriptor_get()` relies on array sorted by `AVCodecID`; ordering mistakes break binary search correctness.
- **Study notes:** This excerpt is partial but shows CLJR/CLLC/COMFORT_NOISE descriptors matching codec IDs and properties.

## `sources/multimedia/ffmpeg/libavcodec/codec_desc.h`
- **Purpose:** Public descriptor API and property flag definitions.
- **Important symbols/config:** `AVCodecDescriptor` fields, `AV_CODEC_PROP_*` flags, descriptor iteration/getter prototypes.
- **Dependencies:** `codec_id.h`, `libavutil` media-type definitions.
- **Integration role:** Public introspection layer distinct from concrete `AVCodec` implementations.
- **Risks:** Confusion between descriptor properties (`AV_CODEC_PROP_*`) and runtime codec capabilities (`AV_CODEC_CAP_*`) can lead to wrong feature checks.
- **Study notes:** Use descriptors for format semantics, not for per-implementation threading/buffer capabilities.

## `sources/multimedia/ffmpeg/libavcodec/codec_id.h`
- **Purpose:** ABI-stable master enum of codec IDs and related utility declarations.
- **Important symbols/config:** `enum AVCodecID` with grouped numeric ranges (`video`, `audio`, `subtitle`, `data`, fake/passthrough IDs), aliases (`H265`, `H266`), lookup prototypes.
- **Dependencies:** Shared across libavcodec/libavformat and descriptor tables.
- **Integration role:** Canonical identity key linking bitstream type, codec descriptors, mux/demux, and encoder/decoder registration.
- **Risks:** Reordering/changing existing values is ABI-breaking; comments explicitly require append-near-related strategy.
- **Study notes:** New IDs require synchronized updates in descriptor table and versioning.

## `sources/multimedia/ffmpeg/libavcodec/codec_internal.h`
- **Purpose:** Internal codec struct/API used by libavcodec implementations (`FFCodec`) beyond public `AVCodec`.
- **Important symbols/config:** `FFCodec` fields (`caps_internal`, callback union, threading hooks), internal caps (`FF_CODEC_CAP_*`), callback wiring macros (`FF_CODEC_DECODE_CB`, `FF_CODEC_ENCODE_CB`), config helper macros (`CODEC_PIXFMTS`, etc.).
- **Dependencies:** `avcodec.h`, public `codec.h`, build config, threading compile-time flags.
- **Integration role:** Bridges implementation internals to public API while preserving ABI; all concrete codecs (including CLJR/CNG/CLLC) register via this structure.
- **Risks:** Mis-set `cb_type`/union member or capability bits can cause subtle runtime dispatch/threading bugs.
- **Study notes:** Essential file for understanding how codec modules are declared and how deprecated public fields are still populated via macros.

## `sources/multimedia/ffmpeg/libavcodec/codec_par.c`
- **Purpose:** Allocation/reset/copy/conversion logic for `AVCodecParameters`.
- **Important symbols/config:** `codec_parameters_reset()`, `avcodec_parameters_alloc/free/copy`, `avcodec_parameters_from_context()`, `avcodec_parameters_to_context()`, side-data deep copy helper.
- **Dependencies:** `libavutil/mem`, channel layout API, packet side-data API.
- **Integration role:** Core bridge between container-level stream params (`AVStream->codecpar`) and codec runtime contexts.
- **Risks:** Many deep-copy paths; partial allocation failure can propagate errors and must be handled by callers. Audio mapping sets both `codec->delay` and `codec->initial_padding` from `par->initial_padding`, which is intentional but easy to misinterpret.
- **Study notes:** Reset initializes many enums to explicit `*_UNSPECIFIED`; this is important for deterministic default behavior.

## `sources/multimedia/ffmpeg/libavcodec/codec_par.h`
- **Purpose:** Public definition of `AVCodecParameters` and related APIs.
- **Important symbols/config:** `AVCodecParameters` fields for codec ID/type, extradata, side data, video/audio/subtitle attributes, padding/preroll, alpha mode; alloc/copy/free declarations.
- **Dependencies:** `codec_id.h`, `packet.h`, `libavutil` channel/pixel/rational types.
- **Integration role:** Stable container-facing schema for stream metadata exchange and codec initialization.
- **Risks:** `extradata` ownership/padding rules are strict (`AV_INPUT_BUFFER_PADDING_SIZE` zeroed); misuse often causes decoder init faults.
- **Study notes:** Distinguish codecpar timing/format hints from packet timestamps; codecpar is structural metadata, not per-frame state.

