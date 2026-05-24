# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/gstttmlelements.h

Source group: `group-024343-c5844a31648c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/gstttmlelement.c`
- **Purpose:** One-time shared TTML plugin setup.
- **Important symbols/config:** `ttml_element_init()`, `GST_DEBUG_CATEGORY(ttmlrender_debug)`, `gst_plugin_add_dependency_simple(..., "GST_TTML_AUTOPLUG", ...)`, `g_once_init_enter/leave`.
- **Dependencies:** GStreamer core plugin API + GLib one-time init primitives.
- **Integration role:** Called by both parser and renderer registration paths to wire env-based plugin dependency metadata.
- **Risks:** Very small surface; behavior depends on `GST_TTML_AUTOPLUG` env semantics in registry.
- **Study notes:** This file is lifecycle glue, not parsing/rendering logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/gstttmlelements.h`
- **Purpose:** Shared declarations for TTML plugin element registration.
- **Important symbols/config:** `ttml_element_init()`, `GST_ELEMENT_REGISTER_DECLARE(ttmlparse)`, `GST_ELEMENT_REGISTER_DECLARE(ttmlrender)`.
- **Dependencies:** `gst/gst.h`, optional `config.h`.
- **Integration role:** Common header included by plugin entrypoints and element implementations.
- **Risks:** None notable; simple declaration hub.
- **Study notes:** Start here to see how `ttmlparse` and `ttmlrender` connect into plugin init.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/gstttmlparse.c`
- **Purpose:** GStreamer element `ttmlparse`; converts `application/ttml+xml` into timed subtitle buffers (`text/x-raw(meta:GstSubtitleMeta)`).
- **Important symbols/config:**
  - Pad templates: sink `application/ttml+xml`, src `text/x-raw(meta:GstSubtitleMeta)`.
  - Core flow: `gst_ttml_parse_chain()` → `handle_buffer()` → `ttml_parse(...)`.
  - Encoding path: `detect_encoding()`, `convert_encoding()`, `gst_convert_to_utf8()`, adapter-backed incremental input.
  - Segment/seek handling: byte-seek upstream translation, local TIME segment tracking.
  - Autoplug rank via `GST_TTML_AUTOPLUG`.
- **Dependencies:** GStreamer element/pad/query/event APIs, `GstAdapter`, GLib string/encoding utilities, internal `ttmlparse.c` parser engine.
- **Integration role:** Front-end parser element feeding renderer-friendly buffers with `GstSubtitleMeta`.
- **Risks:**
  - Byte-seek fallback (`seek to 0`) is coarse; no index-based random access.
  - Encoding fallback to ISO-8859-15 may silently mask source encoding issues.
  - Assumes complete XML doc boundaries discovered in stream text.
