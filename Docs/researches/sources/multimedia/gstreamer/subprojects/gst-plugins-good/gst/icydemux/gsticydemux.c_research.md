# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/icydemux/gsticydemux.c

Source group: `group-024990-5eac22e9331b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/icydemux/gsticydemux.c`

**Purpose**
- Implements `icydemux`, a GStreamer element that strips ICY metadata blocks from a stream and emits parsed tags (`StreamTitle`, `StreamUrl`) while forwarding raw media payload.
- Performs payload type detection (typefind) before exposing a source pad/caps.

**Important symbols / behavior**
- Registration/type: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE`, `GST_PLUGIN_DEFINE`.
- Pads:
  - Sink template: `application/x-icy` with required `metadata-interval`.
  - Src template: `ANY`, created dynamically (`GST_PAD_SOMETIMES`) after typefind.
- Core state fields used: `meta_interval`, `remaining`, `meta_remaining`, `typefinding`, `src_caps`, `cached_tags`, `cached_events`, `meta_adapter`, `typefind_buf`, `content_type`.
- Main data path:
  - `gst_icydemux_chain()` slices incoming buffers by ICY framing rules.
  - `gst_icydemux_typefind_or_forward()` accumulates data, typefinds, adds src pad, then forwards payload.
  - `gst_icydemux_parse_and_send_tags()` parses metadata text and emits tag events.
- Event handling:
  - `CAPS` event initializes `metadata-interval` via `gst_icydemux_sink_setcaps`.
  - During typefinding, non-sticky events are cached and replayed after src pad creation.
- Config/constants:
  - `ICY_TYPE_FIND_MAX_SIZE` = 40 KiB typefind buffer ceiling.
  - Tag decoding uses env vars: `GST_ICY_TAG_ENCODING`, fallback `GST_TAG_ENCODING`.
  - Upstream content-type shortcut supports `"video/nsv"` only.

**Dependencies**
- GStreamer core (`gst/gst.h`), tags (`gst/tag/tag.h`), adapter/typefind helper APIs.
- GLib utilities (`g_strsplit`, `g_ascii_strncasecmp`, lists, memory helpers).

**Integration role**
- Sits after HTTP/radio source (typically with `iradio-mode=true`) and before actual demux/decoder.
- Converts ICY-framed transport into normal media stream plus GStreamer tag events.

**Risks / edge cases**
- Fails with `GST_FLOW_NOT_NEGOTIATED` if `metadata-interval` caps are missing.
- Typefind failure after 40 KiB returns stream error (`TYPE_NOT_FOUND`).
- Metadata parser is simple (`g_strsplit` on `\"';\"`) and may be brittle with malformed/nonstandard ICY fields.
- Forces buffer offsets (non-zero set to `GST_BUFFER_OFFSET_NONE`), which may affect downstream components relying on offsets.

**Study notes**
- Treat it as a small state machine over `remaining`/`meta_remaining` plus a pre-roll typefind phase.
- Reset semantics are important: `gst_icydemux_reset()` is called in `dispose` and on `PAUSED->READY`.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/icydemux/gsticydemux.h`

**Purpose**
- Declares `GstICYDemux` element type, class, and internal instance fields used by the `.c` implementation.

**Important symbols / configuration**
- Type macros: `GST_TYPE_ICYDEMUX`, `GST_ICYDEMUX(...)`, class/type checks.
- Struct fields define runtime state:
  - Pads: `sinkpad`, `srcpad`
  - ICY framing counters: `meta_interval`, `remaining`, `meta_remaining`
  - Payload/typefind/tag/event caches: `src_caps`, `typefinding`, `cached_tags`, `cached_events`, `meta_adapter`, `typefind_buf`
  - Optional upstream hint: `content_type`
- Public declarations: `gst_icydemux_get_type()`, `GST_ELEMENT_REGISTER_DECLARE(icydemux)`.

**Dependencies**
- Requires GStreamer core plus base helpers (`gstadapter`, `gsttypefindhelper`).

**Integration role**
- Internal plugin ABI boundary for this element; consumed by module source and build system, not a broad external API.

**Risks / study notes**
- Field-level mutability is high; correctness depends on strict reset/lifecycle discipline in implementation.
- Good map for tracing control flow in `.c` (especially typefinding and metadata parsing phases).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/icydemux/meson.build`

**Purpose**
- Defines build/install wiring for the `icydemux` plugin library in `gst-plugins-good`.

**Important symbols / configuration**
- Source/header lists: `icydemux_sources`, `icydemux_headers`.
- Documentation mapping: populates `plugin_sources['icydemux']` with full paths.
- Feature gate: `if get_option('icydemux').disabled() subdir_done()`.
- Library target:
  - Name: `gsticydemux`
  - Dependencies: `gst_dep`, `gstbase_dep`, `gsttag_dep`, `zlib_dep`
  - Install enabled into `plugins_install_dir`.

**Dependencies**
- Meson project-wide variables (`gst_plugins_good_args`, include dirs, dependency objects, plugin aggregation lists).

**Integration role**
- Hooks `icydemux` into the shared plugin build and installation pipeline for GStreamer good plugins.

**Risks / study notes**
- Build presence is option-controlled; runtime availability depends on Meson feature selection.
- `zlib_dep` is linked though not visible in this file’s C code snippet; likely inherited convention or indirect need.

