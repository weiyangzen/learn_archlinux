# Research: sources/multimedia/ffmpeg/libavcodec/audio_frame_queue.c

Source group: `group-023309-463c287dfeb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/atrac9tab.h`
- **Purpose:** Static ATRAC9 decode tables: channel block layouts, sample-rate/band mappings, quant/scalefactor tables, and large Huffman lookup tables.
- **Important symbols/config:** `ATRAC9BlockType`, `ATRAC9BlockConfig`, `at9_block_layout`, `at9_tab_samplerates`, `at9_huffman_sf_*`, `at9_coeffs_tab`, `at9_huffman_coeffs`.
- **Dependencies:** `stdint.h`, `libavutil/channel_layout.h`; consumed by ATRAC9 decoder implementation (not shown here).
- **Integration role:** Central “spec data blob” enabling deterministic bitstream parsing and inverse quant/Huffman decode without runtime generation.
- **Risks:** Table/index mismatch risks are high-impact; many arrays assume strict index ranges and synchronized semantics across decoder code.
- **Study notes:** Trace one decode path end-to-end: SRI -> band count -> q-unit -> codebook -> coeff table offsets.

### `sources/multimedia/ffmpeg/libavcodec/atsc_a53.c`
- **Purpose:** Build and parse ATSC A/53 closed-caption payloads (SEI/user-data path).
- **Important symbols/config:** `ff_alloc_a53_sei()`, `ff_parse_a53_cc()`, hardcoded `GA94` identifier, `AV_FRAME_DATA_A53_CC`.
- **Dependencies:** frame side data APIs, buffer realloc APIs, endian macros (`AV_WL32`, `MKTAG`).
- **Integration role:** Bridges caption side data between frame-level FFmpeg metadata and codec bitstream payload format.
- **Risks:** Fixed `GA94` choice may not fit non-North-American variants; parser rejects malformed counts and can return invalid-data early.
- **Study notes:** Verify boundary math in `cc_count * 3 >= size - 3` and how callers handle partial/zero returns.

### `sources/multimedia/ffmpeg/libavcodec/atsc_a53.h`
- **Purpose:** Public/internal declarations and contracts for A53 SEI allocation/parsing helpers.
- **Important symbols/config:** APIs `ff_alloc_a53_sei`, `ff_parse_a53_cc`; comments define ownership and behavior.
- **Dependencies:** `AVFrame`, `AVBufferRef`.
- **Integration role:** Stable interface used by encoders/decoders carrying A53 CC.
- **Risks:** Caller misuse of returned buffers/pointers is possible if contract not followed.
- **Study notes:** Keep this header aligned with actual parse behavior (especially “*pbuf untouched” semantics).

### `sources/multimedia/ffmpeg/libavcodec/audio_frame_queue.c`
- **Purpose:** Timestamp/sample accounting queue for audio encoders with delay/padding/frame aggregation.
- **Important symbols/config:** `ff_af_queue_init/add/remove/close`, `remaining_delay`, `remaining_samples`, per-frame `pts` + `duration`.
- **Dependencies:** `AVCodecContext`, `AVFrame`, `encode.h` (`ff_samples_to_time_base`), memory helpers.
- **Integration role:** Produces packet PTS/duration consistent with encoder latency and variable packetization.
- **Risks:** Relies on monotonic input PTS; warns but continues on backward timestamps. Queue underflow paths depend on assertions/invariants.
- **Study notes:** Follow add/remove with `initial_padding` and short-final-frame scenarios.

### `sources/multimedia/ffmpeg/libavcodec/audio_frame_queue.h`
- **Purpose:** Data structures and API declarations for audio frame queue.
- **Important symbols/config:** `AudioFrame`, `AudioFrameQueue`, queue lifecycle/add/remove APIs.
- **Dependencies:** `avcodec.h`.
- **Integration role:** Shared utility used by audio encoders (notably AudioToolbox encoder here).
- **Risks:** Semantics require caller to remove sample counts matching produced packet samples.
- **Study notes:** Header docs explain intended PTS generation behavior when queue runs low.

### `sources/multimedia/ffmpeg/libavcodec/audiodsp.c`
- **Purpose:** C fallback implementations for simple audio DSP kernels and runtime dispatch to arch-optimized versions.
- **Important symbols/config:** `vector_clipf_c`, `scalarproduct_int16_c`, `vector_clip_int32_c`, `ff_audiodsp_init`.
- **Dependencies:** `av_clip/av_clipf`, arch init hooks (`*_arm/ppc/riscv/x86`).
- **Integration role:** Baseline kernel provider for codecs needing scalar product and clipping ops.
- **Risks:** C loops assume length multiples matching documented constraints; misuse can overrun due to unrolled-by-8 structure.
- **Study notes:** Compare caller guarantees against header constraints before changing loop structure.

