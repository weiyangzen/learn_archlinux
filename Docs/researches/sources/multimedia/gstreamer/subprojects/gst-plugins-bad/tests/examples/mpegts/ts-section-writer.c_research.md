# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/mpegts/ts-section-writer.c

Source group: `group-024660-27572543833a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/mpegts/meson.build`
- **Purpose:** Builds four MPEG-TS example executables for tests/examples.
- **Important symbols/config:** Iterates fixed source list; executable name is derived from filename stem and `underscorify()`.
- **Dependencies:** `gstmpegts_dep`, `configinc`, and shared `gst_plugins_bad_args`; adds `-DGST_USE_UNSTABLE_API`.
- **Integration role:** Hooks example programs into Meson build without installation (`install: false`), so they are dev/test artifacts.
- **Risks:** Unstable API flag means future GStreamer API changes can break these examples; build depends on plugin-bad-specific compiler args.
- **Study notes:** Good entrypoint to see which MPEG-TS samples are considered canonical in this subtree.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/mpegts/ts-parser.c`
- **Purpose:** CLI sample that runs an arbitrary pipeline and prints parsed MPEG-TS section/table/descriptor details from bus messages.
- **Important symbols/config:**  
  - `DUMP_DESCRIPTORS` toggles raw descriptor hex dump.  
  - `_on_bus_message()` handles `GST_MESSAGE_ELEMENT` via `gst_message_parse_mpegts_section()`.  
  - `dump_section()` dispatches per section type (PAT/PMT/NIT/SDT/EIT/TOT/TDT/ATSC/SCTE, etc.).  
  - Large descriptor parser surface in `dump_generic_descriptor()` plus table-specific dump helpers.
- **Dependencies:** GLib/GObject (`GPtrArray`, `GArray`, enum reflection), GStreamer core, `gst/mpegts` API, unstable MPEG-TS enum/type coverage.
- **Integration role:** Acts as a diagnostics/inspection tool for MPEG-TS PSI/SI metadata across DVB/ATSC/SCTE flows; useful for validating muxers/demuxers.
- **Risks:**  
  - Extensive manual printing logic is brittle against new descriptor/table variants.  
  - Heavy reliance on unstable/extended MPEG-TS types.  
  - Output-volume/perf overhead on streams with frequent section updates.
- **Study notes:**  
  - The `g_type_class_ref(...)` block is a deliberate preload hack so enum nicknames resolve consistently.  
  - Good map of which parser helpers exist in `gst_mpegts_descriptor_parse_*` APIs.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/mpegts/ts-scte-writer.c`
- **Purpose:** Demonstrates injecting SCTE-35 splice-out/splice-in events into `mpegtsmux`.
- **Important symbols/config:**  
  - `PIPELINE_STR` sets `scte-35-pid=123` and periodic null intervals.  
  - `send_splice()` uses `gst_mpegts_scte_splice_out_new()` / `_splice_in_new()`, wraps with `gst_mpegts_section_from_scte_sit()`, then `gst_mpegts_section_send_event()`.  
  - Timers schedule splice-out at +1s, splice-in +30s later.
- **Dependencies:** GStreamer core + MPEG-TS helper API; encoder/muxer elements in pipeline string (`x264enc`, `mpegtsmux`).
- **Integration role:** Reference for ad insertion signaling workflows and mux event injection timing.
- **Risks:**  
  - Callback user data is raw `mux` pointer with no destroy-notify; lifecycle assumptions depend on pipeline staying alive.  
  - Hardcoded PIDs/timing and long pipeline string reduce portability.
- **Study notes:** Shows event-based control-plane injection, not buffer-payload manipulation.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/mpegts/ts-section-writer.c`
- **Purpose:** Minimal example of constructing and injecting an SDT section into `mpegtsmux`.
- **Important symbols/config:**  
  - `advertise_service()` builds `GstMpegtsSDT`, one `GstMpegtsSDTService`, adds DVB service descriptor via `gst_mpegts_descriptor_from_dvb_service()`, then sends section event.
- **Dependencies:** GStreamer core + MPEG-TS API; pipeline uses `videotestsrc ! x264enc ! mpegtsmux`.
- **Integration role:** Demonstrates custom SI metadata authoring for service advertisement.
- **Risks:**  
  - `running_status = GST_MPEGTS_RUNNING_STATUS_RUNNING + service_id` can produce invalid enum values.  
  - Hardcoded IDs/names are demo-only and not standards-safe for real multiplexes.
- **Study notes:** Clean small template for “build section -> send event -> mux consumes” flow.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/mpegts/tsmux-prog-map.c`
- **Purpose:** Shows how to configure `mpegtsmux` `prog-map` to assign sink pads to a specific program/PMT/PCR.
- **Important symbols/config:**  
  - `TEST_PIPELINE` names pads (`sink_101`, `sink_102`) to force ES PIDs 101/102.  
  - `prog_map` `GstStructure` `"x-prog-map"` sets stream-to-program mapping (`2`), `PMT_2=100`, `PCR_2="sink_101"`.  
  - `g_object_set(muxer, "prog-map", prog_map, NULL)`.
- **Dependencies:** GStreamer core; pipeline needs AAC/H264 encoders/parsers present (`fdkaacenc`, `aacparse`, `x264enc`, `mpegtsmux`).
- **Integration role:** Practical reference for multi-program TS layout control from application code.
- **Risks:**  
  - Demo omits cleanup for `muxer` ref and `prog_map` structure after set (minor leak in sample context).  
  - Depends on exact pad naming convention and element availability.
- **Study notes:** Useful when default mux program assignment is insufficient and deterministic PMT/PCR/PID planning is required.

