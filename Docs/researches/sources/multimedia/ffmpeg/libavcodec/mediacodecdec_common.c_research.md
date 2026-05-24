# Research: sources/multimedia/ffmpeg/libavcodec/mediacodecdec_common.c

Source group: `group-023353-f3026ef5a5d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/mathops.h`
- **Purpose:** Central low-level math helper header for `libavcodec`, with architecture overrides plus generic fallbacks.
- **Important symbols/config:** `MAX_NEG_CROP`, extern lookup tables (`ff_inverse`, `ff_square_tab`, `ff_sqrt_tab`, `ff_crop_tab`, zigzag tables), arithmetic macros (`MUL64`, `MULL`, `MULH`, `FASTDIV`), bit helpers (`sign_extend`, `zero_extend`), median helpers, packing macros, `ff_sqrt()`.
- **Dependencies:** `config.h` feature/arch macros, `libavutil/common.h` (`FFMIN/FFMAX`, log2 helpers), optional arch-specific `*/mathops.h`.
- **Integration role:** Shared primitive layer used by motion estimation, transforms, entropy coding, and pixel processing paths.
- **Risks:** Macro-heavy API can hide type/shift UB if callers pass unexpected widths; endianness/packing macro guard typo pattern (`PACK_4U2` vs `PACK_4U8`) is subtle and easy to misread; table contracts (e.g., `FASTDIV`) rely on bounded inputs.
- **Study notes:** Track which macros are overridden by arch backends; trace callsites of `ff_sqrt`, `FASTDIV`, `mid_pred` for performance-critical behavior.

## `sources/multimedia/ffmpeg/libavcodec/mathtables.c`
- **Purpose:** Defines static math lookup tables declared in `mathops.h`.
- **Important symbols/config:** `ff_square_tab` (conditional), `ff_inverse`, `ff_sqrt_tab`, `ff_crop_tab`, `ff_zigzag_direct`, `ff_zigzag_scan`, `ff_log2_run`; guarded by `CONFIG_ME_CMP || CONFIG_MPEGVIDEOENCDSP` for square table.
- **Dependencies:** `config.h`, `mathops.h` constants/macros (`MAX_NEG_CROP`).
- **Integration role:** Runtime-free constant-time helpers for codecs/ME code, reducing per-pixel arithmetic cost.
- **Risks:** Any mismatch between table assumptions and consumers can cause silent quality/correctness drift; large static tables affect binary/data footprint.
- **Study notes:** Verify where each table is consumed (`ff_square_tab` in ME, zigzag tables in block decoding).

## `sources/multimedia/ffmpeg/libavcodec/mdec.c`
- **Purpose:** Decoder for Sony PlayStation MDEC bitstream (intra-only MPEG-1-like).
- **Important symbols/config:** `MDECContext`, `mdec_decode_block_intra`, `decode_mb`, `idct_put`, `decode_frame`, `decode_init`; codec registration `ff_mdec_decoder`.
- **Dependencies:** MPEG-1 VLC/DC decode helpers (`mpeg12dec.h`, `ff_mpeg1_rl_vlc`, `decode_dc`), DSP contexts (`BlockDSP`, `IDCTDSP`, `BswapDSP`), threading buffer API.
- **Integration role:** Converts MDEC packet bitstream into YUVJ420P frames via dequant + IDCT; participates in FFmpeg decode threading API.
- **Risks:** Assumes 4-byte preamble and 16-bit endian-swapped input; malformed AC runs return invalid-data, but bitstream edge cases remain sensitive; grayscale flag path bypasses chroma IDCT writes.
- **Study notes:** Follow quant/DC paths by `version` (<=2 vs newer), and confirm scan permutation with IDCT permutation.

## `sources/multimedia/ffmpeg/libavcodec/me_cmp.c`
- **Purpose:** Reference/C implementations of motion-estimation comparison metrics and selection logic.
- **Important symbols/config:** SAD/SSE/NSSE/VSAD/VSSE/median-SAD kernels, Hadamard/DCT metrics, `ff_set_cmp()`, `ff_me_cmp_init()`, size wrappers (`8x8`, `16x16`), optional GPL `dct264`.
- **Dependencies:** `MECmpContext`/`MPVEncContext`, `mathops.h` (`mid_pred`, `ff_square_tab`), FDCT/IDCT helpers, codec config flags (`CONFIG_GPL`, arch init hooks).
- **Integration role:** Supplies metric function pointers used by encoder motion search and RD decisions; arch backends can override hot paths.
- **Risks:** Performance-sensitive scalar loops are fallback-only; function-table selection depends on type/mpv-only validity checks; metric formulas include heuristic constants (e.g., RD term scaling) that are codec-tuned.
- **Study notes:** Start at `ff_me_cmp_init()` and `ff_set_cmp()` to understand runtime selection; compare C baselines to arch-optimized replacements.