- **Study notes:** Key contract is “one output buffer per scene” with multiple `GstMemory` entries for text spans.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/gstttmlparse.h`
- **Purpose:** Type/instance definition for `GstTtmlParse`.
- **Important symbols/config:** `GstTtmlParse` fields (`adapter`, `textbuf`, `segment`, `offset`, encoding state, `first_buffer`), GObject type macros.
- **Dependencies:** GStreamer core + `gst/base/gstadapter.h`.
- **Integration role:** Internal state model used by parser element implementation.
- **Risks:** State correctness is sensitive to event/flush/seek transitions.
- **Study notes:** Field layout clarifies incremental parse strategy: raw bytes in adapter, UTF-8 text in `GString`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/gstttmlplugin.c`
- **Purpose:** Plugin entrypoint for `ttmlsubs`.
- **Important symbols/config:** `plugin_init()`, `GST_PLUGIN_DEFINE(...)`, `GST_ELEMENT_REGISTER(ttmlparse, ...)`, `GST_ELEMENT_REGISTER(ttmlrender, ...)`.
- **Dependencies:** GStreamer plugin macros and shared declarations header.
- **Integration role:** Exposes both elements in one plugin binary.
- **Risks:** `ret |= ...` means success if either register succeeds; partial registration failure can be masked.
- **Study notes:** Good place to verify plugin name/description/license/package metadata.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/gstttmlrender.c`
- **Purpose:** GStreamer element `ttmlrender`; overlays TTML subtitle graphics onto video frames.
- **Important symbols/config:**
  - Pads: `video_sink`, `text_sink`, `src`.
  - Caps negotiation with optional `GST_VIDEO_OVERLAY_COMPOSITION` meta.
  - Synchronization primitives: render lock/cond macros, queued text buffer model.
  - Render pipeline: subtitle meta → region/block/inline layout → Pango markup/layout → Cairo ARGB images → overlay compositions.
  - Styling behavior: font fallback mapping for TTML generic families, whitespace trimming at line breaks, wrapping and multi-row alignment, region overflow clipping.
  - State flags: `need_render`, `wait_text`, `text_linked`, flush/eos states per pad.
- **Dependencies:** GStreamer video/meta/composition APIs, Pango/PangoCairo, Cairo, internal `subtitle.h` + `subtitlemeta.h`.
- **Integration role:** Consumes parser output metadata contract and blends subtitles into negotiated video output.
- **Risks:**
  - Complex lock/wait logic across two sink pads; deadlock/race regressions are possible.
  - Re-render cost can be high on frequent text/caps changes.
  - Some TTML semantics are partial/simplified (e.g., color blending behavior is upstream in parser, writing modes not fully exercised in renderer flow).
- **Study notes:** Focus review on `gst_ttml_render_video_chain()` timing decisions and `gst_ttml_render_render_text_region()` layout math.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/gstttmlrender.h`
- **Purpose:** Type/instance definition for `GstTtmlRender` and render image helper struct.
- **Important symbols/config:** `GstTtmlRender` state fields for pads, segments, queued text, sync primitives, negotiated video info, Pango layout, composition cache.
- **Dependencies:** GStreamer core/video + Pango.
- **Integration role:** Shared state contract for renderer implementation.
- **Risks:** Internal fields are tightly coupled to locking discipline.
- **Study notes:** `cond` comment documents exact wake-up reasons; useful for concurrency reasoning.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/meson.build`
- **Purpose:** Build definition for `gstttmlsubs` plugin.
- **Important symbols/config:**
  - Required deps (gated by `get_option('ttml')`): `libxml-2.0 >= 2.9.2`, `pango`, `cairo`, `pangocairo`.
  - Sources include parser engine, renderer, metadata, plugin entry.
  - Library build adds `gstvideo_dep`, `libm`, warning suppression `-Wno-aggregate-return`.
- **Dependencies:** Meson + GStreamer build variables (`gst_plugins_bad_args`, `plugins_install_dir`, etc.).
- **Integration role:** Enables plugin only when all required text/render libs are found.
- **Risks:** Feature silently unavailable when optional deps missing.
- **Study notes:** `plugin_sources` population indicates doc/introspection source indexing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/subtitle.c`
- **Purpose:** Miniobject-based internal subtitle model implementation (`StyleSet`, `Element`, `Block`, `Region`).
- **Important symbols/config:** `GST_DEFINE_MINI_OBJECT_TYPE(...)` for all four objects; constructors, add/get helpers, ownership via `GPtrArray` + refcounting.
- **Dependencies:** GLib memory containers + GStreamer miniobject API.
- **Integration role:** Data model produced by TTML parser and consumed by renderer via metadata.
- **Risks:** Ownership transfer is explicit; misuse can leak or double-unref.
- **Study notes:** Defaults in `gst_subtitle_style_set_new()` define baseline rendering behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/subtitle.h`
- **Purpose:** Public/internal schema for subtitle styling/layout semantics.
- **Important symbols/config:** Rich enums for TTML-like semantics (alignment, wrapping, bidi, writing mode, overflow, background mode), plus structs for style set and content hierarchy.
- **Dependencies:** GLib + GStreamer miniobject API.
- **Integration role:** Shared contract between parser (`ttmlparse.c`) and renderer (`gstttmlrender.c`).
- **Risks:** Large surface; partial implementation across parser/renderer can create semantic gaps.
- **Study notes:** Field docs are effectively the semantic spec for plugin behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/subtitlemeta.c`
- **Purpose:** Defines/implements `GstSubtitleMeta` registration and attach/free helpers.
- **Important symbols/config:** `gst_subtitle_meta_api_get_type()`, `gst_subtitle_meta_get_info()`, `gst_buffer_add_subtitle_meta()`.
- **Dependencies:** GStreamer meta API + `subtitle.h` objects via `GPtrArray`.
- **Integration role:** Transport layer for style/layout regions attached to output text buffers.
- **Risks:** Meta transform is `NULL`; copies/transforms rely on default behavior and may not preserve data in all custom paths.
- **Study notes:** Meta tags include `"memory"` to indicate buffer-memory relevance.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/subtitlemeta.h`
- **Purpose:** Declaration of `GstSubtitleMeta` structure and helper macros/functions.
- **Important symbols/config:** `GST_SUBTITLE_META_API_TYPE`, `GST_SUBTITLE_META_INFO`, `gst_buffer_get_subtitle_meta(b)`.
- **Dependencies:** GStreamer meta API + `subtitle.h`.
- **Integration role:** Access point used by renderer to pull parsed region/block/element data from text buffers.
- **Risks:** None significant; straightforward metadata API surface.
- **Study notes:** `regions` ownership is transferred into meta at add time.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/ttmlparse.c`
- **Purpose:** Core TTML (EBU-TT-D focused) XML parser; produces scene buffers + subtitle metadata model.
- **Important symbols/config:**
  - XML parsing via libxml2 (`xmlReadMemory`, node/property traversal).
  - Internal model: `TtmlElement`, `TtmlStyleSet`, `TtmlScene`.
  - Style pipeline: parse style/region tables → resolve references → inheritance/merge rules → map into `GstSubtitleStyleSet`.
  - Timing pipeline: parse/inherit begin/end → region split → transition detection → scene creation.
  - Text normalization: whitespace handling modes, linefeed/tab normalization, node filtering.
  - Buffer/meta generation: inline text to `GstMemory`, regions/blocks/elements metadata attached as `GstSubtitleMeta`.
  - Streaming support heuristic: consumes input up to `</tt>` from `<?xml`.
