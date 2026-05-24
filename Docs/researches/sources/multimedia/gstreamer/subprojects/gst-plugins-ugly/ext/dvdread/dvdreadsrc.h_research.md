# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-ugly/ext/dvdread/dvdreadsrc.h

Source group: `group-025113-7c309f76ce41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-ugly/ext/dvdread/README`

- **Purpose**: Minimal pointer to upstream/lib reference for DVD handling (`http://dvd.sourceforge.net/`).
- **Important symbols/configuration**: None in-file.
- **Dependencies**: Implies reliance on the `dvdread` ecosystem.
- **Integration role**: Acts as a historical breadcrumb, not operational build/runtime logic.
- **Risks**: Link-only docs are fragile (stale URL, no local usage notes).
- **Study notes**: Treat this as metadata only; actual behavior is defined in `dvdreadsrc.c/.h` and Meson rules.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-ugly/ext/dvdread/dvdreadsrc.c`

- **Purpose**: Implements `dvdreadsrc`, a `GstPushSrc` element that reads DVD title/chapter/angle data via libdvdread and outputs MPEG-2 system stream packs.
- **Important symbols/configuration**:
  - Element/type registration: `G_DEFINE_TYPE_WITH_CODE`, `GST_ELEMENT_REGISTER_DEFINE_CUSTOM`, `GST_PLUGIN_DEFINE`.
  - Pad/caps: always-present `src` pad with `video/mpeg, mpegversion=2, systemstream=true`.
  - Custom formats: `title`, `chapter`, `angle`, `sector` (`gst_format_register`).
  - Properties: `device`, `title`, `chapter`, `angle` (`ARG_*`), with URI-facing 1-based values and internal 0-based runtime values.
  - Lifecycle: `start` opens DVD + VMG + selected title/chapter; `stop` closes handles and clears pending events/state.
  - Read path: `gst_dvd_read_src_read()` reads NAV pack, follows VOBU navigation (`dsi_t`), emits block buffers with optional timestamps from tmap.
  - Event/query handling: seek (`GST_EVENT_SEEK`) supports bytes/time/title/chapter/angle/sector; query supports duration/position/convert across those formats.
  - DVD metadata events: emits custom downstream events for language codes (`dvd-lang-codes`) and CLUT changes (`dvd-spu-clut-change`).
  - URI interface: protocol `dvd://title,chapter,angle`.
- **Dependencies**:
  - GStreamer core/base (`GstBaseSrc`, `GstPushSrc`, events/queries/formats).
  - libdvdread APIs (`DVDOpen`, `ifoOpen`, `DVDOpenFile`, `DVDReadBlocks`, NAV/IFO structures).
  - GLib/GObject and `gmodule` (runtime probe for `libdvdcss` symbol).
- **Integration role**:
  - Source element in `gst-plugins-ugly` for DVD playback pipelines.
  - Bridges DVD physical/logical structure (titles/PGC/cells/angles/sectors) into streamable GStreamer buffers and seek semantics.
  - Provides sideband stream-selection/context info to downstream DVD-aware components via custom events.
- **Risks**:
  - Several acknowledged rough edges: `FIXME` on seek-locking and convert behavior; comment flags on `get_next_cell`.
  - Seek/convert correctness is subtle; chapter/time conversions rely on inferred chapter starts and tmap availability.
  - Timestamp quality degrades without `vts_tmapt` (“seeking will suck” path).
  - NAV scan retry limit (2000 blocks) may fail on malformed/unusual discs.
  - Encrypted-disc handling is heuristic (checks for `libdvdcss` presence, not root-cause detection).
- **Study notes**:
  - Track state machine flags: `new_seek`, `change_cell`, `new_cell`, `need_newsegment`, `first_seek`.
  - Follow chapter/PGC/cell helpers first (`cur_title_get_*`, `goto_*`) before read loop; they define most semantics.
  - Validate format conversions carefully if modifying seek behavior, especially `TIME <-> chapter/sector`.
  - Custom downstream DVD events are key integration hooks; downstream behavior may depend on them.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-ugly/ext/dvdread/dvdreadsrc.h`

- **Purpose**: Declares `GstDvdReadSrc` type, class, and runtime state for the DVD source element.
- **Important symbols/configuration**:
  - GObject/GStreamer type macros (`GST_TYPE_DVD_READ_SRC`, casts/checks).
  - `struct _GstDvdReadSrc` fields capture:
    - Device/location and URI/runtime title-chapter-angle state.
    - DVD/libdvdread handles (`dvd`, `vmg_file`, `vts_file`, `dvd_title`, tables).
    - Playback traversal state (`cur_pack`, `cur_cell`, chapter bounds, PGC selection).
    - Query/seek support data (`chapter_starts`, `need_newsegment`).
    - Pending custom events (`title_lang_event_pending`, `pending_clut_event`).
  - Declares `gst_dvd_read_src_get_type()` and plugin register declaration.
- **Dependencies**:
  - GStreamer (`gst.h`, `gstpushsrc.h`).
  - libdvdread headers (`dvd_reader.h`, `ifo_*`, `nav_*`).
- **Integration role**:
  - Defines the shared ABI/internal contract used by `dvdreadsrc.c`.
  - Concentrates all mutable playback/navigation state needed across lifecycle, seek, query, and read paths.
- **Risks**:
  - Large mutable struct increases coupling; many fields must stay consistent across lock boundaries.
  - Mixed indexing conventions (1-based URI vs 0-based internal) are easy regression points.
- **Study notes**:
  - Use this header as the map of state ownership when auditing seek/read bugs.
  - Correlate each field with where it is initialized/reset in `init/start/stop`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-ugly/ext/dvdread/meson.build`

- **Purpose**: Build wiring for the `dvdread` plugin in Meson.
- **Important symbols/configuration**:
  - Option gate: `get_option('dvdread').require(gpl_allowed, ...)` enforces GPL opt-in.
  - Sources/headers lists and doc source aggregation into `plugin_sources`.
  - Dependency resolution: `dependency('dvdread', version: '>= 0.5.0', required: dvdread_opt)`.
  - Library target: `gstdvdread` built/installed only when `dvdread_dep.found()`, linked with `gstbase_dep`, `gmodule_dep`, `dvdread_dep`.
- **Dependencies**:
  - Meson options (`dvdread`, `gpl`) and plugin framework vars (`ugly_args`, `configinc`, `libsinc`, install dirs).
  - External system pkg: `dvdread >= 0.5.0`.
- **Integration role**:
  - Conditionally includes this plugin in gst-plugins-ugly build matrix.
  - Ensures GPL policy compliance and avoids hard failure when optional dependency is absent (unless explicitly required).
- **Risks**:
  - Build availability depends on distro packaging of `libdvdread`.
  - GPL gating can surprise users if `-Ddvdread=enabled` is set without `-Dgpl=enabled`.
- **Study notes**:
  - Debug missing plugin by checking both Meson options and dependency detection logs.
  - `plugin_sources` mapping is for documentation/introspection plumbing, not compilation behavior alone.