## `sources/multimedia/ffmpeg/libavcodec/me_cmp.h`
- **Purpose:** Public/internal interface for motion-estimation comparison context and function types.
- **Important symbols/config:** `me_cmp_func`, `MECmpContext` function-pointer arrays, `ff_me_cmp_init`, per-arch init declarations, `ff_set_cmp`.
- **Dependencies:** `avcodec.h`, forward `MPVEncContext`.
- **Integration role:** Contract between generic ME code and per-arch/per-metric implementations.
- **Risks:** Alignment assumptions are documented but not enforced by types; incorrect function table init can break encoder quality/perf.
- **Study notes:** Use this as map when navigating metric dispatch in encoder paths.

## `sources/multimedia/ffmpeg/libavcodec/mediacodec.c`
- **Purpose:** Public API wrappers for Android MediaCodec context lifecycle and buffer release/render functions.
- **Important symbols/config:** `av_mediacodec_alloc_context`, `av_mediacodec_default_init/free`, `av_mediacodec_release_buffer`, `av_mediacodec_render_buffer_at_time`; `#if CONFIG_MEDIACODEC` with ENOSYS stubs otherwise.
- **Dependencies:** JNI env helpers (`ff_jni_get_env`), decoder common context (`MediaCodecDecContext`), atomic counters.
- **Integration role:** User-facing bridge tying `AVCodecContext.hwaccel_context` to MediaCodec surface/buffer release semantics.
- **Risks:** Correct one-time release relies on atomics/serial checks; wrong flush/lifetime handling can leak or double-release buffers.
- **Study notes:** Pair with `mediacodecdec_common.c` to understand ownership and delayed-flush behavior.

## `sources/multimedia/ffmpeg/libavcodec/mediacodec.h`
- **Purpose:** Declares public MediaCodec API types/functions exposed by `libavcodec`.
- **Important symbols/config:** `AVMediaCodecContext` (surface ref), buffer-release APIs including timestamped render.
- **Dependencies:** `avcodec.h`.
- **Integration role:** Stable API boundary for applications using FFmpeg MediaCodec hw decode integration.
- **Risks:** API callers must obey ownership rules (single release per buffer, proper init/free pairing).
- **Study notes:** Reference for external integration expectations, especially Java `Surface` handling.

## `sources/multimedia/ffmpeg/libavcodec/mediacodec_surface.c`
- **Purpose:** Retain/release helper for either Java `Surface` or `ANativeWindow`.
- **Important symbols/config:** `ff_mediacodec_surface_ref`, `ff_mediacodec_surface_unref`.
- **Dependencies:** JNI (`ff_jni_get_env`), Android native window acquire/release, `av_mallocz`.
- **Integration role:** Normalizes surface ownership across JNI/NDK pathways before codec configure.
- **Risks:** If JNI env unavailable, global-ref creation/deletion may be skipped; must ensure one unref per ref.
- **Study notes:** Check callsites in decoder init/close for lifetime symmetry.

## `sources/multimedia/ffmpeg/libavcodec/mediacodec_surface.h`
- **Purpose:** Header for MediaCodec surface wrapper object.
- **Important symbols/config:** `FFANativeWindow { surface, native_window }`, ref/unref prototypes.
- **Dependencies:** `avcodec.h`.
- **Integration role:** Shared handle type passed through wrapper/decoder layers.
- **Risks:** Dual-pointer struct allows partially populated states; callers must handle both-null failure case.
- **Study notes:** Simple but central to hardware-surface decode path.

## `sources/multimedia/ffmpeg/libavcodec/mediacodec_sw_buffer.c`
- **Purpose:** Software copy/conversion routines from MediaCodec output buffers to FFmpeg frames for several YUV420 layouts.
- **Important symbols/config:** Copy functions for planar/semi-planar/packed formats and QCOM tiled `64x32Tile2m8ka`; tile constants and `qcom_tile_pos`.
- **Dependencies:** `MediaCodecDecContext` crop/stride/slice metadata, `FFAMediaCodecBufferInfo`, frame linesizes.
- **Integration role:** Used when not decoding to surface (`AV_PIX_FMT_MEDIACODEC`); converts vendor-specific buffer layouts into standard frame planes.
- **Risks:** Heavy reliance on stride/crop metadata correctness; buffer `size` parameter is largely unused (limited bounds safety); vendor tiled logic is brittle and format-specific.
- **Study notes:** Validate copy width/height math against each color-format path; Qualcomm tiled path deserves targeted tests.