- **Dependencies:** GLib containers/tree APIs, libxml2, GStreamer buffer/time APIs, subtitle model/meta modules, math/libm.
- **Integration role:** Parser backend called by `gstttmlparse` element on UTF-8 input.
- **Risks:**
  - Multiple early-return error paths skip cleanup of allocated tables/docs in some branches (leak risk).
  - `<?xml ... </tt>` boundary heuristic can fail with unusual framing or embedded data.
  - Some style behaviors are simplified (e.g., `ttml_blend_colors()` currently non-physical alpha blend).
  - Semantics are EBU-TT-D oriented; broader TTML feature coverage may be incomplete.
- **Study notes:** Most critical correctness areas are style inheritance precedence and scene transition slicing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ttml/ttmlparse.h`
- **Purpose:** Public declaration for parser backend entrypoint.
- **Important symbols/config:** `guint ttml_parse(const gchar *file, GstClockTime begin, GstClockTime duration, GList **parsed);`
- **Dependencies:** GStreamer clock/time types + GLib types via `gst/gst.h`.
- **Integration role:** Called by `gstttmlparse.c` to translate accumulated TTML text into scene buffers.
- **Risks:** Interface returns `consumed` bytes and out-list; callers must handle incremental parsing and ownership correctly.
- **Study notes:** The `begin/duration` parameters allow clipping to container-provided temporal windows.

