# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstisomp4elements.h

Source group: `group-024995-eb0097a93c24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/fourcc.h`
- **Purpose:** Central registry of MP4/QuickTime/ISOBMFF FourCC constants used across demux/mux/parser code.
- **Important symbols/config:** Hundreds of `#define FOURCC_*` entries via `GST_MAKE_FOURCC`; includes codec IDs (`avc1`, `hvc1`, `av01`), box types (`moov`, `mdat`, `sidx`), tags (`©nam`-style), encryption (`pssh`, `tenc`, `cenc`), and newer items (e.g., generic sample compression `cmpC/gcmp`).
- **Dependencies:** `<gst/gst.h>` for `GST_MAKE_FOURCC`, ABI-safe C linkage macros.
- **Integration role:** Shared by muxers, demuxers, tag parser, atom dumpers, and format mappers; avoids hard-coded literals.
- **Risks/study notes:** Duplicate defines exist (`FOURCC_mp4s`, `FOURCC_styp`, `FOURCC_frma`) and mixed-case variants can hide subtle bugs; any addition should be checked for collisions and intended endian interpretation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstisoff.c`
- **Purpose:** Incremental parser for ISOBMFF `sidx` (Segment Index) boxes.
- **Important symbols/config:** `gst_isoff_qt_sidx_parser_*`, parser states (`INIT/HEADER/DATA/FINISHED`), result enum (`OK/DONE/UNEXPECTED/ERROR`), `GST_ISOFF_QT_FULL_BOX_SIZE`, `GST_ISOFF_QT_FOURCC_SIDX`.
- **Dependencies:** `gstbytereader`, `gstisoff.h`, `qtdemux_debug`, core utilities (`gst_util_uint64_scale_int_round`).
- **Integration role:** Lets upstream components feed partial buffers and get parsed timing/offset entries for fragmented playback/seek logic.
- **Risks/study notes:** No explicit guard for `timescale == 0` before scaling; malformed input can produce divide-by-zero behavior depending on utility semantics. Entry allocation uses file-provided count directly.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstisoff.h`
- **Purpose:** Public interface/types for the `sidx` parser.
- **Important symbols/config:** `GstIsoffParserResult`, `GstSidxBoxEntry`, `GstSidxBox`, `GstSidxParser`, parser status enum, `GST_ISOFF_QT_FOURCC_SIDX`.
- **Dependencies:** `<gst/gst.h>`.
- **Integration role:** Consumed by demux-level code needing incremental segment-index parsing.
- **Risks/study notes:** API exposes mutable internals (`entries` pointer, indices), so callers must respect init/clear lifecycle and avoid stale pointer reuse.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstisomp4element.c`
- **Purpose:** One-time shared init for isomp4 elements.
- **Important symbols/config:** `isomp4_element_init()`, `g_once_init_enter/leave`, tag registration for `GST_QT_DEMUX_PRIVATE_TAG` and classification tag.
- **Dependencies:** i18n (`bindtextdomain`), `gst/pbutils`, `qtdemux.h`.
- **Integration role:** Called from element registration macros to ensure pbutils and custom tags are registered exactly once.
- **Risks/study notes:** If this init is bypassed, private/classification tag handling may break silently downstream.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstisomp4elements.h`
- **Purpose:** Shared declarations for isomp4 plugin element init/registration hooks.
- **Important symbols/config:** `isomp4_element_init()`, `GST_ELEMENT_REGISTER_DECLARE(...)` for `qtdemux`, `rtpxqtdepay`, `qtmux`, `qtmoovrecover`.
- **Dependencies:** `gst/gst.h`, optional `config.h`.
- **Integration role:** Common include for plugin entrypoint and element implementation files.
- **Risks/study notes:** Registration list here must stay aligned with `plugin_init()` and built sources.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstqtmoovrecover.c`
- **Purpose:** Implements `qtmoovrecover` utility element (pipeline subclass) to rebuild unfinished qtmux outputs using recovery metadata.
- **Important symbols/config:** Properties `recovery-input`, `broken-input`, `fixed-output`, `faststart-mode`; async `GstTask` worker `gst_qt_moov_recover_run`; state transitions spawn/start/stop/join task.
- **Dependencies:** `atomsrecovery` APIs (`mdat_recov_file_create`, `moov_recov_*`), stdio, `gstisomp4elements.h`.
- **Integration role:** Standalone utility element in same plugin; not a typical streaming transform.
- **Risks/study notes:** File I/O and recovery run in task with explicit locking around property access; error reporting is robust, but success/failure depends heavily on external recovery file correctness and atom parser resilience.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstqtmoovrecover.h`
- **Purpose:** Type and instance/class definitions for `qtmoovrecover`.
- **Important symbols/config:** `GstQTMoovRecover` struct fields: task/mutex and user properties; GObject type macros.
- **Dependencies:** `atoms.h`, `atomsrecovery.h`, `gst/gst.h`.
- **Integration role:** Shared ABI between implementation and potential users/introspection.
- **Risks/study notes:** Exposes internal task fields in struct (classic GStreamer style), so ABI-sensitive changes require care.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstqtmux-doc.c`
- **Purpose:** gtk-doc sections for muxer elements (`qtmux`, `mp4mux`, `3gppmux`, `mj2mux`, `ismlmux`).
- **Important symbols/config:** Rich behavior docs: faststart, fragmentation, robust muxing modes, AV1 compatibility note (`av1C` sequence header expectation in some SDKs).
- **Dependencies:** Doc extraction only; no runtime code.
- **Integration role:** Installed/generated API docs.
- **Risks/study notes:** Contains user-facing behavior contracts; mismatches with actual implementation can become support issues.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstqtmux-doc.h`
- **Purpose:** gtk-doc-only pseudo-header for type references.
- **Important symbols/config:** Hard `#error` to prevent normal inclusion; forward typedefs for mux classes.
- **Dependencies:** None runtime.
- **Integration role:** Documentation tooling support.
- **Risks/study notes:** Build systems must avoid accidental compile inclusion.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstqtmux.h`
- **Purpose:** Core qtmux public/internal type declarations and state layout.
- **Important symbols/config:** `GstQTMux`, `GstQTMuxPad`, mux modes (moov-at-end, fragmented, faststart, robust), fragment modes, pad callback typedefs, huge runtime bookkeeping (chunks, offsets, fragments, reserved moov, tags, adapters, track counters).
- **Dependencies:** `gstaggregator`, atoms/recovery/map headers, `fourcc.h`.
- **Integration role:** Central contract for `gstqtmux.c`, mapping logic, atom writers, recovery integration.
- **Risks/study notes:** Very stateful; many mode-dependent fields increase regression risk around seeking, fragment finalization, and robust header rewrites.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstqtmuxmap.c`
- **Purpose:** Format capability maps and ftyp brand selection logic for mux variants.
- **Important symbols/config:** `gst_qt_mux_format_list[]` (caps for each muxer), `gst_qt_mux_map_format_to_flavor()`, `gst_qt_mux_map_format_to_header()`.
- **Dependencies:** `gstqtmuxmap.h`, `fourcc.h`, atom model (`AtomMOOV` / tracks).
- **Integration role:** Used during class registration and file header generation to match format-specific caps/brands.
- **Risks/study notes:** Brand heuristics depend on track metadata (`is_h264`, `is_ac3` etc.); incorrect flags can produce suboptimal compatibility (e.g., missing Dolby brand).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstqtmuxmap.h`
- **Purpose:** Declarations for mux format enum/properties and mapping functions.
- **Important symbols/config:** `GstQTMuxFormat`, `GstQTMuxFormatProp`, external `gst_qt_mux_format_list`.
- **Dependencies:** `atoms.h`, `gst/gst.h`.
- **Integration role:** Shared by mux class setup and runtime header generation.
- **Risks/study notes:** Typo in function parameter name (`verson`) is harmless but hints at legacy API surface.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstrtpxqtdepay.c`
- **Purpose:** RTP depayloader for Apple QuickTime RTP payload formats (`X-QT` / `X-QUICKTIME`).
- **Important symbols/config:** Parses custom RTP payload header (`VER/PCK/S/Q/L/D`), TLV blocks (`sd`, etc.), handles packetization modes `pck=1/2/3`, adapter-based reassembly for fragments, AVC `avcC` extraction to set `video/x-h264` caps.
- **Dependencies:** `gstrtpbasedepayload`, `gstrtpbuffer`, `gstadapter`, shared init header.
- **Integration role:** Network ingest path for legacy/QuickTime RTP streams.
- **Risks/study notes:** Complex manual parsing with many bounds checks; still vulnerable to malformed but superficially valid structures causing dropped data/resync churn.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/gstrtpxqtdepay.h`
- **Purpose:** Type definitions for RTP X-QT depayloader.
- **Important symbols/config:** `GstRtpXQTDepay` fields (`adapter`, resync/id tracking, `have_sd`).
- **Dependencies:** `gstadapter`, `gstrtpbasedepayload`.
- **Integration role:** Class/instance ABI for depayloader implementation.
- **Risks/study notes:** Session-description cache state is minimal; behavior relies on receiving appropriate TLVs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/isomp4-plugin.c`
- **Purpose:** Plugin entrypoint and element registration.
- **Important symbols/config:** `plugin_init()` registers `qtdemux`, `rtpxqtdepay`, `qtmux`, `qtmoovrecover`; `GST_PLUGIN_DEFINE` metadata.
- **Dependencies:** `gstisomp4elements.h`, `config.h`, glib i18n.
- **Integration role:** Produces the `isomp4` plugin binary exposing the element set.
- **Risks/study notes:** `ret |= ...` pattern yields success if any registration returns true; review expected semantics of `GST_ELEMENT_REGISTER` macros when diagnosing partial registration issues.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/meson.build`
- **Purpose:** Build script for the `gstisomp4` shared library and docs source aggregation.
- **Important symbols/config:** `mp4_sources`, `mp4_headers`, plugin deps (`gst`, `gstriff`, `gstaudio`, `gstvideo`, `gstrtp`, `gsttag`, `gstpbutils`, `zlib`), install of `GstQTMux.prs`.
- **Dependencies:** Meson options `isomp4`, global build vars.
- **Integration role:** Controls compilation, install paths, and dev env preset path.
- **Risks/study notes:** Source/header lists must stay synchronized with actual file additions; missing entry silently omits code from build/doc extraction.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/properties.c`
- **Purpose:** Utility routines for serializing atom properties into byte buffers.
- **Important symbols/config:** `prop_copy_*` for integer endianness conversions, fourcc LE encoding, string copy variants, auto-grow helper `prop_copy_ensure_buffer`.
- **Dependencies:** `properties.h`, glib memory/endian macros.
- **Integration role:** Shared low-level writer helpers used by atom construction code.
- **Risks/study notes:** Callers must maintain consistent `bsize/offset`; unchecked assumptions about input string validity and size truncation (e.g., `prop_copy_size_string` uses `uint8` length field).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/properties.h`
- **Purpose:** Declarations for serialization helpers.
- **Important symbols/config:** Copy APIs for scalars, arrays, fourcc, and strings.
- **Dependencies:** glib/string.
- **Integration role:** Included by atom-writing modules.
- **Risks/study notes:** Interface is pointer-heavy and mutable; misuse can cause memory corruption despite helper resizing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/qtatomparser.h`
- **Purpose:** Inline safe/unchecked helpers around `GstByteReader` for atom parsing.
- **Important symbols/config:** remaining/chunk checks, sub-reader peek, skip+read helpers, offset-size abstraction (4/8 byte), sized integer reads, fourcc conversion helpers.
- **Dependencies:** `gst/base/gstbytereader.h`.
- **Integration role:** Used widely by demux and dump code to reduce repeated parsing boilerplate.
- **Risks/study notes:** Mix of checked and unchecked functions requires disciplined usage; wrong helper choice can bypass safety checks.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/qtdemux-webvtt.c`
- **Purpose:** Decode MP4 WebVTT sample payloads (`vttc` etc.) into text WebVTT cue chunks.
- **Important symbols/config:** `qtdemux_webvtt_is_empty()`, `qtdemux_webvtt_decode()`, cue sub-atom parsing (`ctim`, `iden`, `sttg`, `payl`), timestamp formatting.
- **Dependencies:** `qtdemux.h`, `qtatomparser.h`, `fourcc.h`, `gstbytereader`.
- **Integration role:** Subtitle path in qtdemux for WebVTT-in-ISOBMFF.
- **Risks/study notes:** Ignores unsupported/unknown cue atoms by design; malformed lengths are bounded but may drop cues silently.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/qtdemux-webvtt.h`
- **Purpose:** Public declarations for WebVTT decode helpers.
- **Important symbols/config:** decode/is-empty function signatures.
- **Dependencies:** `gst/gst.h`, `qtdemux.h`.
- **Integration role:** Included by demux implementation.
- **Risks/study notes:** Narrow API assumes caller passes complete sample data.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/qtdemux.h`
- **Purpose:** Major internal header for `qtdemux` element and stream/sample structures.
- **Important symbols/config:** Massive state model for push/pull modes, fragmented variants (MSE/MSS), stream structs (`QtDemuxStream`, `QtDemuxSample`), protection/CENC bookkeeping, gapless audio metadata support, parser state enums.
- **Dependencies:** GStreamer base/video helpers, `gstisoff.h`.
- **Integration role:** Core contract for qtdemux implementation and related helper modules.
- **Risks/study notes:** High complexity and many mutable fields make seek/fragment/protection interactions fragile; comments already note potential lifetime concerns (e.g., `moov_node_compressed`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/qtdemux_debug.h`
- **Purpose:** Declares shared debug category `qtdemux_debug`.
- **Important symbols/config:** `GST_DEBUG_CATEGORY_EXTERN`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Logging namespace unification across demux helper files.
- **Risks/study notes:** Minimal; mainly compile/link consistency.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/qtdemux_dump.c`
- **Purpose:** Debug-only atom tree dumper with per-atom pretty-printers.
- **Important symbols/config:** Many `qtdemux_dump_*` functions (`mvhd`, `tkhd`, `stsd`, `tfhd`, `trun`, etc.), node traversal `qtdemux_node_dump`.
- **Dependencies:** `qtdemux_types`, `qtatomparser`, `fourcc`, debug category.
- **Integration role:** Diagnostics/tooling during parser development and issue triage.
- **Risks/study notes:** Mostly guarded by log level; still contains many assumptions on layout/version and can produce partial parse warnings on edge files.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/qtdemux_dump.h`
- **Purpose:** Prototypes for all dump helpers and node traversal entry.
- **Important symbols/config:** Function list mirrors implementations in `qtdemux_dump.c`.
- **Dependencies:** `gst/gst.h`, `qtdemux.h`.
- **Integration role:** Shared declarations for debug dump integration.
- **Risks/study notes:** Header uses `<qtdemux.h>` include style; include-path correctness matters in out-of-tree builds.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/qtdemux_lang.c`
- **Purpose:** Maps QuickTime language codes to ISO-639-2T strings.
- **Important symbols/config:** static `qt_lang_map[][4]`, `qtdemux_lang_map_qt_code_to_iso()`.
- **Dependencies:** `qtdemux_debug`, `string.h`.
- **Integration role:** Used when populating stream language tags from mdhd/track metadata.
- **Risks/study notes:** Table contains approximations/legacy substitutions (`zho` for script variants, some `und` placeholders, `ep` likely typo vs `epo`); correctness is best-effort.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/qtdemux_lang.h`
- **Purpose:** Declaration for QT-language-to-ISO mapper.
- **Important symbols/config:** `qtdemux_lang_map_qt_code_to_iso`.
- **Dependencies:** glib.
- **Integration role:** Included by demux parsing code.
- **Risks/study notes:** Simple API, but relies on static table coverage quality.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/qtdemux_tags.c`
- **Purpose:** Parses user-data/metadata atoms (`udta/meta/ilst`) into GStreamer tags, including iTunes/3GP/reverse-DNS/XMP.
- **Important symbols/config:** many tag-add helpers (`qtdemux_tag_add_*`), mapping table `add_funcs[]`, special handling for `----` reverse DNS and `ID32`, gapless `iTunSMPB` parser, private blob fallback.
- **Dependencies:** `gst/tag`, `qtdemux_tree`, `qtdemux_types`, `fourcc`.
- **Integration role:** Main metadata extraction path for qtdemux outputs.
- **Risks/study notes:** Heuristic-heavy format detection (major/compatible brand), variable string encodings, and partial-parse fallbacks; malformed metadata can degrade to private blobs or warnings.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/qtdemux_tags.h`
- **Purpose:** Declarations for udta/XMP tag parsing entry points.
- **Important symbols/config:** `qtdemux_parse_udta`, `qtdemux_handle_xmp_taglist`.
- **Dependencies:** `qtdemux.h`.
- **Integration role:** Bridges core demux parser and metadata subsystem.
- **Risks/study notes:** API is narrow and assumes valid atom tree inputs from earlier parse stages.

