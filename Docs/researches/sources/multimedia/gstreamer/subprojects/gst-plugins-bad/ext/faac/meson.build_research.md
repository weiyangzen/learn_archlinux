# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/faac/meson.build

Source group: `group-024266-293d30717a02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/faac/gstfaac.c`

**Purpose**
- Implements `faac`, a `GstAudioEncoder` element that encodes raw PCM to AAC (MPEG-2/4), outputting `audio/mpeg` in `adts` or `raw` stream format.

**Important symbols / configuration**
- Pad caps:
  - `SRC_CAPS` advertises AAC output capabilities (`mpegversion` 2/4, 1..6 channels, fixed sample-rate set, profiles, framed output).
  - `gst_faac_enc_generate_sink_caps()` builds sink caps for `audio/x-raw`, interleaved S16, valid AAC channel masks for 1..6 channels.
- GObject properties:
  - `quality`, `bitrate`, `rate-control` (`VBR`/`ABR`), `tns`, `midside`, `shortctl`.
  - Defaults via `FAAC_DEFAULT_*`.
- Core lifecycle/data path:
  - `gst_faac_set_format()` selects FAAC input format + configures encoder/output caps.
  - `gst_faac_negotiate()` inspects downstream allowed caps to choose stream format/profile/mpegversion.
  - `gst_faac_open_encoder()` calls FAAC API, sets encoder config, enforces max per-channel bitrate bound.
  - `gst_faac_handle_frame()` reorders channels to AAC canonical order, calls `faacEncEncode`, pushes frames, handles flush behavior.
  - `GST_PLUGIN_DEFINE(...)` registers plugin.

**Dependencies**
- GStreamer core/audio/tag/pbutils (`GstAudioEncoder`, caps/tag handling, AAC codec-utils).
- External `libfaac` (`faacEncOpen`, `faacEncSetConfiguration`, `faacEncEncode`, etc.).
- GLib/GObject type/property system.

**Integration role**
- Sits in audio encoding pipelines after raw-audio conversion and before mux/payloader.
- Negotiates output AAC details from downstream constraints, then publishes final source caps (including `codec_data` for raw MPEG-4 AAC).

**Risks / edge cases**
- Sink caps only advertise S16 input, while `set_format()` contains logic for 24/32/float; those paths may be unreachable through declared caps.
- Negotiation reads only the first allowed-caps structure; multi-structure preferences may be ignored.
- Runtime property changes are lock-protected in setters/getters, but encode/config path does not dynamically reconfigure immediately.
- Uses fixed channel-position table up to 6 channels only.
- Potential integer narrowing: FAAC sample/byte values originate as `gulong` but stored as `gint` fields.
- On flush (`in_buf == NULL`), encoder is recreated; behavior depends on downstream/base-class flush timing.

**Study notes**
- Good reference for `GstAudioEncoder` contract: `set_format` + `handle_frame` + `finish_frame`.
- Shows practical AAC caps construction, including MPEG-4 codec-data and profile/level annotation via `gst_codec_utils_aac_caps_set_level_and_profile()`.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/faac/gstfaac.h`

**Purpose**
- Declares the `GstFaac` element type, class, instance fields, and plugin registration hooks.

**Important symbols / configuration**
- Type macros: `GST_TYPE_FAAC`, `GST_FAAC(...)`, `GST_IS_FAAC(...)`, etc.
- `struct _GstFaac` stores:
  - Input format/state (`format`, `samples`, `bytes`).
  - Negotiated output (`mpegversion`, `outputformat`).
  - Property-backed config (`bitrate`, `profile`, `quality`, `brtype`, `shortctl`, `tns`, `midside`).
  - FAAC handle (`faacEncHandle handle`).
- Exports `gst_faac_get_type()` and `GST_ELEMENT_REGISTER_DECLARE(faac)`.

**Dependencies**
- GStreamer (`gst.h`, `gstaudioencoder.h`) and FAAC C API (`faac.h`).

**Integration role**
- Bridges GStreamer object model with FAAC encoder state; this is the shared ABI between class init/runtime logic in `gstfaac.c` and plugin loader.

**Risks / edge cases**
- Several runtime/state fields are `gint` even where FAAC APIs use wider integral types; worth auditing for overflow on unusual configs.
- State mutability is centralized in C file; header itself is straightforward and minimal.

**Study notes**
- Useful map of persistent encoder state and what is negotiated vs user-configured.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/faac/meson.build`

**Purpose**
- Build-system wiring for the FAAC plugin module in `gst-plugins-bad`.

**Important symbols / configuration**
- Declares sources/headers and exports them into `plugin_sources` for docs/introspection metadata.
- Detects FAAC:
  - `cc.find_library('faac', required : get_option('faac'))`
  - `cc.has_header_symbol('faac.h', 'faacEncOpen')`
- Guard:
  - If option `faac` is explicitly enabled but header check fails, hard error.
- Build target:
  - `library('gstfaac', ...)` with deps: `gstaudio_dep`, `gstpbutils_dep`, `gsttag_dep`, `faac_dep`.
  - Installs into `plugins_install_dir`.

**Dependencies**
- Meson options (`get_option('faac')`) and compiler checks.
- GStreamer dependency objects provided by parent build.

**Integration role**
- Controls whether FAAC plugin is compiled/installed, based on system library + headers and user option policy.

**Risks / edge cases**
- Library/header split detection can pass/fail asymmetrically on misconfigured sysroots; explicit enabled mode catches this with an error.
- Plugin silently omitted when FAAC not found and option not forced, which may surprise packagers if logs aren’t reviewed.

**Study notes**
- Clear example of optional plugin gating with strict failure only when explicitly requested.

