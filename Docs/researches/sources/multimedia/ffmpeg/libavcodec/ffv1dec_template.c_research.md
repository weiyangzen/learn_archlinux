# Research: sources/multimedia/ffmpeg/libavcodec/ffv1dec_template.c

Source group: `group-023331-10d0b856f92c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/ffv1_parse.c`
- **Purpose:** Parses FFV1 headers/extradata, quant tables, and derives decoder-visible stream config (versioning, coding mode, slices, pixel format).
- **Important symbols/config:** `read_quant_table()`, `ff_ffv1_read_quant_tables()`, `ff_ffv1_read_extra_header()`, `ff_ffv1_parse_header()`; checks `version/micro_version`, `ac`, `ec`, `intra`, `flt`, `quant_table_count`, slice geometry, CRC.
- **Dependencies:** `rangecoder.h` (`RangeCoder`, `ff_ffv1_get_symbol`, `get_rac`), `ffv1.h` (`FFV1Context`, constants), `libavutil` CRC/memory/pixdesc helpers.
- **Integration role:** Shared header parser used by parser, decoder init, and keyframe header parsing path; also sets `pix_fmt` that gates downstream decode paths.
- **Risks:** Many version-gated branches (v2/v3/v4+), strict range validation, and long pix_fmt mapping matrix make regressions likely when adding formats/features.
- **Study notes:** Track `combined_version` thresholds (`0x30003`, `0x40004`) and the exact conditions that enable remap/float/error-correction behavior.

### `sources/multimedia/ffmpeg/libavcodec/ffv1_parser.c`
- **Purpose:** Lightweight codec parser that inspects FFV1 packets to expose keyframe flag, dimensions, and format to libavcodec parser API.
- **Important symbols/config:** `FFV1ParseContext`, `parse()`, `ffv1_close`, `ff_ffv1_parser`.
- **Dependencies:** FFV1 common init/header parse helpers, range decoder, parser internals.
- **Integration role:** Runs before full decode; initializes `FFV1Context` once and updates `AVCodecParserContext` fields (`key_frame`, `width`, `height`, `format`).
- **Risks:** Header parse failures are swallowed by returning `buf_size` (non-fatal parser behavior), so bad streams may defer hard failure to decode stage.
- **Study notes:** Keyframe-only header parsing means non-key packets rely on prior state correctness.

### `sources/multimedia/ffmpeg/libavcodec/ffv1_template.c`
- **Purpose:** Shared predictor/context primitives used by both FFV1 encoder and decoder templates.
- **Important symbols/config:** `RENAME(predict)`, `RENAME(get_context)`, 3-tap vs 5-tap context depending on `quant_table[3/4][127]`.
- **Dependencies:** Macro-provided `TYPE`, `RENAME`, and constants from `ffv1.h`.
- **Integration role:** Core entropy-context math for both 16-bit and 32-bit template instantiations.
- **Risks:** Small arithmetic changes alter bitstream compatibility/compression behavior.
- **Study notes:** Context sign handling downstream depends on this function’s exact sum formulation.

### `sources/multimedia/ffmpeg/libavcodec/ffv1_vulkan.c`
- **Purpose:** Builds FFV1 Vulkan-side constants/specialization values shared by GPU encode/decode paths.
- **Important symbols/config:** `ff_ffv1_vk_set_common_sl()`, `ff_ffv1_vk_init_consts()`, `set_crc_tab()`, `set_rc_state_tab()`.
- **Dependencies:** Vulkan buffer utilities (`FFVulkanContext`, `FFVkBuffer`), pixel descriptors, FFV1 context tables.
- **Integration role:** Uploads CRC table + range coder transition LUT + quant tables into GPU buffers consumed by shaders.
- **Risks:** Host/device layout assumptions and packed buffer offsets must stay synchronized with shader code.
- **Study notes:** `SPEC_LIST_ADD` values are ABI-like contracts with SPIR-V specialization constants.

### `sources/multimedia/ffmpeg/libavcodec/ffv1_vulkan.h`
- **Purpose:** Public internal header for FFV1 Vulkan helpers and shared shader push-constant struct.
- **Important symbols/config:** `ff_ffv1_vk_set_common_sl`, `ff_ffv1_vk_init_consts`, `FFv1ShaderParams`.
- **Dependencies:** `libavutil/vulkan.h`, `ffv1.h`.
- **Integration role:** Defines CPU↔shader parameter contract (slice buffer address, context counts, format LUT, SAR, coding mode metadata).
- **Risks:** Any field reorder/type change in `FFv1ShaderParams` can break shader interoperability.
- **Study notes:** Encoder-only fields are in same struct, so shader variants must read only relevant members.

