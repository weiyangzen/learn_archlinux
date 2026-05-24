# Research: sources/multimedia/ffmpeg/libavcodec/nvenc_hevc.c

Source group: `group-023365-1e7c8b68eaa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/nvenc.h`
- **Purpose:** Shared NVENC interface/state for FFmpeg’s NVIDIA encoders (H.264/HEVC/AV1), including compile-time feature gating by NVENC SDK version.
- **Important symbols/config:** `NVENC_HAVE_*` feature macros, `NvencContext` (core runtime state/options), `NvencSurface`, `NvencDynLoadFunctions`, preset/profile enums, `MAX_REGISTERED_FRAMES`, `RCD()` deprecated RC tagging.
- **Dependencies:** `ffnvcodec/nvEncodeAPI.h`, CUDA dynlink loader, D3D11 hwcontext (optional), AVFifo/AVBuffer/AVOptions/AVCodec types.
- **Integration role:** Declares common entry points (`ff_nvenc_encode_init/close/receive_packet/flush`) and shared pixel/hw config arrays used by per-codec frontend files.
- **Risks:** Heavy SDK-version macro branching can drift from runtime capability; large mutable context + multiple FIFOs/counters raises lifecycle and threading complexity; deprecated RC compatibility path can mask behavior changes.
- **Study notes:** Trace how each `NvencContext` option field is consumed in the core NVENC implementation and cross-check with `#ifdef NVENC_HAVE_*` guards.

### `sources/multimedia/ffmpeg/libavcodec/nvenc_av1.c`
- **Purpose:** Registers `av1_nvenc` encoder and exposes AV1-specific NVENC options.
- **Important symbols/config:** Large `options[]` table maps CLI/API options to `NvencContext` offsets; `defaults[]`; `ff_av1_nvenc_encoder` registration.
- **Dependencies:** `nvenc.h` shared context/macros/functions; FFmpeg codec option framework (`AVOption`, `FFCodec`).
- **Integration role:** Thin frontend: option parsing + codec identity; actual encode work delegated to shared NVENC core callbacks.
- **Risks:** Many options are SDK-guarded; build-time support may not match user expectations at runtime; reused option labels (e.g., `"disabled"`, numeric constants) rely on option units and can be easy to misread.
- **Study notes:** Compare option surface with HEVC/H.264 frontends to isolate AV1-only controls (`tile-*`, AV1 levels/tiers, AV1 tuning).

### `sources/multimedia/ffmpeg/libavcodec/nvenc_h264.c`
- **Purpose:** Registers `h264_nvenc` and defines H.264 NVENC tuning/profile/rate-control options.
- **Important symbols/config:** Preset handling (legacy + P1..P7), profile/level enums, deprecated RC aliases (`RCD(...)`), H.264-specific knobs (`coder`, `aud`, `bluray-compat`, `single-slice-intra-refresh`).
- **Dependencies:** Shared NVENC header/context plus FFmpeg option/codec internals.
- **Integration role:** Per-codec option layer over shared NVENC engine.
- **Risks:** Deprecated RC mapping changes under `NVENC_NO_DEPRECATED_RC`; feature-gated options may compile as placeholders on older SDKs; duplicated alias options (`spatial-aq`/`spatial_aq`) increase surface area for inconsistent docs.
- **Study notes:** Validate default profile path around `FF_API_NVENC_H264_MAIN` and inspect how deprecated RC bits are normalized downstream.

### `sources/multimedia/ffmpeg/libavcodec/nvenc_hevc.c`
- **Purpose:** Registers `hevc_nvenc` and exposes HEVC NVENC controls.
- **Important symbols/config:** HEVC profiles (`main/main10/rext`, optional multiview), levels/tiers, multipass, temporal filter, lookahead level, unidirectional B, split-frame encoding controls.
- **Dependencies:** Same shared NVENC stack as H.264/AV1.
- **Integration role:** HEVC-specific option frontend, forwarding to shared NVENC lifecycle/packet callbacks.
- **Risks:** Extensive `#ifdef NVENC_HAVE_*` feature slicing can cause behavior divergence across SDK versions; many bitrate/quality controls interact and can produce unintuitive effective config.
- **Study notes:** Compare with AV1/H.264 option overlap to identify controls implemented generically vs codec-specific in core NVENC path.

