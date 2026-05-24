# Research: sources/multimedia/ffmpeg/libavcodec/aaccoder_twoloop.h

Source group: `group-023297-9468ae0d641f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/.gitignore`
- **Purpose:** Ignores generated libavcodec artifacts (`*_tablegen`, `*_tables.c/.h`, generated codec/parser/bsf lists).
- **Important symbols/config:** Patterns map directly to build-time code generation outputs.
- **Dependencies:** Tied to `Makefile` tablegen/list-generation rules.
- **Integration role:** Keeps generated files out of version control while allowing deterministic regeneration.
- **Risks:** If generation behavior changes and patterns are incomplete, accidental commits of generated code can happen.
- **Study notes:** Cross-check with `CLEANFILES`/`GEN_HEADERS` in `Makefile`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/012v.c`
- **Purpose:** Decoder for uncompressed 10-bit 4:2:2 `012v`/`a12v`.
- **Important symbols/config:** `zero12v_decode_init`, `zero12v_decode_frame`, output `AV_PIX_FMT_YUV422P16`, `bits_per_raw_sample=10`, `ff_zero12v_decoder`.
- **Dependencies:** `ff_get_buffer`, `AV_RL32`, codec-tag checks, FFmpeg decode API.
- **Integration role:** Registers via `FFCodec`; selected by `AV_CODEC_ID_012V`.
- **Risks:** Packed unpack loop is fragile around short lines/odd widths; fallback fill uses neutral `0x8000` values; transparency path is explicitly unsupported (`avpriv_request_sample`).
- **Study notes:** Understand 16-byte -> 6Y/3U/3V unpack mapping and stride override logic for raw `012v`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/4xm.c`
- **Purpose:** Full decoder for 4X Movie video (`AV_CODEC_ID_4XM`), handling I/P frame variants and chunked frames.
- **Important symbols/config:** `FourXContext`, `decode_frame`, `decode_i_frame`, `decode_i2_frame`, `decode_p_frame`, `decode_p_block`, `read_huffman_tables`, `idct_put`, `CFRAME_BUFFER_COUNT`.
- **Dependencies:** VLC/get_bits/bytestream APIs, DSP helpers (`blockdsp`, `bswapdsp`), frame buffer management, image copy utilities.
- **Integration role:** Stateful inter-frame decoder with own frame history (`frame_buffer`/`last_frame_buffer`) and `cfrm` reassembly queue.
- **Risks:** High complexity in recursive block decoding and mixed bit/byte/word streams; malformed inputs can hit edge paths despite many checks; runtime Huffman build and custom IDCT are maintenance hotspots.
- **Study notes:** Read in order: init/version/pixfmt selection -> chunk dispatch (`ifrm/ifr2/pfrm/pfr2/cfrm`) -> I-path vs P-path -> final frame copy/swap.

## FILE: `sources/multimedia/ffmpeg/libavcodec/8bps.c`
- **Purpose:** QuickTime 8BPS planar RGB decoder (paletted 8bpp, 24bpp GBRP, 32bpp GBRAP).
- **Important symbols/config:** `EightBpsContext`, `planes`, `planemap`, `decode_init`, `decode_frame`, `ff_eightbps_decoder`.
- **Dependencies:** FFmpeg frame allocation, AD packet palette helpers (`ff_copy_palette`), big-endian 16-bit line lengths (`AV_RB16`).
- **Integration role:** Decodes per-plane PackBits-style RLE into planar frame buffers.
- **Risks:** Corrupt line lengths can cause early row termination (`break`) with partially filled rows; relies on packet structure correctness.
- **Study notes:** Planemap is key: input plane order differs from FFmpeg GBR plane layout.

## FILE: `sources/multimedia/ffmpeg/libavcodec/8svx.c`
- **Purpose:** Decoder for 8SVX delta-compressed audio (fibonacci/exponential variants).
- **Important symbols/config:** `EightSvxContext`, `delta_decode`, `fibonacci`/`exponential` tables, `MAX_FRAME_SIZE`, `ff_eightsvx_fib_decoder`, `ff_eightsvx_exp_decoder`.
- **Dependencies:** FFmpeg audio frame API, channel layout, clipped arithmetic (`av_clip_uint8`).
- **Integration role:** Buffers first packet payload, then emits decoded planar U8 chunks across subsequent decode calls.
- **Risks:** Assumes payload is effectively one large packet; odd/short packets handled but can degrade output continuity.
- **Study notes:** Stateful accumulator (`fib_acc`) is the core continuity mechanism across chunked output.