### `sources/multimedia/ffmpeg/libavcodec/ffv1dec.c`
- **Purpose:** Main software FFV1 decoder implementation (header handling, slice decode, threading, error handling, hwaccel bridge).
- **Important symbols/config:** `decode_slice_header`, `decode_slice`, `decode_slices`, `decode_frame`, `read_header`, `decode_init`, `update_thread_context`; supports range and Golomb-Rice paths, remap, CRC checks.
- **Dependencies:** FFV1 templates, range/golomb bit readers, thread/progress-frame APIs, hwaccel hooks, refstruct allocation.
- **Integration role:** Central decode pipeline from packet to `AVFrame`, including damaged-slice concealment via previous frame copy.
- **Risks:** High complexity around slice threading/state reuse, version-conditioned header semantics, and damaged-slice propagation.
- **Study notes:** Follow lifecycle of `slice_damaged`, `key_frame_ok`, and per-slice context reset for correctness under frame threading.

### `sources/multimedia/ffmpeg/libavcodec/ffv1dec_template.c`
- **Purpose:** Shared decode logic for per-line/per-plane entropy decoding and RGB reconstruction, instantiated for 16-bit and 32-bit sample types.
- **Important symbols/config:** `RENAME(decode_line)`, `RENAME(decode_rgb_frame)`; run-mode Golomb handling, context-based symbol decode, inverse color transform + optional remap.
- **Dependencies:** `ffv1_template.c` predictors/contexts, slice/plane state, bit/range readers.
- **Integration role:** Performance-critical inner loops called by `decode_plane`/RGB decode paths in `ffv1dec.c`.
- **Risks:** Tight loops with predictor/context state are sensitive to off-by-one and bit-depth masking bugs.
- **Study notes:** Understand run-mode state machine (`run_mode/run_count/run_index`) before modifying Golomb path.

### `sources/multimedia/ffmpeg/libavcodec/ffv1enc.c`
- **Purpose:** Main software FFV1 encoder (init/version negotiation, quant/state setup, extradata writing, slice encoding, pass1/pass2 stats, remap/RCT options).
- **Important symbols/config:** `ff_ffv1_encode_init`, `ff_ffv1_write_extradata`, `encode_slice`, `encode_frame`, `ff_ffv1_encode_setup_plane_info`, `ff_ffv1_encode_buffer_size`; AVOptions: `slicecrc`, `coder`, `context`, `qtable`, `remap_mode`, `remap_optimizer`.
- **Dependencies:** range/golomb writers, FFV1 templates, avoptions, pixel descriptors, CRC, threading execute callback.
- **Integration role:** Produces compliant FFV1 bitstreams for many pixel formats; manages keyframe headers and per-slice trailers/CRC.
- **Risks:** Extensive feature matrix (version/bit-depth/colorspace/remap/coder) and two-pass state tuning increase maintenance risk.
- **Study notes:** Version escalation logic (`level`, `ec`, remap/float constraints) is critical for standards compliance.

### `sources/multimedia/ffmpeg/libavcodec/ffv1enc.h`
- **Purpose:** Encoder-facing FFV1 declarations and qtable enum.
- **Important symbols/config:** `QTABLE_DEFAULT/QTABLE_8BIT/QTABLE_GT8BIT`, setup/init/extradata/buffer-size prototypes.
- **Dependencies:** `avcodec.h`.
- **Integration role:** Shared interface between generic encoder and Vulkan encoder paths.
- **Risks:** Small but API coupling; prototype/signature drift would break multi-file integration.
- **Study notes:** Keep declarations aligned with `ffv1enc.c`/`ffv1enc_vulkan.c` use.

### `sources/multimedia/ffmpeg/libavcodec/ffv1enc_template.c`
- **Purpose:** Shared encode inner loops for entropy coding and RGB/plane preprocessing, instantiated for 16-bit and 32-bit types.
- **Important symbols/config:** `RENAME(encode_line)`, `RENAME(load_rgb_frame)`, `RENAME(encode_rgb_frame)`; context derivation, run-mode Golomb coding, optional remap + reversible color transform.
- **Dependencies:** `ffv1_template.c`, range/golomb bit writers, slice context state.
- **Integration role:** Hot path for per-pixel symbol generation used by `encode_slice`.
- **Risks:** Buffer-size guard checks are tight and correctness-critical; any mismatch can trigger “frame too large” failures.
- **Study notes:** Pass1 instrumentation hooks (`rc_stat`, `rc_stat2`) are embedded in symbol writing.