### `sources/multimedia/ffmpeg/libavcodec/ohcodec.c`
- **Purpose:** Small utility bridge between OpenHarmony (`OH_*`) error/pixel enums and FFmpeg equivalents.
- **Important symbols/config:** `ff_oh_err_to_ff_err`, `oh_pix_map`, `ff_oh_pix_to_ff_pix`, `ff_oh_pix_from_ff_pix`.
- **Dependencies:** `ohcodec.h` OpenHarmony types and FFmpeg error/pixfmt APIs.
- **Integration role:** Shared helper for both OpenHarmony decoder and encoder wrappers.
- **Risks:** `ff_oh_pix_from_ff_pix` returns `0` on unknown format (sentinel ambiguity if `0` is ever interpreted as valid enum).
- **Study notes:** Confirm all pixel formats emitted/accepted by OpenHarmony backends are covered in `oh_pix_map`.

### `sources/multimedia/ffmpeg/libavcodec/ohcodec.h`
- **Purpose:** Common OpenHarmony codec bridge header (types, MIME mapping, conversion API).
- **Important symbols/config:** `OHBufferQueueItem`, inline `ff_oh_mime()` (currently H.264/HEVC only), conversion function declarations.
- **Dependencies:** OpenHarmony native AV headers and FFmpeg codec/pixfmt APIs.
- **Integration role:** Shared contract for `ohdec.c` and `ohenc.c`.
- **Risks:** Unsupported codec IDs return `NULL` and log error; callers must fail fast to avoid null dereference.
- **Study notes:** If adding codecs, `ff_oh_mime()` and registration macros in encoder/decoder files must be extended together.

### `sources/multimedia/ffmpeg/libavcodec/ohdec.c`
- **Purpose:** Async OpenHarmony video decoder wrapper for H.264/HEVC.
- **Important symbols/config:** `OHCodecDecContext`, callback handlers (`onError`, `onNeedInputBuffer`, `onNewOutputBuffer`, `onStreamChanged`), FIFO queues + mutex/cond pairs, `dec_ref` refstruct lifetime management for hardware frames.
- **Dependencies:** OpenHarmony decoder APIs, FFmpeg decode helpers, hwcontext (`AV_PIX_FMT_OHCODEC`), pthread helpers.
- **Integration role:** Implements `ff_h264_oh_decoder` / `ff_hevc_oh_decoder` via macros, including HW config and Annex-B BSF wiring.
- **Risks:** Strict lock ordering requirement (input mutex before output mutex) is critical; async callbacks + flush/reset paths are race-prone; robust handling depends on stream-change callback arriving correctly.
- **Study notes:** Focus on buffer ownership path (`oh_decode_wrap_hw_buffer` + `oh_buffer_release`) and EOF/flush state transitions.

### `sources/multimedia/ffmpeg/libavcodec/ohenc.c`
- **Purpose:** Async OpenHarmony video encoder wrapper for H.264/HEVC with software-buffer and native-window hardware paths.
- **Important symbols/config:** `OHCodecEncContext`, callback-driven input/output FIFOs, `bitrate_mode` option, `native_window` export when input format is `AV_PIX_FMT_OHCODEC`, extradata accumulation/packetization logic.
- **Dependencies:** OpenHarmony encoder + native window APIs, FFmpeg encode helpers/hwdevice APIs.
- **Integration role:** Implements `ff_h264_oh_encoder` / `ff_hevc_oh_encoder` with shared option class and OH hardware config.
- **Risks:** In SW path, pushed `attr.size` uses buffer capacity (`n`) rather than copied payload extent, which may transmit padding/garbage bytes depending on backend expectations; async queue/state handling has similar race concerns as decoder.
- **Study notes:** Verify packet/extradata semantics against muxers (`GLOBAL_HEADER` vs in-band) and audit HW path constraints (export-only native window model).

