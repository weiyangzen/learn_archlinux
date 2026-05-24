# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openjpeg/gstopenjpegdec.h

Source group: `group-024304-b396b6837b86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openjpeg/gstopenjpeg.c`
- **Purpose:** Plugin entrypoint; registers `openjpegdec` and `openjpegenc` elements and declares plugin metadata.
- **Important symbols/config:** `plugin_init()`, `GST_ELEMENT_REGISTER(openjpegdec/openjpegenc)`, `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** Core GStreamer plugin API plus local decoder/encoder registration headers.
- **Integration role:** Bridge file that makes both elements discoverable by GStreamer at runtime.
- **Risks:** `ret |= ...` means plugin init succeeds if either registration succeeds; partial registration may be treated as success.
- **Study notes:** Check whether GStreamer’s registration macro semantics already guarantee hard-fail handling, otherwise `&&`-style aggregation may be safer.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openjpeg/gstopenjpeg.h`
- **Purpose:** Shared OpenJPEG error/message definitions used by encoder and decoder async paths.
- **Important symbols/config:** `OpenJPEGErrorCode`, `GstOpenJPEGCodecMessage` (`frame`, input/output buffers, stripe index, error code, `direct`, `last_subframe`).
- **Dependencies:** `openjpeg.h`, GStreamer codec frame/buffer types.
- **Integration role:** Common ABI between worker callbacks and streaming thread completion logic.
- **Risks:** Message struct lifecycle is manual and cross-thread; ownership mistakes can cause leaks/UAF.
- **Study notes:** Track where each field is written/read (`direct`, `last_subframe`) to understand subframe/EOS behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openjpeg/gstopenjpegdec.c`
- **Purpose:** JPEG2000 decoder element implementation (`GstVideoDecoder`) with single-thread and stripe/subframe asynchronous decode modes.
- **Important symbols/config:**
  - Properties: `max-threads` (OpenJPEG internal threads), `max-slice-threads` (plugin worker threads for striped decode).
  - Caps: sink supports `image/x-j2c`, `image/x-jpc`, `image/jp2`, `image/x-jpc-striped`; src advertises ARGB/AYUV/planar YUV/GRAY formats including 10/16-bit variants.
  - Core flow: `set_format` -> select codec/sampling/striping -> `handle_frame` -> decode (`*_single` or `*_multiple`) -> `finish_subframe/frame`.
  - Conversion funcs: large `fill_frame_*` family maps `opj_image_t` components into negotiated `GstVideoFrame`.
  - Async infra: `GQueue messages`, cond/mutexes, pad task loop (`gst_openjpeg_dec_loop`), drain/flush handling.
  - OpenJPEG stream adapters: `read_fn/skip_fn/seek_fn` over mapped `GstBuffer`.
- **Dependencies:** GStreamer video decoder API, `gstjpeg2000sampling` helpers, libopenjp2 decoder/stream API, GLib threading primitives.
- **Integration role:** Consumes parsed JPEG2000 codestreams (including striped subframes) and outputs raw video for downstream converters/sinks.
- **Risks:**
  - Complex lock choreography (`STREAM_LOCK`, `decoding_lock`, `messages_lock`, drain lock) is deadlock-prone under state changes/flush.
  - Mixed atomic/non-atomic thread counters (`max_*` vs `available_threads`) increase race-risk.
  - Several format fallbacks map non-native layouts into ARGB/AYUV(64); channel/alpha assumptions can be surprising.
  - `image/x-j2c` path strips first 8 bytes (`jp2c` box header assumption); malformed upstream caps/data pairing can fail decode.
  - Error paths emit EOS on decode failure; may terminate pipeline aggressively.
- **Study notes:** Focus review on `gst_openjpeg_dec_decode_frame_multiple`, `gst_openjpeg_dec_loop`, and `gst_openjpeg_dec_negotiate` for correctness under striped low-latency pipelines.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openjpeg/gstopenjpegdec.h`
- **Purpose:** Decoder type declaration and private instance state layout.
- **Important symbols/config:** `GstOpenJPEGDec` fields for codec state, negotiated caps state, threading/queue/drain controls, function pointers `fill_frame` and `decode_frame`.
- **Dependencies:** GStreamer video API, JPEG2000 sampling parser types, shared `gstopenjpeg.h`.
- **Integration role:** Declares internal contract used by `gstopenjpegdec.c` and plugin registration.
- **Risks:** Macro typo: `GST_IS_OPENJPEG_DEC_CLASS(obj)` uses `klass` identifier internally, which is inconsistent and error-prone.
- **Study notes:** Field comments are partially stale (`max_slice_threads` description); align docs with runtime behavior before refactors.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openjpeg/gstopenjpegenc.c`
- **Purpose:** JPEG2000 encoder element implementation (`GstVideoEncoder`) with configurable OpenJPEG parameters and optional striped low-latency output.
- **Important symbols/config:**
  - Properties: `num-layers`, `num-resolutions`, `progression-order`, tile offsets/sizes, `num-stripes`, `num-threads`.
  - Caps strategy: in stripe mode forces `image/x-jpc-striped`; otherwise negotiates among `image/jp2` / `image/x-j2c` / `image/x-jpc`.
  - Format mapping: `fill_image_*` functions convert input `GstVideoFrame` into `opj_image_t` per stripe/component layout.
  - Async encode path: `gst_openjpeg_enc_encode_frame_multiple` schedules stripe workers via `gst_object_call_async`; queue/cond used to collect results.
  - OpenJPEG write stream over growable memory buffer (`MemStream`, `write_fn`, `skip_fn`, `seek_fn`).
  - J2C packaging: optional 8-byte `jp2c` box header prepended when `is_jp2c`.
- **Dependencies:** GStreamer video encoder API, `gstjpeg2000sampling` helpers, libopenjp2 encoder/stream API, `libm` (`log`).
- **Integration role:** Converts raw video into JPEG2000 codestreams, optionally as subframes/stripes for lower latency downstream decode.
- **Risks:**
  - `gst_openjpeg_enc_fill_image` leaks `comps` on `opj_image_create` failure.
  - `numresolution` is reduced dynamically in subframe mode and not obviously restored per-frame; can alter later quality/structure.
  - Thread count is user-controlled and not CPU-capped; oversubscription possible.
  - Async ordering assumes deterministic stripe completion handling; shutdown/flush races require careful validation.
- **Study notes:** Validate stripe-mode interoperability with `jpeg2000parse`/`openjpegdec` and verify per-stripe caps fields (`stripe-height`, `num-stripes`) across renegotiation.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openjpeg/gstopenjpegenc.h`
- **Purpose:** Encoder type declaration and private instance state.
- **Important symbols/config:** `GstOpenJPEGEnc` fields for input/output states, codec format flags, function pointers (`fill_image`, `encode_frame`), OpenJPEG params, message queue/cond, error state.
- **Dependencies:** GStreamer video API and shared `gstopenjpeg.h`.
- **Integration role:** Structural contract backing `gstopenjpegenc.c`.
- **Risks:** Macro typo mirrors decoder header: `GST_IS_OPENJPEG_ENC_CLASS(obj)` uses `klass` internally.
- **Study notes:** `available_threads` doubles as property storage and runtime scheduler limit; worth clarifying naming/semantics.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openjpeg/meson.build`
- **Purpose:** Build wiring for the `gstopenjpeg` plugin inside `gst-plugins-bad`.
- **Important symbols/config:**
  - Source/header lists and plugin doc-source registration (`plugin_sources['openjpeg']`).
  - Dependency gate: `dependency('libopenjp2', version: '>=2.2', required: get_option('openjpeg'), default_options: ['build_codec_apps=false'])`.
  - Library target `gstopenjpeg` links `gst_dep`, `gstvideo_dep`, `gstcodecparsers_dep`, `libm`, and OpenJPEG.
- **Dependencies:** Meson option `openjpeg`, libopenjp2 >= 2.2, GStreamer core/video/codecparsers.
- **Integration role:** Conditionally compiles/installs plugin into GStreamer plugin directory when OpenJPEG is available.
- **Risks:** If dependency not found (or option disabled), plugin is silently omitted from build artifact set.
- **Study notes:** For packaging/debugging, confirm Meson option defaults and CI matrix include an OpenJPEG-enabled job.

