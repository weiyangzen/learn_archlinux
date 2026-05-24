# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstdecodebin3.c

Source group: `group-024803-93710e17a120`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstdecodebin3.c`

### Purpose
`decodebin3` is a stream-aware autoplugging decode bin that:
- accepts one main sink pad plus request sink pads (`sink_%u`),
- normalizes incoming content to elementary streams via `parsebin` (or `identity` passthrough when possible),
- routes all streams through a single `multiqueue`,
- dynamically creates/reuses decoder/output paths, and
- supports runtime stream selection via `GstStreamCollection` + `GST_EVENT_SELECT_STREAMS`.

It is explicitly designed for dynamic stream switching with decoder reuse and minimal churn.

### Important symbols and configuration
- Core type/registration:
  - `G_DEFINE_TYPE (GstDecodebin3, ...)`
  - `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE (decodebin3, ...)`
- Main state objects:
  - `GstDecodebin3` (global bin state, locks, inputs/slots/outputs/collections, factory caches)
  - `DecodebinInput` (per sink input, parsebin/identity, collection and group-id tracking)
  - `DecodebinInputStream` (per parsebin/identity src pad)
  - `MultiQueueSlot` (one `multiqueue` sink/src pair + stream/output association)
  - `DecodebinOutputStream` (decoder + exposed ghost src pad)
  - `DecodebinCollection` (collection + requested selection + switching metadata)
- Key locks:
  - `input_lock`: input list, posting coordination, group-id recalculation.
  - `selection_lock`: input streams, slots, output streams, collection switching.
  - `factories_lock`: decoder/decodable factory cache.
- Pad templates:
  - inputs: `sink` (always), `sink_%u` (request)
  - outputs: `video_%u`, `audio_%u`, `text_%u`, `metadata_%u` (since 1.28), fallback `src_%u`
- Property:
  - `caps`: decode target caps stop-point (default raw caps from `DEFAULT_RAW_CAPS`).
- Signals:
  - `select-stream` (returns `1/0/-1` hint),
  - `about-to-finish` (all inputs drained).

### Dependencies
- GLib/GObject threading and collections (`GMutex`, `GCond`, `GList`).
- GStreamer core (`GstBin`, pads, probes, events, messages, queries, state transitions).
- GStreamer pbutils for missing-plugin/decoder messages.
- Internal playback helpers (`gstplaybackelements.h`, `gstplaybackutils.h`, `gstrawcaps.h`).
- Runtime element dependencies:
  - mandatory `multiqueue`,
  - dynamic `parsebin`/`identity`,
  - decoder factories discovered from registry (`GST_ELEMENT_FACTORY_TYPE_DECODABLE`).

### Integration role
- Sits between upstream demux/parser/source and downstream raw-consumers.
- Consumes upstream collection/stream metadata, merges per-input collections, and republishes unified `GST_MESSAGE_STREAM_COLLECTION`.
- Handles downstream/app `SELECT_STREAMS` both via bin `send_event` and ghost-pad upstream probes.
- Adds stream-id context to warnings/errors/info coming from decoder subtree.
- Manages latency feedback (`GST_MESSAGE_LATENCY`) to tune `multiqueue` interleave (`min-interleave-time`).

### Risks and edge cases
- Concurrency complexity:
  - heavy lock/probe interplay; wrong lock ordering or async callbacks can cause races/deadlocks.
- Probe-driven switching:
  - slot removal is partly async (`gst_object_call_async`), with comments noting possible transient flow before unlink completion.
- Identity vs parsebin path:
  - switching from passthrough identity to parsebin after startup is explicitly unsupported (hard error path).
- Selection mode mixing:
  - if any input is “upstream selectable”, bin forces upstream-selection behavior globally; code comments note mixed-mode may break.
- Stream collection churn:
  - intermediate collection drop logic assumes update semantics; incorrect assumptions could drop/skip selections.
- Query interception:
  - aggressive `CAPS`/`ACCEPT_CAPS` handling on probes may mask downstream constraints if logic regresses.
- Decoder candidate handling:
  - temporary storage of decoder error/latency messages requires careful cleanup to avoid stale ownership/leaks.

### Study notes
- Read flow in this order:
  1. `sink_event_function` / `gst_decodebin3_input_pad_link`
  2. `gst_decodebin_input_add_stream` + `gst_decodebin_input_stream_src_probe`
  3. `gst_decodebin_get_slot_for_input_stream_locked` / `create_new_slot`
  4. `multiqueue_src_probe` + `mq_slot_handle_stream_start`
  5. `handle_stream_switch` / `mq_slot_reassign`
  6. `db_output_stream_reconfigure` / `db_output_stream_setup_decoder`
- Key invariant to track while reading:
  - **requested selection** vs **currently active slot/output mapping** vs **pending reassignment (`to_activate`)**.
- Implementation style is event/probe/state-machine heavy; correctness depends more on temporal ordering than on single-function logic.