### `sources/multimedia/ffmpeg/libavcodec/audiodsp.h`
- **Purpose:** Function-pointer vtable and contracts for AudioDSP operations.
- **Important symbols/config:** `AudioDSPContext` callbacks and strict alignment/length/range constraints in comments.
- **Dependencies:** standard integer types.
- **Integration role:** Abstracts per-arch optimized kernels behind one init API.
- **Risks:** Constraints are stronger than type system enforces; violations may break SIMD implementations.
- **Study notes:** Treat comments as ABI-like preconditions for all backends.

### `sources/multimedia/ffmpeg/libavcodec/audiotoolboxdec.c`
- **Purpose:** Decoder wrappers around Apple AudioToolbox system codecs.
- **Important symbols/config:** `ATDecodeContext`, codec ID→AudioToolbox format mapping, magic-cookie construction, `AudioConverterFillComplexBuffer` callback flow.
- **Dependencies:** Core AudioToolbox APIs, FFmpeg parser helpers (AC3/MPA), channel-layout conversions.
- **Integration role:** Enables hardware/system decode paths for AAC/AC3/EAC3/MPx/ALAC/etc. via FFmpeg codec wrappers.
- **Risks:** Platform/OS-feature conditionals, channel label mapping edge cases, delayed PTS handling (`last_pts`) can be fragile.
- **Study notes:** Follow initialization matrix: extradata path, packet-probing path, and fallback defaults.

### `sources/multimedia/ffmpeg/libavcodec/audiotoolboxenc.c`
- **Purpose:** Encoder wrappers around Apple AudioToolbox (AAC/ALAC/ILBC/PCM A-law/μ-law).
- **Important symbols/config:** (naming typo) `ATDecodeContext` used for encoder state, mode/quality AVOptions, frame queues, `ff_af_queue_*` integration.
- **Dependencies:** AudioToolbox, bufferqueue (`libavfilter`), `audio_frame_queue`, channel-layout remap helpers.
- **Integration role:** Feeds PCM frames to AudioConverter and emits packets with corrected PTS/duration/extradata.
- **Risks:** Queue depth assumptions (`FF_BUFQUEUE_SIZE`), many OS-conditional properties, channel-layout acceptance variability.
- **Study notes:** Pay attention to AAC magic-cookie parsing (`MP4DecSpecificDescrTag`) and bitrate clamping logic.

### `sources/multimedia/ffmpeg/libavcodec/aura.c`
- **Purpose:** Simple Auravision Aura 2 intra-frame decoder.
- **Important symbols/config:** `aura_decode_init`, `aura_decode_frame`, nibble-based delta prediction table and per-line predictor reset.
- **Dependencies:** FFmpeg decode buffer API; YUV422P output.
- **Integration role:** Legacy codec support with straightforward software decode.
- **Risks:** Strict packet-size expectation; width must be divisible by 4; no robustness for damaged partial packets beyond hard failure.
- **Study notes:** Decode logic is compact and good for validating predictor reconstruction behavior.

### `sources/multimedia/ffmpeg/libavcodec/av1.h`
- **Purpose:** Shared AV1 constants/enums for OBU types, frame/reference types, limits, and syntax-related constants.
- **Important symbols/config:** `AV1_OBU_Type`, metadata/frame/ref enums, many spec constants (`AV1_MAX_TILE_*`, `AV1_DIV_LUT_NUM`, etc.).
- **Dependencies:** none beyond preprocessor.
- **Integration role:** Common contract across parser/decoder/level helpers.
- **Risks:** Constant drift vs spec revisions would impact multiple modules.
- **Study notes:** Comments map constants to AV1 spec sections; useful anchor when reading parser/decoder logic.

### `sources/multimedia/ffmpeg/libavcodec/av1_levels.c`
- **Purpose:** AV1 level-descriptor table and heuristic level guessing from stream parameters.
- **Important symbols/config:** `av1_levels[]`, `ff_av1_guess_level()` checks pic size/dimensions/display rate/bitrate/tiles.
- **Dependencies:** `av1_levels.h`, `libavutil/macros.h`.
- **Integration role:** Used by encoder/muxing paths needing inferred `level`.
- **Risks:** Explicitly ignores some spec constraints (decode/header/compression-rate nuances noted in comment).
- **Study notes:** Function argument is named `tiles` but header calls it `tile_rows`; semantic mismatch worth auditing.

### `sources/multimedia/ffmpeg/libavcodec/av1_levels.h`
- **Purpose:** Level descriptor struct and guess API declaration.
- **Important symbols/config:** `AV1LevelDescriptor`, `ff_av1_guess_level(...)`.
- **Dependencies:** `stdint.h`.
- **Integration role:** Interface for level-guess logic.
- **Risks:** API comment says unknown params may be zero, but implementation checks all fields directly; caller expectations should be validated.
- **Study notes:** Parameter naming (`tile_rows`) differs from `.c` implementation intent (`tiles` total count).

