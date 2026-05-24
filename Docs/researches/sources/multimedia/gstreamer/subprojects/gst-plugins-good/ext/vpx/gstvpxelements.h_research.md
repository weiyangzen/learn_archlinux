# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvpxelements.h

Source group: `group-024961-b1bb0439425a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/GstVP8Enc.prs`
- **Purpose:** GStreamer preset file for `GstVP8Enc` with a low-latency “Realtime” profile.
- **Key config:** `deadline=1` (realtime), `cpu-used=4` (speed bias), `lag-in-frames=0` (no lookahead).
- **Dependencies:** GStreamer preset system (`GST_PRESET_PATH`/preset install path).
- **Integration role:** Lets users apply a known encoder tuning without setting properties manually.
- **Risks/study notes:** Speed/latency optimized; likely quality tradeoff versus default “good quality” settings.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvp8dec.c`
- **Purpose:** VP8-specific decoder element implementation on top of shared `GstVPXDec`.
- **Key symbols/config:** `gst_vp8_dec_set_default_format()` forces I420 output; `handle_resolution_change()` renegotiates on size changes; `get_needs_sync_point()` returns `FALSE`.
- **Dependencies:** `GstVPXDec` base class, libvpx VP8 decoder iface (`vpx_codec_vp8_dx_algo`), GStreamer video decoder APIs.
- **Integration role:** Binds VP8 caps/templates and codec algorithm to the generic decode pipeline.
- **Risks/study notes:** Output format is fixed to I420; no VP8 high-bit-depth/colorspace branching here.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvp8dec.h`
- **Purpose:** Declares final type `GstVP8Dec` deriving from `GstVPXDec`.
- **Key symbols/config:** `G_DECLARE_FINAL_TYPE (GstVP8Dec, ...)`; compile-gated by `HAVE_VP8_DECODER`.
- **Dependencies:** `gstvpxdec.h`, libvpx decoder headers.
- **Integration role:** Type boundary for VP8 decoder class registration and casting.
- **Risks/study notes:** `#undef HAVE_CONFIG_H` workaround indicates header macro collision risk with libvpx headers.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvp8enc.c`
- **Purpose:** VP8-specific encoder element on top of shared `GstVPXEnc`.
- **Key symbols/config:** `GstVP8EncUserData` tracks frame image/invisible buffers/temporal metadata; `pre_push()` emits invisible frames and sets granulepos via `_to_granulepos()`; `preflight_buffer()` injects `GstVP8Meta`.
- **Dependencies:** `GstVPXEnc` base class, libvpx VP8 encoder controls, GStreamer tag/video/meta systems.
- **Integration role:** Adds VP8 container/header behavior (Ogg stream headers, Vorbis comments), temporal-layer metadata, and invisible-frame handling.
- **Risks/study notes:** Complex frame/user-data lifetime and invisible-frame sequencing are regression-prone areas.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvp8enc.h`
- **Purpose:** Declares final type `GstVP8Enc` deriving from `GstVPXEnc`.
- **Key symbols/config:** Adds `keyframe_distance` state.
- **Dependencies:** `gstvpxenc.h`; gated by `HAVE_VP8_ENCODER`.
- **Integration role:** Minimal VP8-specific extension surface for encoder state.
- **Risks/study notes:** Small header; behavior mostly lives in `gstvp8enc.c` and base class.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvp8utils.c`
- **Purpose:** Maps libvpx error codes to readable strings.
- **Key symbols/config:** `gst_vpx_error_name(vpx_codec_err_t)`.
- **Dependencies:** libvpx codec enums.
- **Integration role:** Shared diagnostics utility for encoder/decoder logging.
- **Risks/study notes:** Unknown/new libvpx codes fall back to `"unknown"`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvp8utils.h`
- **Purpose:** Public declaration for `gst_vpx_error_name`.
- **Key symbols/config:** Function prototype and `G_BEGIN_DECLS`.
- **Dependencies:** GStreamer + libvpx types.
- **Integration role:** Included by most VPX source files for consistent error reporting.
- **Risks/study notes:** Very stable, low-complexity surface.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvp9dec.c`
- **Purpose:** VP9-specific decoder element using `GstVPXDec`.
- **Key symbols/config:** Dynamic src caps (`8-bit` vs `highbitdepth` via `vpx_codec_get_caps`); rich `img->fmt` to `GstVideoFormat` mapping; `get_needs_sync_point()` returns `TRUE`.
- **Dependencies:** `gstvpxcompat.h` image-format enum, libvpx VP9 decoder iface, GStreamer video decoder APIs.
- **Integration role:** Enables VP9 profiles/formats including 10/12-bit and GBR/YUV variants when supported.
- **Risks/study notes:** Unsupported formats (I440/I44016) explicitly error/warn; stream info uses input caps due `peek_stream_info` limitations.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvp9dec.h`
- **Purpose:** Declares final type `GstVP9Dec`.
- **Key symbols/config:** `G_DECLARE_FINAL_TYPE (GstVP9Dec, ...)`; compile-gated by `HAVE_VP9_DECODER`.
- **Dependencies:** `gstvpxdec.h`, libvpx decoder headers.
- **Integration role:** Type registration/casting surface for VP9 decoder.
- **Risks/study notes:** Same `HAVE_CONFIG_H` undef workaround as other VPX headers.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvp9enc.c`
- **Purpose:** VP9-specific encoder extension over `GstVPXEnc`.
- **Key symbols/config:** VP9 properties (`tile-columns`, `tile-rows`, `row-mt`, `aq-mode`, `frame-parallel-decoding`); `configure_encoder()` sets color space/range and VP9 controls; high-bit-depth/YUV format mapping in `set_image_format()`.
- **Dependencies:** libvpx VP9 encoder controls, `gstvpxenums.h` (`GstVPXAQ`), shared base encoder.
- **Integration role:** Exposes VP9 tuning controls and VP9-specific encoder initialization behavior.
- **Risks/study notes:** Runtime control calls can fail softly (warnings only); verify behavior across libvpx versions for row-mt/AQ support.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvp9enc.h`
- **Purpose:** Declares final type `GstVP9Enc` and VP9-specific fields.
- **Key symbols/config:** Fields for tiles, optional `row_mt`, `aq_mode`, `frame_parallel_decoding`.
- **Dependencies:** `gstvpxenc.h`, `GstVPXAQ`.
- **Integration role:** Stores per-instance VP9 options surfaced as GObject properties.
- **Risks/study notes:** `row_mt` field is conditionally compiled; check consistency with `.c` usage against target libvpx headers.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvpxcompat.h`
- **Purpose:** Compatibility shim with local `gst_vpx_img_fmt_t` enum and logging macros.
- **Key symbols/config:** `GST_VPX_IMG_FMT_*` constants; `GST_VPX_ENC_WARN`/`GST_VPX_DEC_WARN`.
- **Dependencies:** GStreamer logging + `gst_vpx_error_name`.
- **Integration role:** Decouples plugin code from direct libvpx enum assumptions and centralizes warning format.
- **Risks/study notes:** Enum parity with libvpx must stay aligned for format mapping correctness.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvpxdec.c`
- **Purpose:** Shared VPX decoder base class (VP8/VP9) implementing lifecycle, decode loop, allocation, and post-processing controls.
- **Key symbols/config:** Properties (`post-processing`, flags, deblocking/noise, `threads`); `open_codec()`, `handle_frame()`, custom frame-buffer callbacks, zero-copy-ish path via `fb_priv` + `GstVideoMeta`.
- **Dependencies:** `GstVideoDecoder`, libvpx decoder API, subclass virtual hooks (`set_stream_info`, format negotiation, sync-point policy).
- **Integration role:** Core decode engine reused by `vp8dec` and `vp9dec`.
- **Risks/study notes:** Memory/buffer ownership around frame-buffer callbacks and `safe_remap` is subtle; sync-point recovery behavior is important for corrupt streams.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvpxdec.h`
- **Purpose:** Declares `GstVPXDec` struct/class and decoder virtual interface.
- **Key symbols/config:** Decoder state/properties fields; virtuals for codec open, tags, stream info, format mapping, resolution handling, sync-point needs.
- **Dependencies:** GStreamer video decoder + libvpx decoder types.
- **Integration role:** Contract that codec-specific decoders implement/override.
- **Risks/study notes:** Macro `GST_IS_VPX_DEC_CLASS` appears to reference `klass` incorrectly; worth verifying compile/use sites.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvpxelement.c`
- **Purpose:** One-time VPX plugin element initialization helper.
- **Key symbols/config:** `vpx_element_init()` registers custom meta `"GstVP8Meta"` with `g_once_init`.
- **Dependencies:** GStreamer custom meta APIs.
- **Integration role:** Called during element registration to ensure VP8 temporal metadata type exists.
- **Risks/study notes:** Global one-time init is straightforward; low risk.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvpxelements.h`
- **Purpose:** Declarations for shared init and per-element registration symbols.
- **Key symbols/config:** `vpx_element_init()`, `GST_ELEMENT_REGISTER_DECLARE(vp8dec/vp8enc/vp9dec/vp9enc)`.
- **Dependencies:** GStreamer plugin registration macros.
- **Integration role:** Common include for plugin entrypoint and element implementation files.
- **Risks/study notes:** Pure declaration header.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvpxenc.c`
- **Purpose:** Shared VPX encoder base class (VP8/VP9) with large property surface, libvpx config/control wiring, frame encode loop, multipass handling, temporal scalability plumbing.
- **Key symbols/config:** Extensive GObject props mirroring `vpx_codec_enc_cfg_t` + VP8 controls; `set_format()` initializes codec and output caps; `handle_frame()` maps buffer->`vpx_image_t` and encodes; `process()` drains libvpx packets and matches by PTS; `drain()` flushes and writes first-pass stats cache.
- **Dependencies:** `GstVideoEncoder`, libvpx encoder/control APIs, subclass virtuals (`get_algo`, `set_image_format`, `configure_encoder`, temporal hooks).
- **Integration role:** Central encode engine used by both `vp8enc` and `vp9enc`.
- **Risks/study notes:** High-complexity concurrency (`encoder_lock`), PTS monotonic enforcement, temporal-layer arrays, and multipass cache I/O are key audit points.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvpxenc.h`
- **Purpose:** Declares `GstVPXEnc` state and `GstVPXEncClass` virtual API.
- **Key symbols/config:** Full encoder config/state fields, lock, multipass and temporal-layer arrays, hook methods for codec-specific behavior.
- **Dependencies:** GStreamer video encoder + libvpx encoder headers + compat enums.
- **Integration role:** Base-class contract and shared state container for VP8/VP9 encoders.
- **Risks/study notes:** Virtual API breadth means subclass omissions/mismatches can create subtle runtime behavior differences.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/gstvpxenums.h`
- **Purpose:** Defines plugin API enum `GstVPXAQ` (VPX adaptive quantization modes).
- **Key symbols/config:** `GST_VPX_AQ_OFF ... GST_VPX_AQ_LOOKAHEAD`.
- **Dependencies:** Consumed by VP9 encoder property `aq-mode`.
- **Integration role:** Stable enum layer between GObject properties and libvpx AQ controls.
- **Risks/study notes:** Enum values must remain aligned with expected libvpx control values.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/meson.build`
- **Purpose:** Build logic for the `gstvpx` plugin.
- **Key symbols/config:** Feature probing for VP8/VP9 enc/dec interfaces; defines `HAVE_VP*_ENCODER/DECODER`; enforces `vpx >= 1.7.0`; sets `HAVE_VPX_1_8`; generates enum types; installs `GstVP8Enc.prs`.
- **Dependencies:** Meson, libvpx dependency, GStreamer base/tag/video deps, gnome `mkenums`.
- **Integration role:** Controls which elements compile/register based on libvpx capabilities.
- **Risks/study notes:** Internal-vs-external libvpx probing paths differ; feature misdetection would directly alter built element set.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/vpx/plugin.c`
- **Purpose:** GStreamer plugin entrypoint and element registration.
- **Key symbols/config:** `plugin_init()` conditionally registers `vp8dec`, `vp8enc`, `vp9dec`, `vp9enc` based on compile defines; `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** `gstvpxelements.h` and compile-time `HAVE_*` flags from Meson.
- **Integration role:** Final runtime exposure layer for available VPX elements.
- **Risks/study notes:** Return value uses OR-ed registration results; availability is strictly build-feature dependent.

