# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstflvplugin.c

Source group: `group-024985-107aafc2a753`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstflvmux.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstflvmux.c)
- Purpose: Core `flvmux` element implementation. It subclasses `GstAggregator` and muxes audio/video into FLV, including header/meta/tag emission, timestamp handling, EOS handling, and optional seek index rewrite.
- Important symbols/configuration: `GstFlvMux`, `GstFlvMuxPad`, mux states (`HEADER`/`DATA`), pad request/release logic, properties (`streamable`, `metadatacreator`, `encoder`, `skip-backwards-streams`, `enforce-increasing-timestamps`), codec caps parsing (`gst_flv_mux_*_pad_setcaps`), tag builder (`gst_flv_mux_buffer_to_tag_internal`), metadata/index generation (`gst_flv_mux_create_metadata`, `gst_flv_mux_rewrite_header`).
- Dependencies: GStreamer core/base (`GstAggregator`, `GstByteWriter`, tags/events/segments), `gst/audio/audio.h`, `gst/pbutils/codec-utils.h` (AV1 codec config generation), local FLV/AMF defs (`flvdefs.h`, `amfdefs.h`, `gstflvelements.h`, `gstflvmux.h`).
- Integration role: Registered as `flvmux` plugin element; produces `video/x-flv` on `src`; supports legacy single-track pads (`audio`, `video`) and enhanced-style `%u` track pads with track IDs.
- Risks: Complex timestamp normalization can silently rewrite timing; late pad addition in non-streamable mode is warned and rejected; non-seekable downstream forces `streamable=true`; several metadata writes rely on fixed byte offsets; visible code suggests a likely typo in header audio-validity check (`have_audio` validates `video_pads`), worth verifying upstream behavior/tests.
- Study notes: Focus first on `aggregate -> write_header -> write_buffer -> rewrite_header` flow, then on per-codec setcaps and enhanced vs legacy FLV packet layouts.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstflvmux.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstflvmux.h)
- Purpose: Public/internal type and caps definitions for `GstFlvMux` and `GstFlvMuxPad`.
- Important symbols/configuration: legacy/eFLV caps macros (`LEGACY_FLV_*`, `FLV_ENHANCED_VIDEO_CAPS`), track enums (`GstFlvMuxTrackType`, `GstFlvTrackMode`), mux/pad structs with codec, timing, metadata, and enhanced track ID fields.
- Dependencies: `gst/gst.h`, `gst/base/gstaggregator.h`.
- Integration role: Shared contract between mux implementation and other FLV components; captures runtime state layout used heavily by `gstflvmux.c`.
- Risks: `flv_track_mode` stored as `guint8` (enum-like); correctness depends on disciplined value assignment and consistent interpretation across files.
- Study notes: Use this header as the field map while reading `gstflvmux.c`; most behavior is direct struct mutation.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstflvplugin.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstflvplugin.c)
- Purpose: FLV plugin entry point and element registration.
- Important symbols/configuration: `plugin_init`, `GST_PLUGIN_DEFINE`, `GST_ELEMENT_REGISTER(flvdemux/flvmux/eflvmux)`.
- Dependencies: `gstflvelements.h`, GStreamer plugin macros.
- Integration role: Binds multiple FLV elements into one loadable plugin module.
- Risks: Registration uses `ret |= ...`; this is intentional in GStreamer style but can obscure which specific registration failed without extra logging.
- Study notes: Minimal file; useful mainly for confirming element names and plugin boundary.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstindex.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstindex.c)
- Purpose: Legacy `GstIndex` implementation: writer-ID resolution, index entry lifecycle, association add/lookup APIs, and signal emission.
- Important symbols/configuration: resolver enum/type (`PATH`, `GTYPE`, `CUSTOM`), `GstIndexEntry` boxed type, `gst_index_get_writer_id`, `gst_index_add_associationv`, `gst_index_get_assoc_entry_full`, `entry-added` signal.
- Dependencies: GObject/GStreamer object model and containers (`GList`, `GHashTable`).
- Integration role: Base indexing API used by derived index backends (e.g., memory index in `gstmemindex.c`).
- Risks: Many APIs are `#if 0`-disabled/legacy; maintenance risk is high if reactivated; writer resolver locking caveat is explicit and important to avoid deadlocks.
- Study notes: Treat as compatibility/legacy code path; map active vs disabled sections before changing behavior.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstindex.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstindex.h)
- Purpose: Declarations for legacy `GstIndex` object, entry types, lookup methods, association flags, and class virtuals.
- Important symbols/configuration: `GstIndex`, `GstIndexClass`, `GstIndexEntry`, association macros (`GST_INDEX_ASSOC_*`), readability/writability flags, resolver/filter typedefs.
- Dependencies: `gstobject`, `gstformat`, plugin feature headers.
- Integration role: API surface consumed by `gstindex.c` and index backends like `gstmemindex.c`.
- Risks: Header marks many function declarations as `static`, signaling internal-use intent; if consumed as normal external API this would be problematic. Also indicates historical/deprecated status.
- Study notes: Read together with `gstindex.c`; don’t assume modern GStreamer-wide API expectations from this local copy.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstmemindex.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstmemindex.c)
- Purpose: In-memory `GstIndex` backend using per-writer/per-format trees for association lookup.
- Important symbols/configuration: `GstMemIndex`, `GstMemIndexId`, `GstMemIndexFormatIndex`, `gst_mem_index_add_entry`, `gst_mem_index_get_assoc_entry`; GTree-based nearest-before/after lookup logic.
- Dependencies: `gstindex` types and GLib containers (`GHashTable`, `GTree`, `GList`).
- Integration role: Concrete index implementation for runtime association queries.
- Risks: Uses pointer-keyed hash entries for IDs/formats and custom compare/search paths; correctness relies on stable key storage and careful ordering assumptions. `OBJECT`/`FORMAT` add handlers are stubs.
- Study notes: If debugging seeks/index mapping, inspect tree population (`gst_mem_index_index_format`) and fallback flag filtering path in lookup.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/meson.build)
- Purpose: Build wiring for the FLV plugin library.
- Important symbols/configuration: `flv_sources`, `flv_headers`, feature option gate `get_option('flv').disabled()`, plugin library target `gstflv`, dependencies (`gstpbutils`, `gstvideo`, `gsttag`, `gstaudio`).
- Dependencies: Meson build system and shared plugin build vars (`gst_plugins_good_args`, include dirs, install dir).
- Integration role: Determines what code is compiled into `gstflv`.
- Risks: `gstindex.c` and `gstmemindex.c` are not listed in `flv_sources`; they appear present in tree but excluded from build artifact. Any assumptions that they are active runtime code should be validated first.
- Study notes: Start integration reasoning from this file; it is the authoritative compiled-unit list for this plugin.