## `sources/multimedia/ffmpeg/libavcodec/mediacodec_sw_buffer.h`
- **Purpose:** Declares software buffer copy helpers for MediaCodec decoder.
- **Important symbols/config:** Four `ff_mediacodec_sw_buffer_copy_*` APIs.
- **Dependencies:** `mediacodec_wrapper.h`, `mediacodecdec_common.h`, frame/codec headers.
- **Integration role:** Interface between decoder output handling and per-format copy implementations.
- **Risks:** API exposes raw pointers/size/crop context; misuse can corrupt frame data.
- **Study notes:** Use as index for all supported software color-format transfers.

## `sources/multimedia/ffmpeg/libavcodec/mediacodec_wrapper.c`
- **Purpose:** Core abstraction over Android MediaCodec/MediaFormat with dual backends: JNI (Java API) and NDK (`libmediandk`).
- **Important symbols/config:** Large JNI field maps; `FFAMediaFormat`/`FFAMediaCodec` vtables for JNI/NDK; codec/profile lookup; codec creation/configure/start/queue/dequeue/release; async callback support (NDK); color-range/space/transfer mapping; `ff_Build_SDK_INT`.
- **Dependencies:** JNI helpers (`ffjni.h`), Android NDK codec/format headers, dynamic symbol loading (`dlopen/dlsym`), FFmpeg log/mem utilities.
- **Integration role:** Backend-neutral API consumed by `mediacodecdec_common.c` and higher decoder wrappers.
- **Risks:** Complex ownership across JNI local/global refs and copied buffers; optional symbol/API-level behavior can diverge across devices; JNI mode explicitly lacks async callback support; possible memory-lifetime pitfalls around direct byte-buffer allocations.
- **Study notes:** Read as two implementations sharing one interface: first JNI path, then NDK path; trace vtable wiring at file end.

## `sources/multimedia/ffmpeg/libavcodec/mediacodec_wrapper.h`
- **Purpose:** Public internal wrapper interface defining MediaFormat/MediaCodec polymorphic APIs and helper mappings.
- **Important symbols/config:** `FFAMediaFormat`, `FFAMediaCodec`, `FFAMediaCodecBufferInfo`, async callback struct, inline dispatch wrappers, color enum/mapping functions, codec creation helpers (`ndk` switch).
- **Dependencies:** `avcodec.h`, `mediacodec_surface.h`.
- **Integration role:** Contract layer enabling decoder code to be backend-agnostic (JNI vs NDK).
- **Risks:** Function-pointer API requires fully initialized objects; caller must free strings/buffers returned by selected getters per documented conventions.
- **Study notes:** Use this header to understand expected semantics before diving into `mediacodec_wrapper.c`.

## `sources/multimedia/ffmpeg/libavcodec/mediacodecdec.c`
- **Purpose:** FFCodec registrations and front-end decode loop for multiple Android MediaCodec decoders (video and audio).
- **Important symbols/config:** `MediaCodecH264DecContext`, extradata converters (`h264_set_extradata`, `hevc_set_extradata`, `common_set_extradata`), init/receive/flush/close, options (`delay_flush`, `ndk_codec`, `operating_rate`), macro-generated codec entries.
- **Dependencies:** `mediacodec_wrapper` + `mediacodecdec_common`, codec-specific parsers (`h264/hevc`), packet API (`ff_decode_get_packet`), config component gates.
- **Integration role:** Bridges FFmpeg codec framework with MediaCodec runtime, including csd setup and packet/frame pump.
- **Risks:** Stateful send/receive loop with buffered packets is intricate; EOS/drain handling and EAGAIN interplay are delicate; extradata parse failures can silently degrade startup depending on stream/container.
- **Study notes:** Follow lifecycle: `mediacodec_decode_init` -> `mediacodec_receive_frame` -> common send/receive helpers; inspect per-codec MIME mapping.

## `sources/multimedia/ffmpeg/libavcodec/mediacodecdec_common.c`
- **Purpose:** Shared MediaCodec decoder engine: codec selection/configure/start, packet send, output dequeue, format parsing, buffer wrapping, flush/close.
- **Important symbols/config:** `MediaCodecDecContext` refcounted lifecycle, format parsers (`mediacodec_dec_parse_*`), color/audio mapping tables, wrap paths (`hw` vs `sw`), send/receive APIs, delayed flush logic.
- **Dependencies:** Wrapper API, surface helpers, software buffer copy module, hwcontext mediacodec, FFmpeg decode core.
- **Integration role:** Operational backbone used by all mediacodec decoder variants.
- **Risks:** Device/vendor quirks require many workarounds (slice/crop/format assumptions); delayed flush can stall until client releases retained hw frames; codec/format changes midstream can fail if metadata is incomplete.
- **Study notes:** Key control flow is `ff_mediacodec_dec_init` + `ff_mediacodec_dec_send/receive`; review refcount/serial/hw_buffer_count interactions for correctness under flush and frame retention.