## FILE: `sources/multimedia/ffmpeg/libavcodec/Makefile`
- **Purpose:** Central build manifest for libavcodec objects, conditional components, generated tables, tests, tools.
- **Important symbols/config:** `OBJS-$(CONFIG_...)` mappings, subsystem includes, `HOSTPROGS`, `GEN_HEADERS`, `CLEANFILES`, parser/bsf/hwaccel lists.
- **Dependencies:** FFmpeg configure flags and per-arch makefile includes.
- **Integration role:** Controls which codec/parsers are compiled and links generated artifacts into library builds.
- **Risks:** Misconfigured `CONFIG_*` flags can silently omit required objects; tablegen/header dependencies are easy to break.
- **Study notes:** Relevant bindings here: `012v.o`, `4xm.o`, `8bps.o`, `8svx.o`, `a64multienc.o`, AAC parser/coder sources.

## FILE: `sources/multimedia/ffmpeg/libavcodec/a64colors.h`
- **Purpose:** Defines fixed Commodore 64 RGB palette for A64 encoders.
- **Important symbols/config:** `a64_palette[16][3]`.
- **Dependencies:** Included by A64 encoder code.
- **Integration role:** Source of luminance/color mapping in charset generation.
- **Risks:** Hard-coded palette choice affects visual fidelity; changing values changes codec output characteristics.
- **Study notes:** Palette is used for luma precompute in `a64multienc.c`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/a64multienc.c`
- **Purpose:** Encoder for C64 multicolor video modes (`a64multi`, `a64multi5`) using ELBG clustering.
- **Important symbols/config:** `A64Context`, `to_meta_with_crop`, `render_charset`, `a64multi_encode_frame`, constants (`C64XRES/C64YRES`, `INTERLACED`, `CROP_SCREENS`, `mc_lifetime`).
- **Dependencies:** `elbg` clustering, C64 palette/tables headers, FFmpeg encode buffer/extradata APIs.
- **Integration role:** Batches multiple input frames into one charset+screen packet sequence; delayed encoder (`AV_CODEC_CAP_DELAY`).
- **Risks:** Heavy reliance on fixed geometry/magic sizes (`32000`, `1000`, `0x800`); quality and behavior strongly heuristic-driven (dither/lifetime).
- **Study notes:** Pipeline is meta extraction -> ELBG codebook -> charset rendering -> per-frame charmap/colram packing.

## FILE: `sources/multimedia/ffmpeg/libavcodec/a64tables.h`
- **Purpose:** Static dither-pattern lookup tables for A64 multicolor rendering.
- **Important symbols/config:** `multi_dither_patterns`, `interlaced_dither_patterns`.
- **Dependencies:** Used directly by `render_charset`.
- **Integration role:** Encodes gray-level transitions into 2-bit C64 multicolor pattern choices.
- **Risks:** Table tuning is subjective; any edits materially alter output texture/flicker.
- **Study notes:** `DITHERSTEPS` in encoder aligns with 9 pattern levels here.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aac.h`
- **Purpose:** Shared AAC constants/enums/limits and small helpers.
- **Important symbols/config:** block/extension enums, `BandType`, channel position enums, scale-factor constants, `Pulse`, `ff_aac_sample_rate_idx`.
- **Dependencies:** Used across AAC parser/decoder/encoder modules.
- **Integration role:** Contract header for AAC bitstream semantics and table indexing.
- **Risks:** Constant mismatches can cascade into subtle coding/decoding errors.
- **Study notes:** `ff_aac_sample_rate_idx` uses threshold ranges, not exact equality mapping.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aac_ac3_parser.c`
- **Purpose:** Shared parser core for AAC ADTS and AC-3/E-AC-3 frame boundary extraction and metadata updates.
- **Important symbols/config:** `ff_aac_ac3_parse`, state machine fields (`remaining_size`, `need_next_header`, `state`), CRC validation path for AC-3.
- **Dependencies:** `ParseContext`, codec-specific sync callback, ADTS parser, AC-3 internal parser.
- **Integration role:** Backend parser routine invoked by codec-specific parser wrappers.
- **Risks:** Parser state handling is intricate; false sync/partial buffer behavior depends on `sync` callback correctness and CRC checks.
- **Study notes:** Also computes running average bitrate and updates audio service/channel metadata for AC-3 paths.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aac_ac3_parser.h`
- **Purpose:** Declares shared AAC/AC-3 parser context and API.
- **Important symbols/config:** `AACAC3ParseContext`, function pointer `sync`, parse state members.
- **Dependencies:** `parser.h`, `avcodec.h`, CRC API.
- **Integration role:** Common private-data shape used by AAC and AC-3 parser implementations.
- **Risks:** ABI/field changes require coordinated updates in all parser users.
- **Study notes:** `sync` callback abstraction is the extension point for stream-specific header detection.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aac_defines.h`
- **Purpose:** Compile-time abstraction layer for AAC float vs fixed-point builds.
- **Important symbols/config:** `USE_FIXED`, type aliases (`AAC_FLOAT`, `PredictorState`), arithmetic macros (`AAC_MUL*`, `AAC_MADD*`, `GET_GAIN`), renaming macros.
- **Dependencies:** `softfloat` when fixed build is enabled.
- **Integration role:** Lets one AAC codebase target different numeric backends/performance profiles.
- **Risks:** Macro-heavy arithmetic can hide overflow/rounding differences and debugging difficulty.
- **Study notes:** Include-order caveat around LPC fixed mode is explicit and important.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aac_parser.c`
- **Purpose:** AAC parser wrapper using ADTS sync logic and shared parse engine.
- **Important symbols/config:** `aac_sync`, `aac_parse_init`, `ff_aac_parser`.
- **Dependencies:** ADTS header parser and `ff_aac_ac3_parse`.
- **Integration role:** Registers parser for `AV_CODEC_ID_AAC`.
- **Risks:** ADTS-only sync assumptions; non-ADTS AAC framing requires other handling.
- **Study notes:** `aac_sync` reconstructs bytes from rolling 64-bit state and validates header size before frame acceptance.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aaccoder.c`
- **Purpose:** Core AAC encoder quantization/codebook selection and stereo/noise tools.
- **Important symbols/config:** `quantize_and_encode_band_cost_template`, codebook-function tables, `search_for_quantizers_fast`, `search_for_pns`, `mark_pns`, `search_for_ms`, `ff_aac_coders`.
- **Dependencies:** AAC tables (`aactab`, `aacenctab`), DSP helpers, quantization utilities, included twoloop/trellis templates.
- **Integration role:** Provides pluggable coefficient-coder strategies (`TWOLOOP`, `FAST`) for AAC encoding pipeline.
- **Risks:** Heuristic-heavy RD decisions and many coupled constants; performance/quality tradeoffs are sensitive to small changes.
- **Study notes:** `ff_quantize_and_encode_band_cost` dispatch table is central for per-codebook RD evaluation.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aaccoder_trellis.h`
- **Purpose:** Template implementation of trellis-based AAC codebook/run-length selection.
- **Important symbols/config:** `TrellisBandCodingPath`, `codebook_trellis_rate`, `run_bits/run_esc`, `aac_cb_in_map/out_map`.
- **Dependencies:** Requires external quantization helper implementations supplied by includer.
- **Integration role:** Optional path optimizer for section coding (band codebooks + run lengths).
- **Risks:** Fixed-size path arrays and template-style include coupling can be brittle if AAC limits change.
- **Study notes:** Dynamic programming minimizes spectral bits plus run-change overhead.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aaccoder_twoloop.h`
- **Purpose:** Template implementation of AAC two-loop quantizer search (rate/distortion balancing).
- **Important symbols/config:** `search_for_quantizers_twoloop`, `NOISE_LOW_LIMIT`, bit targets (`destbits/toomanybits/toofewbits`), scaler bounds, PNS-aware logic.
- **Dependencies:** Psychoacoustic model outputs, quantization helpers, AAC tables/constants.
- **Integration role:** Main high-quality quantizer search backend used by AAC encoder mode selection.
- **Risks:** Very complex iterative heuristics; easy to introduce regressions in bitrate control or artifact behavior.
- **Study notes:** Read as phases: initialize thresholds/scalers -> inner/outer RD loops -> clamp/fixups -> final band/codebook sanity pass.

