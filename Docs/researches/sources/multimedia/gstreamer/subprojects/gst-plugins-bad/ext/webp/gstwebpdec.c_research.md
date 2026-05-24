# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webp/gstwebpdec.c

Source group: `group-024353-a770bdb97d1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webp/gstwebp.c`
- **Purpose:** Plugin entrypoint that registers WebP decoder (`webpdec`) and encoder (`webpenc`) elements with GStreamer.
- **Important symbols/config:** `plugin_init`, `GST_PLUGIN_DEFINE(...)`, plugin name `webp`, metadata/license/package macros (`VERSION`, `GST_PACKAGE_NAME`, `GST_PACKAGE_ORIGIN`).
- **Dependencies:** Core GStreamer plugin API plus local element headers `gstwebpdec.h` / `gstwebpenc.h`.
- **Integration role:** Acts as the module-level bridge so Meson-built `gstwebp` shared object exposes both elements to the registry.
- **Risks:** `ret |= GST_ELEMENT_REGISTER(...)` can report success if only one element registers; partial registration failure may be masked.
- **Study notes:** Minimal file; behavior is almost entirely registration plumbing.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webp/gstwebpdec.c`
- **Purpose:** Implements `GstVideoDecoder`-based WebP image decoder from `image/webp` to raw RGB-family frames.
- **Important symbols/config:**
- `GstWebPDec` type registration (`G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE`).
- Sink/src pad caps: sink `image/webp`; src raw formats `{ RGB, RGBA, BGR, BGRA, ARGB, RGB16 }` (actual decode path currently selects RGB/ARGB).
- Properties: `bypass-filtering`, `no-fancy-upsampling`, `use-threads`.
- Parse state: `saw_header`, `frame_size`, RIFF/WEBP header parsing in `gst_webp_dec_parse`.
- Decode config flow: `WebPInitDecoderConfig`, `WebPGetFeatures`, `WebPDecode`.
- **Dependencies:** GStreamer video decoder base class, `GstAdapter`/`GstByteReader`, libwebp decode API.
- **Integration role:** Negotiates output caps dynamically from bitstream features, allocates output frame, decodes into externally provided Gst buffer memory, then emits finished frame.
- **Risks:**
- Strict parse/error behavior: malformed/incomplete headers can return `GST_FLOW_ERROR` (pipeline-stop behavior).
- `gst_buffer_map(...)` result is not checked before use.
- Format advertisement is broader than implemented selection logic (only RGB/ARGB chosen now).
- EOS handling drops leftover data if header not seen; acceptable but lossy on truncated streams.
- **Study notes:** Good example of packetized/non-packetized handling via segment format and decoder allocation meta negotiation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webp/gstwebpdec.h`
- **Purpose:** Public/private class definition for decoder instance/class structs and registration declaration.
- **Important symbols/config:**
- Type/check macros (`GST_TYPE_WEBP_DEC`, `GST_WEBP_DEC(...)`, etc.).
- Instance fields: codec states, header parse state, user properties, `WEBP_CSP_MODE`, `WebPDecoderConfig`.
- `GST_ELEMENT_REGISTER_DECLARE (webpdec)`.
- **Dependencies:** GStreamer core/video/base utility headers and libwebp decode header.
- **Integration role:** Contract shared between decoder implementation and plugin registration unit.
- **Risks:** Struct exposes many mutable fields directly; correctness relies on disciplined lifecycle handling in `.c`.
- **Study notes:** Confirms decoder is stateful per-frame and per-stream (not stateless utility wrapper).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webp/gstwebpenc.c`
- **Purpose:** Implements `GstVideoEncoder`-based WebP encoder for still images and animated WebP output.
- **Important symbols/config:**
- Properties: `lossless`, `quality` (0..100), `speed`/method (0..6), `preset` enum, plus animation controls (`animated`, `animation-loops`, `animation-background-color`).
- Pad caps: sink raw `{ I420, YV12, RGB, RGBA }`; src `image/webp` with frame-size/framerate constraints.
- Core paths: `gst_webp_enc_start` configures `WebPConfig`; `gst_webp_enc_handle_frame` maps input and imports YUV/RGB data; still mode uses `WebPEncode`; animated mode uses `WebPAnimEncoderAdd`; `finish` assembles/pushes final animation blob.
- **Dependencies:** GStreamer video encoder/meta APIs, libwebp encode API, libwebpmux (animation/mux support).
- **Integration role:** Converts raw video frames to WebP, and in animated mode buffers frames until `finish`, then emits one assembled WebP animation.
- **Risks:**
- Animation timestamp math casts nanosecond-based `pts/duration` to `int` milliseconds; overflow/invalid `PTS` edge cases are possible.
- In animated mode, output is pushed directly in `finish` via `gst_pad_push`, differing from per-frame `finish_frame` flow.
- Enum typo (`GST_WEBP_PREET_TEXT`) is cosmetic but worth cleanup.
- **Study notes:** `animated` behavior is stream-finalization dependent; downstream expectations differ from one-frame-in/one-frame-out encoding.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webp/gstwebpenc.h`
- **Purpose:** Encoder type declaration and instance layout for configuration/runtime state.
- **Important symbols/config:**
- Type/check macros (`GST_TYPE_WEBP_ENC`, `GST_WEBP_ENC(...)`, etc.).
- Instance fields include user-config properties, format flags (`use_argb`, `rgb_format`), animation encoder handle/state, and libwebp encode structs (`WebPConfig`, `WebPPicture`, `WebPMemoryWriter`).
- `GST_ELEMENT_REGISTER_DECLARE (webpenc)`.
- **Dependencies:** GStreamer video headers + libwebp encode/mux headers.
- **Integration role:** Shared structural contract for encoder implementation and registration.
- **Risks:** Lifetime-sensitive pointers/structs (`anim_enc`, picture/writer buffers) require strict cleanup sequencing.
- **Study notes:** Reveals dual-mode design (still vs animation) explicitly in object state.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webp/meson.build`
- **Purpose:** Build-system definition for the WebP plugin shared library in `gst-plugins-bad`.
- **Important symbols/config:**
- Source/header lists and doc-source aggregation into `plugin_sources`.
- Dependency gates: `libwebp >= 0.2.1` and `libwebpmux >= 0.2.1`, both controlled by Meson option `webp`.
- Build target: `library('gstwebp', ...)` with `gstvideo_dep`, plugin install dir wiring.
- **Dependencies:** Meson, GStreamer build vars (`gst_plugins_bad_args`, `configinc`, `plugins_install_dir`, `gstvideo_dep`), system libwebp/libwebpmux.
- **Integration role:** Conditionally enables plugin compilation/install only when both required external libs are found.
- **Risks:** Missing either dep silently disables plugin build path (expected, but can surprise packagers without explicit feature summary).
- **Study notes:** `webpmux` is mandatory here, matching encoder animation support needs.