### `sources/multimedia/ffmpeg/libavcodec/omx.c`
- **Purpose:** OpenMAX IL video encoders (`mpeg4_omx`, `h264_omx`) with dynamic library loading and callback-driven buffer exchange.
- **Important symbols/config:** `OMXContext` dlopen/dlsym loader, `OMXCodecContext` state/buffer pools, OMX callbacks (`event_handler`, `empty_buffer_done`, `fill_buffer_done`), component/port setup, zerocopy option.
- **Dependencies:** OpenMAX IL headers/libraries, pthreads, FFmpeg image/option/codec infrastructure.
- **Integration role:** Legacy hardware encoder backend; initialized via role/component discovery and state-machine transitions (Loaded→Idle→Executing).
- **Risks:** Marked deprecated at runtime; complex async state transitions can deadlock/fail with generic `AVERROR_UNKNOWN`; zerocopy ownership (`pAppPrivate`/`pOutputPortPrivate`) is delicate.
- **Study notes:** Track cleanup path carefully (`cleanup()` waits, frees buffers, state rollback) and extradata assembly behavior for global headers.

### `sources/multimedia/ffmpeg/libavcodec/on2avc.c`
- **Purpose:** Decoder implementation for On2 AVC audio (`AV_CODEC_ID_ON2AVC`), including bitstream parsing, codebook decoding, stereo MS handling, and inverse transforms/windowing.
- **Important symbols/config:** `On2AVCContext`; band/scalefactor decode (`on2avc_decode_band_types/scales`); spectral decode (`on2avc_decode_quads/pairs`); transform pipeline (`mdct*`, `fft*`, `wtf_40/wtf_44`), overlap-add reconstruction.
- **Dependencies:** `on2avcdata.h` tables/codebooks/windows, FFmpeg bitstream/VLC/transform/float DSP modules.
- **Integration role:** Standalone software decoder registered as `ff_on2avc_decoder`.
- **Risks:** Stereo path explicitly warned as weak (“patch welcome”); many custom transform stages/tables are numerically sensitive; malformed bitstreams can hit complex edge cases despite validation checks.
- **Study notes:** Start with `on2avc_decode_subframe()` control flow, then follow window-type branches into reconstruction paths (`WINDOW_TYPE_*`, extended modes).

### `sources/multimedia/ffmpeg/libavcodec/on2avcdata.h`
- **Purpose:** Declarations for On2AVC static data tables and mode metadata.
- **Important symbols/config:** `On2AVCMode`, `ON2AVC_MAX_BANDS`, `ON2AVC_ESC_CB`, externs for mode tables, VLC tables, window functions, twiddle/combination tables.
- **Dependencies:** Consumed by `on2avc.c`.
- **Integration role:** Central data contract separating large static decode tables from algorithm code.
- **Risks:** Any mismatch between declared table sizes and definitions can corrupt decode math.
- **Study notes:** Pair this with the corresponding data-definition source to understand transform constants and mode band boundaries.

### `sources/multimedia/ffmpeg/libavcodec/options.c`
- **Purpose:** Core `AVCodecContext` option/class/default initialization and teardown logic for all codecs.
- **Important symbols/config:** `av_codec_context_class`, `init_context_defaults()`, `avcodec_alloc_context3()`, `avcodec_free_context()`, codec child option traversal, subtitle rect option class.
- **Dependencies:** AVOption system, codec registry iteration (`av_codec_iterate`), `FFCodec` defaults table, libavutil helpers.
- **Integration role:** Global construction path that allocates codec private data, assigns `priv_class`, applies generic defaults and codec-specific `FFCodecDefault` key/value pairs.
- **Risks:** Uses `av_assert0(ret >= 0)` while applying codec defaults; invalid default keys/values can hard-abort in debug/assert-enabled builds.
- **Study notes:** This file explains how per-codec `options[]` and `defaults[]` (like NVENC/OH/OMX files) become active on every new `AVCodecContext`.

