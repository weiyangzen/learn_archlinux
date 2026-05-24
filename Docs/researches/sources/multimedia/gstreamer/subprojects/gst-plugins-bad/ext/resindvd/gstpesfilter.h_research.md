# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/gstpesfilter.h

Source group: `group-024310-d66006301a2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/gstmpegdefs.h`
- **Purpose:** Central constants/macros for MPEG-PS/TS parsing (start codes, stream types, PIDs, clock conversion, timestamp bitfield decode).
- **Important symbols/config:** `ID_*` start codes, `ST_*` stream type values (MPEG/DVD/Blu-ray/private), `CLOCK_BASE/CLOCK_FREQ`, `MPEGTIME_TO_GSTTIME`, `GSTTIME_TO_MPEGTIME`, `READ_TS`, custom flow aliases `GST_FLOW_NEED_MORE_DATA` / `GST_FLOW_LOST_SYNC`.
- **Dependencies:** Uses GStreamer core types/utilities (`gst_util_uint64_scale`, `GST_MSECOND`, custom flow enums) and GLib integer types.
- **Integration role:** Shared by demux and PES filter implementations; defines protocol vocabulary and time math consistency across the plugin.
- **Risks:** Macro-heavy parsing (`READ_TS`) can hide control flow (`goto`) and depends on caller-local names/labels; easy to misuse.
- **Study notes:** Treat this as the protocol contract file first when tracing parse logic in `gstmpegdemux.c` and `gstpesfilter.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/gstmpegdemux.c`
- **Purpose:** MPEG Program Stream demux element (`RsnDVDDemux`) that parses PS packets, extracts elementary streams, creates pads, timestamps buffers, and forwards DVD-specific control events.
- **Important symbols/config:** Pad templates for `application/x-resin-dvd` input and dynamic `video_%02x`/`audio_%02x`/`subpicture_%02x`; `SEGMENT_THRESHOLD`/`VIDEO_SEGMENT_THRESHOLD`; `SCR_MUNGE`; parsers `gst_flups_demux_parse_pack_start/sys_head/psm`; callbacks `gst_flups_demux_data_cb`, `gst_flups_demux_sink_event`, `gst_flups_demux_src_event/query`.
- **Dependencies:** GStreamer core/pads/events/segments/adapters, tag/pbutils/video libs; internal `gstpesfilter`; constants from `gstmpegdefs.h`.
- **Integration role:** Sits between `resindvdsrc` and decode/select pipeline in `resindvdbin`; converts raw PS into typed stream pads and propagates DVD custom events downstream.
- **Risks:** Complex sync recovery and SCR interpolation paths are sensitive to malformed streams; reverse-playback handling is partial; dynamic pad timing/no-more-pads logic may create corner-case races.
- **Study notes:** Follow chain flow in order: `chain -> resync -> parse pack/sys/psm or PES filter -> data_cb -> send_data`; then separately trace DVD event handling (`dvd-lang-codes`, track selection).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/gstmpegdemux.h`
- **Purpose:** Public/internal type declarations and state structs for the demux element and per-stream tracking.
- **Important symbols/config:** `GstFluPSDemux`, `GstFluPSStream`, stream limits (`GST_FLUPS_DEMUX_MAX_STREAMS/PSM`), DVD stream maxima, fields for SCR/mux-rate interpolation, segment state, stream maps.
- **Dependencies:** GStreamer core/base adapter and internal `gstpesfilter.h`.
- **Integration role:** Shared contract for demux implementation and registration/init calls from plugin/bin code.
- **Risks:** Macro typo likely present: `GST_IS_FLUPS_DEMUX_CLASS(obj)` references `klass` in body, which looks incorrect and could miscompile or mischeck.
- **Study notes:** The struct fields map almost one-to-one to runtime logic in `gstmpegdemux.c`; keeping this open while reading parser code helps.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/gstmpegdesc.c`
- **Purpose:** Lightweight MPEG descriptor block parser/utility (iterate, store, find descriptors).
- **Important symbols/config:** `gst_mpeg_descriptor_parse`, `_parse_1`, `gst_mpeg_descriptor_find`, `gst_mpeg_descriptor_nth`.
- **Dependencies:** GLib memory helpers and GStreamer debug logging.
- **Integration role:** Generic descriptor helper for MPEG metadata sections (usable by PSI/PMT-style consumers).
- **Risks:** Minimal validation beyond length framing; accepts only contiguous, internally consistent descriptor bytes.
- **Study notes:** Parsing is non-decoding: it stores raw descriptor payload and offers lookup helpers; semantic decode is done by macros in `gstmpegdesc.h`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/gstmpegdesc.h`
- **Purpose:** Descriptor tag constants and bitfield accessor macros for MPEG/DVB descriptors plus descriptor container type definition.
- **Important symbols/config:** `DESC_*` tag IDs (MPEG + DVB), accessor macros (e.g., `DESC_ISO_639_LANGUAGE_*`, `DESC_CA_PID`), `GstMPEGDescriptor` struct and API declarations.
- **Dependencies:** GLib types and GStreamer endian read macros.
- **Integration role:** Declarative metadata decoding layer used with raw descriptor bytes parsed by `gstmpegdesc.c`.
- **Risks:** `GstMPEGDescriptor.data_length` is `guint8`; larger descriptor blobs can truncate length bookkeeping.
- **Study notes:** Macro names map closely to spec fields; fast for parsing but no bounds guards in macros, so caller must validate sizes first.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/gstpesfilter.c`
- **Purpose:** Stateful PES parser/filter that splits headers from payload, extracts PTS/DTS, and pushes payload via callback.
- **Important symbols/config:** State machine `STATE_HEADER_PARSE/DATA_PUSH/DATA_SKIP`; `gst_pes_filter_parse/process/push`; unbounded packet handling (`length==0` for video/extended cases); callback dispatch via `data_cb`.
- **Dependencies:** GStreamer adapters/buffers/logging; MPEG constants/macros from `gstmpegdefs.h`.
- **Integration role:** Core parser engine used by `gstmpegdemux` to handle PES units without duplicating bitstream logic.
- **Risks:** Header parsing has many branches and assumptions; malformed streams can force frequent resync/lost-sync churn; comments indicate known hacks (start_code-based unbounded logic).
- **Study notes:** Understand `gather_pes` and `allow_unbounded` behavior first; those flags significantly change buffering/latency and sync behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/gstpesfilter.h`
- **Purpose:** PES filter API/type definitions for embeddable parser state.
- **Important symbols/config:** `GstPESFilter` struct, callback types (`GstPESFilterData`, `GstPESFilterResync`), state enum, lifecycle API (`init/uninit/flush/drain`).
- **Dependencies:** GStreamer core and adapter.
- **Integration role:** Allows demux to own parser state while injecting adapter and callback behavior.
- **Risks:** Public struct is mutable; incorrect external mutation can break parser invariants.
- **Study notes:** `adapter_offset` pointer lets caller track byte positions centrally, which is used for SCR interpolation in demux.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/meson.build`
- **Purpose:** Build wiring for the `resindvd` plugin/library and conditional dependency gating.
- **Important symbols/config:** `resindvd_opt` + GPL gating, source/header lists, `dvdnav`/`dvdread` minimum versions (`>=4.1.2`), shared library target `gstresindvd`.
- **Dependencies:** GStreamer deps (`gstvideo`, `gstpbutils`, `gsttag`), `gmodule`, `dvdnav`, `dvdread`.
- **Integration role:** Only builds plugin when both DVD libs are found and GPL option permits.
- **Risks:** Feature silently absent when deps unavailable; behavior depends on Meson options and system packages.
- **Study notes:** If runtime element is missing, check Meson option `-Dgpl=enabled` and discovery of both dvd deps.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/plugin.c`
- **Purpose:** Plugin entry point and metadata registration.
- **Important symbols/config:** `plugin_init` registers `rsndvdbin`; `GST_PLUGIN_DEFINE` declares `resindvd` plugin metadata/license.
- **Dependencies:** GStreamer plugin API plus `resindvdbin` and demux init path (indirect via bin init).
- **Integration role:** Minimal top-level loader glue so GStreamer can discover and instantiate the DVD bin element.
- **Risks:** None significant here; registration scope is intentionally narrow.
- **Study notes:** Actual sub-element registration is delegated to `rsndvdbin_element_init` in `resindvdbin.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/resin-play`
- **Purpose:** Example shell pipeline launcher for DVD playback using `rsndvdbin`.
- **Important symbols/config:** Optional `device` arg; pipeline routes `dvdspu` composition and audio playback.
- **Dependencies:** `gst-launch-1.0`, `rsndvdbin`, `dvdspu`, video/audio sinks and converters.
- **Integration role:** Manual test harness for plugin behavior and stream wiring.
- **Risks:** Uses X11-specific sink (`ximagesink`); not portable to headless/Wayland without changes.
- **Study notes:** Good quick smoke test for pad exposure and subtitle composition.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/resin-play2`
- **Purpose:** Alternate launcher with deinterlacing and different video sink behavior.
- **Important symbols/config:** Adds `deinterlace`; uses `xvimagesink` and disables forced aspect ratio.
- **Dependencies:** Same as `resin-play` plus available `xvimagesink`.
- **Integration role:** Variant playback profile useful for interlaced DVD content.
- **Risks:** Requires XVideo support; may fail on modern systems lacking XV.
- **Study notes:** Compare with `resin-play` when debugging visual output differences.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/resindvdbin.c`
- **Purpose:** High-level DVD playback bin that assembles source, demux, queues/selectors, decode chain, and exports unified `video/audio/subpicture` pads.
- **Important symbols/config:** Dynamic piece creation (`try_create_piece`), demux pad handling (`demux_pad_added`), preroll gating via pad probes (`dvdbin_pad_blocked_cb`), URI handler (`dvd://`), element graph built in `create_elements`.
- **Dependencies:** GStreamer bin/URI APIs, missing-plugin helpers, navigation/video/audio APIs, custom elements (`resindvdsrc`, `rsninputselector`, `rsndec`, `rsnparsetter`), and demux type.
- **Integration role:** User-facing element `rsndvdbin`; encapsulates complexity of stream selection/decoder setup and synchronizes no-more-pads behavior.
- **Risks:** Dynamic graph construction + pad blocking introduces ordering sensitivity; missing decoders produce partial outputs (`audio_broken` path).
- **Study notes:** For behavior issues, inspect `create_elements`, then `demux_pad_added`, then no-more-pads/preroll lock interactions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/resindvdbin.h`
- **Purpose:** Type/struct definitions for `RsnDvdBin`.
- **Important symbols/config:** `DVD_ELEM_*` indices for internal piece array, ghost pad pointers, state booleans (`video_added`, `audio_broken`, etc.), locks, requested MQ pad list.
- **Dependencies:** GStreamer core.
- **Integration role:** Shared state layout used by bin implementation and registration macros.
- **Risks:** Index-based `pieces[]` management is compact but brittle if enum/order changes.
- **Study notes:** Keep enum map handy when reading graph creation/removal logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/resindvdsrc.c`
- **Purpose:** DVD navigation source element built on `libdvdnav`/`libdvdread`; emits `application/x-resin-dvd` PS blocks and DVD control events, handles seeks/navigation/highlights/stills.
- **Important symbols/config:** BaseSrc overrides (`start/stop/create/event/query/do_seek`), custom formats (`rsndvdsrc-internal`, `title`, `chapter`), nav event generation (`dvd-lang-codes`, track select, clut/highlight), pending NAV packet scheduling against pipeline clock.
- **Dependencies:** GStreamer base/video/navigation/tag APIs; `dvdnav` and `dvdread` IFO/nav structs; GLib sync primitives.
- **Integration role:** Upstream producer for `gstmpegdemux`; authoritative source of DVD VM events and stream metadata used by demux/selectors.
- **Risks:** Concurrency complexity (`dvd_lock`, `branch_lock`, `still_cond`), many state flags, timed still and flush-seek interactions; subtle deadlock/race potential if modified carelessly.
- **Study notes:** Trace core lifecycle in this order: `start` setup -> `create` loop (`prepare_next_block`/`step`) -> event/query handlers -> seek path; NAV packet deferred activation is key for correct highlight timing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/resindvdsrc.h`
- **Purpose:** Type and full runtime-state declaration for `resinDvdSrc`.
- **Important symbols/config:** Locks/conds, dvdnav/dvdread handles, cached VMG/VTS attrs, playback location fields, pending events, NAV scheduling queue, highlight/button state, format/time tracking.
- **Dependencies:** GStreamer BaseSrc, dvdnav, dvdread headers.
- **Integration role:** Defines all mutable state consumed across source control/data paths.
- **Risks:** Large mutable struct with interdependent fields; correctness depends on lock discipline documented only implicitly in code.
- **Study notes:** When auditing bugs, map each field to its lock domain (`dvd_lock` vs `branch_lock`) before reasoning about state transitions.