### `sources/multimedia/ffmpeg/libavcodec/av1_parse.c`
- **Purpose:** Packet/OBU splitting and basic OBU extraction helpers.
- **Important symbols/config:** `ff_av1_extract_obu`, `ff_av1_packet_split`, `ff_av1_packet_uninit`, `ff_av1_framerate`.
- **Dependencies:** `av1_parse.h` inline header parser helpers, bytestream utilities, allocator helpers.
- **Integration role:** Low-level reusable parser utility for AV1 parser/decoder.
- **Risks:** OBU allocation growth is incremental (+1), potentially inefficient on very fragmented packets.
- **Study notes:** `size_bits` validation skips malformed non-empty OBUs except delimiter/padding.

### `sources/multimedia/ffmpeg/libavcodec/av1_parse.h`
- **Purpose:** AV1 OBU/packet structs plus inline header and trailing-bit parsing utilities.
- **Important symbols/config:** `AV1OBU`, `AV1Packet`, `parse_obu_header()`, `get_obu_bit_length()`, `MAX_OBU_HEADER_SIZE`.
- **Dependencies:** get_bits, leb128 helper, FFmpeg error/intmath/macros.
- **Integration role:** Shared parsing primitives with no ownership of bitstream memory.
- **Risks:** `has_size_flag` false path assumes payload consumes remaining bytes; callers must frame buffers correctly.
- **Study notes:** Good reference for AV1 trailing-one-bit trimming semantics by OBU type.

### `sources/multimedia/ffmpeg/libavcodec/av1_parser.c`
- **Purpose:** AV1 codec parser built on coded-bitstream (CBS) layer; extracts frame properties for demux/decode pipeline.
- **Important symbols/config:** `AV1ParseContext`, `av1_parser_parse/init/close`, pixel-format selection tables, SAR/framerate derivation.
- **Dependencies:** CBS AV1 (`cbs_av1.h`), AV1 parse helpers, parser framework.
- **Integration role:** Supplies keyframe/pict_type/size/format/profile/level/color metadata before decode.
- **Risks:** Fails hard if no sequence header in parsed temporal unit; depends on CBS robustness and extradata availability.
- **Study notes:** RGB override condition is strict (matrix/primaries/trc triplet); inspect when debugging unexpected YUV outputs.

### `sources/multimedia/ffmpeg/libavcodec/av1dec.c`
- **Purpose:** Main AV1 decoder orchestration (CBS-driven), mostly hardware-accelerated output path plus metadata extraction.
- **Important symbols/config:** `AV1DecContext` pipeline, global-motion helpers, tile parsing, metadata export (`HDR CLL/MDCV`, ITU-T T.35 CC/HDR10+/DoVi/LCEVC), `get_pixel_format` hw format negotiation.
- **Dependencies:** CBS AV1, hwaccel framework, A53 parser, Dolby Vision parser, film-grain metadata APIs, FIFO/refstruct/progressframe.
- **Integration role:** Converts AV1 OBUs into decoded frames, updates references, attaches side data, coordinates hwaccel callbacks.
- **Risks:** Software decode path is effectively absent (`ENOSYS` if no hwaccel selected); many state transitions across OBU boundaries are delicate.
- **Study notes:** Track `nb_unit/start_unit/raw_frame_header` state machine and `show_existing_frame` fast path.

### `sources/multimedia/ffmpeg/libavcodec/av1dec.h`
- **Purpose:** Internal AV1 decoder state definitions.
- **Important symbols/config:** `AV1Frame`, `TileGroupInfo`, `AV1DecContext` fields for refs/current frame/OBU state/metadata FIFO.
- **Dependencies:** CBS AV1 types, frame/progressframe, packet/dovi/fifo/ref types.
- **Integration role:** Shared contract for `av1dec.c` logic and hwaccel-private frame data handling.
- **Risks:** Multiple pointer/ref pairs (`*_ref` backing raw pointers) require strict lifetime discipline.
- **Study notes:** `AV1Frame` stores derived decode-time state (gm params, skip mode, order hints) not just raw syntax.

### `sources/multimedia/ffmpeg/libavcodec/avcodec.c`
- **Purpose:** Core `AVCodecContext` lifecycle/runtime utilities (`avcodec_open2`, flush/close, default execute, supported-config querying, descriptor string formatting).
- **Important symbols/config:** `FF_MAX_EXTRADATA_SIZE`, `avcodec_open2`, `ff_codec_close`, `avcodec_flush_buffers`, `ff_sd_global_map`, `ff_default_get_supported_config`.
- **Dependencies:** Broad libavutil + internal codec/decode/encode/thread/hw helpers.
- **Integration role:** Central orchestration layer for all codecs, validating context, allocating internals, threading init, cleanup, side-data mapping.
- **Risks:** High-complexity control flow with many early exits; correctness depends on paired init/cleanup flags (`needs_close`, thread/hw paths).
- **Study notes:** `avcodec_open2` validation and cleanup path are key for diagnosing init failures and resource leaks across codec modules.