### `sources/multimedia/ffmpeg/libavcodec/ffv1enc_vulkan.c`
- **Purpose:** Hardware FFV1 Vulkan encoder orchestration: frame submission, shader pipeline setup, async execution, and packet assembly.
- **Important symbols/config:** `VulkanEncodeFFv1Context`, `vulkan_encode_ffv1_init`, `vulkan_encode_ffv1_submit_frame`, `vulkan_encode_ffv1_receive_packet`, shader init helpers, `get_packet()`.
- **Dependencies:** FFmpeg Vulkan framework (`FFVulkanContext`, exec pools, descriptors, barriers), FFV1 common/encoder helpers, SPIR-V blobs.
- **Integration role:** GPU implementation of FFV1 encoding with optional RCT search/remap, slice-parallel execution, and host transfer fallback.
- **Risks:** Synchronization/barrier correctness, descriptor layout contracts, and async resource lifetime handling are primary failure points.
- **Study notes:** Track two queues (`compute` + `transfer`), pool ownership/unref rules, and how results buffer offsets map to async contexts.

### `sources/multimedia/ffmpeg/libavcodec/ffwavesynth.c`
- **Purpose:** Pseudo-decoder that synthesizes audio (sine + pink noise intervals) from control metadata rather than compressed audio payload.
- **Important symbols/config:** interval format parser (`wavesynth_parse_extradata`), PRNG helpers (`lcg_next/seek`), pink-noise generator (`pink_fill`), sample synth loop (`wavesynth_synth_sample`).
- **Dependencies:** packet/extradata parsing utilities, math (`sin`), FFmpeg decode buffer API.
- **Integration role:** Converts tiny control packets (`ts`, `duration`) into generated PCM S16 frames.
- **Risks:** Strict extradata format assumptions; malformed intervals/timestamps can fail hard; deterministic PRNG state transitions are easy to break.
- **Study notes:** `wavesynth_seek()` is central for random access and must keep oscillator + noise + dither states coherent.

### `sources/multimedia/ffmpeg/libavcodec/fic.c`
- **Purpose:** Mirillis FIC video decoder with slice-threaded block decode and optional cursor compositing.
- **Important symbols/config:** `fic_decode_block`, `fic_decode_slice`, IDCT helpers, `fic_draw_cursor`, `skip_cursor` option.
- **Dependencies:** Golomb reader, zigzag tables, frame threading execute API, YUV420 frame buffers.
- **Integration role:** Parses custom packet layout (header, cursor blob, slice offset table), reconstructs YUV frame, overlays cursor alpha if present.
- **Risks:** Packet structure is brittle (many offsets/sizes); malformed slice tables or cursor metadata can corrupt decode path.
- **Study notes:** P-frame behavior is block-level “skip block” signaling rather than motion compensation logic.

### `sources/multimedia/ffmpeg/libavcodec/file_open.c`
- **Purpose:** Thin inclusion wrapper that reuses `libavutil/file_open.c` implementation in libavcodec build scope.
- **Important symbols/config:** Single include line.
- **Dependencies:** `libavutil/file_open.c`.
- **Integration role:** Provides file-open helper symbols without duplicate code.
- **Risks:** Build/link coupling to libavutil source layout.
- **Study notes:** No codec-specific logic here.

### `sources/multimedia/ffmpeg/libavcodec/fits.c`
- **Purpose:** Common FITS header parser/state machine used by FITS codec components.
- **Important symbols/config:** `avpriv_fits_header_init`, `avpriv_fits_header_parse_line`, parsing states (`STATE_SIMPLE`…`STATE_REST`), keyword/value extraction.
- **Dependencies:** `fits.h`, dictionary metadata API, logging/error utilities.
- **Integration role:** Validates and extracts FITS structural keys (`SIMPLE`, `BITPIX`, `NAXIS*`, scaling, blanks, groups, data min/max) into `FITSHeader` + metadata.
- **Risks:** Parser is strict; malformed spacing/value forms or unsupported BITPIX values trigger invalid-data errors.
- **Study notes:** `read_keyword_value()` behavior around quoted/parenthesized values affects metadata fidelity.

### `sources/multimedia/ffmpeg/libavcodec/fits.h`
- **Purpose:** FITS shared definitions for header state and parsed-header storage.
- **Important symbols/config:** `FITSHeaderState`, `FITSHeader`, parser function prototypes.
- **Dependencies:** `inttypes.h`, `libavutil/dict.h`.
- **Integration role:** Contract between FITS parsers/decoders using this common header parsing module.
- **Risks:** Large fixed `naxisn[999]` footprint and broad field set require careful bounds/state handling by callers.
- **Study notes:** `STATE_PCOUNT/STATE_GCOUNT` exist in enum but parsing currently handles these keywords in `STATE_REST`.

