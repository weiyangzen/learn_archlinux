# Research: sources/multimedia/gstreamer/subprojects/gst-docs/markdown/application-development/advanced/pipeline-manipulation.md

Source group: `group-023932-c1f94cdbc3e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/application-development/advanced/autoplugging.md`
- **Purpose:** Explains the concepts behind automatic pipeline construction: media-type identification (`GstCaps`/caps), typefinding, and dynamic decoder/demux selection.
- **Important symbols/config:** `typefind` element, `"have-type"` signal, typefinder plugin registration (media type + optional extensions + detection function), `gst_caps_to_string()`.
- **Dependencies:** GStreamer core concepts (pads/caps/registry), bus handling, GLib main loop/thread context (`g_idle_add()` in callback).
- **Integration role:** Conceptual bridge from manual pipelines to higher-level autopluggers (`playbin`/playback components), and basis for dynamic decode/transcode flows.
- **Risks/footguns:** Typefind callbacks run in pipeline thread context; direct main-loop actions from that context can be unsafe. Unknown or weakly identifiable streams produce typefind errors and halt processing.
- **Study notes:** Distinguish “type detection” from “autoplugging decision”; registry metadata is what enables extensibility without app changes.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/application-development/advanced/buffering.md`
- **Purpose:** Describes buffering models and application state-handling for smooth playback under variable input rates.
- **Important symbols/config:** `GST_MESSAGE_BUFFERING`, `gst_message_parse_buffering()`, queue2 low/high watermarks, `max-size-time`, `use-rate-estimate`, playbin buffering flags/duration, `BUFFERING` query fields.
- **Dependencies:** Bus message loop, pipeline state transitions (`PAUSED` during buffering, `PLAYING` at 100%), live/non-live distinction.
- **Integration role:** Operational guidance for streaming UX: startup buffering, rebuffering, progressive download, timeshift, and latency buffering in live pipelines.
- **Risks/footguns:** Incorrect live handling (pausing live pipeline on buffering) is wrong; poor watermark sizing causes frequent rebuffering or long startup; relying on unknown duration limits strategy choices.
- **Study notes:** “No-rebuffer” strategy combines buffering query + position/duration math; download mode is best when total length is known and local storage is acceptable.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/application-development/advanced/clocks.md`
- **Purpose:** Defines GStreamer synchronization model: clock time, running-time, stream-time, latency, and clock-provider behavior.
- **Important symbols/config:** `GstClock`, `gst_clock_get_time()`, base-time, `gst_segment_to_running_time()`, `NEW_CLOCK`/`CLOCK_LOST`/`LATENCY` bus messages and queries/events.
- **Dependencies:** `SEGMENT` events + buffer timestamps + sink synchronization, pipeline clock distribution to all elements.
- **Integration role:** Core timing model underpinning playback sync, live capture/playback, muxing, and low-latency streaming correctness.
- **Risks/footguns:** Confusing stream-time with running-time causes sync bugs; clock-provider changes require app reaction (`PAUSED`→`PLAYING` on `CLOCK_LOST`); dynamic latency updates may cause glitches.
- **Study notes:** Non-live typically timestamps from running-time 0 (reset after flush seek); live sources must timestamp against current pipeline running-time at capture time.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/application-development/advanced/dparams.md`
- **Purpose:** Introduces time-based property automation via controller subsystem rather than ad-hoc `g_object_set()` timing.
- **Important symbols/config:** `GstControlSource`, `GstControlBinding`, `gst_object_add_control_binding()`, `GstInterpolationControlSource`, `GstTimedValueControlSource`, interpolation `mode`.
- **Dependencies:** `gstcontroller` library and headers (`gstreamer-controller-1.0`), `GstObject` control infrastructure.
- **Integration role:** Enables deterministic stream-time parameter curves (volume/effect/etc.) and reusable automation logic across elements.
- **Risks/footguns:** Property-range mapping can surprise (example: volume 0.0–10.0); live manual overrides via `g_object_set()` are temporary and may be overwritten by future control points or continuous sources (LFO).
- **Study notes:** Control points persist and replay under segmented looping; one control source can drive multiple properties via separate bindings.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/application-development/advanced/index.md`
- **Purpose:** Section index introducing “advanced concepts” scope and expected reader progression beyond basics.
- **Important symbols/config:** No APIs; framing document.
- **Dependencies:** Prior basics chapters; later advanced chapters.
- **Integration role:** Navigation and expectation-setting: some chapters are internal theory, others are app-facing techniques.
- **Risks/footguns:** Minimal technical risk; potential reader risk is underestimating which internal topics are practically required.
- **Study notes:** Use as map: prioritize interaction-focused chapters (events/queries/metadata/dynamic params) for application work.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/application-development/advanced/interfaces.md`
- **Purpose:** Introduces `GTypeInterface`-based interaction points when plain GObject properties are insufficient.
- **Important symbols/config:** `GstURIHandler`, `gst_element_make_from_uri()`, `GST_URI_SRC`/`GST_URI_SINK`, `GstColorBalance`, `GstVideoOverlay`, plus catalog of other interfaces.
- **Dependencies:** GLib URI helpers (`g_filename_to_uri()`, `g_uri_to_filename()`), plugin implementations of interfaces.
- **Integration role:** Standardizes capability discovery and control (URI sources/sinks, video embedding, color controls, navigation, presets, tags, volume, orientation, etc.).
- **Risks/footguns:** Interface support is element-specific; app must probe capabilities instead of assuming availability. URI scheme handling depends on installed plugins.
- **Study notes:** `GstVideoOverlay` is central for embedding playback in app windows; `GstURIHandler` decouples URI scheme from concrete element choice.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/application-development/advanced/metadata.md`
- **Purpose:** Covers metadata read/write patterns: semantic tags vs technical stream info.
- **Important symbols/config:** `GST_MESSAGE_TAG`, `gst_message_parse_tag()`, `gst_tag_list_merge()` with `GST_TAG_MERGE_PREPEND`, negotiated caps from pads for stream-info, `GstTagSetter` for writing.
- **Dependencies:** Bus consumption loop, dynamic pad linking (`uridecodebin`), tag-aware encoders/muxers.
- **Integration role:** Enables player UI metadata display and transcoding pipelines that preserve/modify tags.
- **Risks/footguns:** Tag messages can arrive multiple times and require aggregation/reset policy (new track or periodic reset for radio); wrong merge policy can surface stale values.
- **Study notes:** Iterate pipeline elements by `GST_TYPE_TAG_SETTER` to find writable tag endpoints; tag propagation through pipelines is a useful built-in behavior.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/application-development/advanced/pipeline-manipulation.md`
- **Purpose:** Deep guide to runtime pipeline control: pad probes, partial preroll/segment playback, `appsrc`/`appsink`, caps forcing, and dynamic graph changes.
- **Important symbols/config:** `gst_pad_add_probe()` + probe types (`BUFFER`, `EVENT_*`, `QUERY_*`, `BLOCK`, `IDLE`), `GST_PAD_PROBE_*` return codes, `appsrc` properties (`stream-type`, `caps`, `is-live`, `format`, `max-bytes`, `block`), `appsink` properties (`max-buffers`, `drop`, `emit-signals`, `caps`, `sync`, `qos`), `capsfilter`/`RECONFIGURE`.
- **Dependencies:** Strong understanding of states, threading contexts, event/query flow, negotiation, EOS handling, and bus messaging.
- **Integration role:** Reference for advanced app-controlled media workflows where stock high-level bins are insufficient.
- **Risks/footguns:** Probe callbacks run in streaming threads (avoid GUI/state changes there); unlinking without blocking causes fatal errors; removing elements without EOS drain can lose/corrupt output (especially muxers/encoders); dynamic renegotiation can fail without converters.
- **Study notes:** Prefer custom elements for heavy data mutation; `identity` handoff is lighter for inspection; dynamic replacement pattern is block → drain(EOS) → relink → state sync → unblock.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/application-development/advanced/queryevents.md`
- **Purpose:** Explains progress tracking queries and seek events for user-visible navigation/control.
- **Important symbols/config:** `gst_element_query_position()`, `gst_element_query_duration()`, `gst_element_seek()`, `gst_element_seek_simple()`, seek flags/types (`GST_SEEK_FLAG_FLUSH`, `GST_SEEK_TYPE_SET/NONE`, rate semantics).
- **Dependencies:** Pipeline dispatch of queries/events through sinks/demux/source; bus (`ASYNC_DONE`) or `gst_element_get_state()` for seek completion observation.
- **Integration role:** Core for media-player sliders, duration labels, and transcoding progress indicators.
- **Risks/footguns:** Non-flushing seeks in `PAUSED` can deadlock; assuming seek completion at function return is incorrect; reverse-rate semantics invert start/stop interpretation.
- **Study notes:** High-frequency UI seeking is supported, but pipeline re-preroll/redecode behavior explains visible latency and transient states.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/application-development/advanced/threads.md`
- **Purpose:** Describes GStreamer threading model, thread boundary usage, and app-level thread customization hooks.
- **Important symbols/config:** `STREAM_STATUS` bus messages (`CREATE`, enter/leave/start/pause/stop/destroy), `GstTask`, `GstTaskPool`, `gst_task_set_pool()`, queue element thresholds.
- **Dependencies:** Sync bus message handling for timely task-pool injection; pthread/OS scheduling APIs for custom priorities.
- **Integration role:** Helps tune robustness/latency/perf for streaming threads and explains when to introduce explicit thread boundaries (`queue`).
- **Risks/footguns:** Custom RT scheduling may require elevated privileges and can fail state changes; over-threading adds overhead; misconfigured queue limits can block or drop unexpectedly.
- **Study notes:** Use thread forcing selectively (buffering isolation, independent sink timing). Owner in `STREAM_STATUS` helps map thread purpose in multi-thread pipelines.

