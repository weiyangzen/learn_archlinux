# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/decodebin_next/uridecodebin3-select-all.c

Source group: `group-024850-a8baee990151`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/decodebin_next/decodebin3.c`

- **Purpose:** Standalone `decodebin3` test app that builds a manual pipeline (`src -> decodebin3 -> playsink`), inspects `GstStreamCollection`, and periodically cycles selected audio/video/text streams via `GST_EVENT_SELECT_STREAMS`.
- **Important symbols/config:**
  - `MyDataStruct` holds pipeline objects, current collection, current per-type indices, and timeout state.
  - `dump_collection()` + `print_tag_foreach()` print stream IDs, caps, flags, tags.
  - `_on_bus_message()` handles `ERROR`, `EOS`, `STREAM_COLLECTION`; installs `stream-notify` callback and starts a 5s timer for switching.
  - `switch_streams()` selects next stream ID for each type and sends `gst_event_new_select_streams()` to the pipeline.
  - `decodebin_pad_added_cb()` routes `video_*`/`audio_*`/`text_*` pads into requested `playsink` sink pads.
- **Dependencies:** GLib main loop/signals/lists; GStreamer core (`GstElement`, `GstBus`, stream APIs); runtime plugin availability for `decodebin3`, `playsink`, and URI source elements.
- **Integration role:** Example/test fixture in gst-plugins-base for validating dynamic stream discovery/selection behavior of decodebin3 with one or multiple input URIs.
- **Risks/limitations:**
  - Fixed arrays `videos[256]`, `audios[256]`, `texts[256]` can overflow with pathological stream counts.
  - `streams` list from `g_list_append()` is not freed in `switch_streams()` (minor leak in long-running tests).
  - Requested playsink pads and some pads from extra sources are not explicitly unreffed/released.
  - Multi-source linking via `sink_%u` is exercised, but error handling/cleanup is intentionally minimal.
- **Study notes:** Good reference for decodebin3 stream-selection flow (`STREAM_COLLECTION` -> choose IDs -> `SELECT_STREAMS` event), but not production-grade lifecycle/memory management.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/decodebin_next/meson.build`

- **Purpose:** Builds three decodebin-next example executables: `decodebin3`, `playbin-test`, `uridecodebin3-select-all`.
- **Important symbols/config:**
  - `foreach example : [...]` loop generates each executable from `@0@.c`.
  - Uses `gst_plugins_base_args`, includes `[configinc, libsinc]`, dependency `[gst_dep]`.
  - `install: false` marks binaries as test/examples only, not installed artifacts.
- **Dependencies:** Meson build context variables from parent project (`gst_plugins_base_args`, include dirs, `gst_dep`).
- **Integration role:** Registers this folder’s sample programs into the gst-plugins-base build graph for local testing and CI example compilation.
- **Risks/limitations:** Tight coupling to parent Meson variables; missing/renamed variables would break build generation.
- **Study notes:** This file confirms intended usage scope: compile-time validation and manual test tooling, not shipped binaries.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/decodebin_next/playbin-test.c`

- **Purpose:** `playbin3`-based test app for stream collection/selection behavior without manually wiring decode chains.
- **Important symbols/config:**
  - `MyDataStruct` tracks `playbin3`, bus/mainloop, current `GstStreamCollection`, per-type selection indices.
  - `cmdline_to_uri()` accepts either URI or local path (`gst_filename_to_uri`).
  - `_on_bus_message()` handles `STREAM_COLLECTION` similarly to `decodebin3.c`, plus `STREAMS_SELECTED` logging of chosen streams and seqnum.
  - `switch_streams()` rotates selected streams every 5s and **does free** the temporary `GList`.
  - Optional second argument sets `suburi` (auxiliary/subtitle input).
- **Dependencies:** GLib + GStreamer; runtime `playbin3` support and relevant sink/decoder plugins.
- **Integration role:** Higher-level companion test demonstrating stream-selection semantics through `playbin3` abstraction and selected-stream bus reporting.
- **Risks/limitations:**
  - Uses fixed-size per-type arrays of 256 streams.
  - In `STREAMS_SELECTED` case, no `break` before `default` (benign here, but style hazard).
  - Minimal object cleanup (`data` not freed); acceptable for short-lived sample app.
- **Study notes:** Useful to compare against manual decodebin sample: same selection concepts, less plumbing, and explicit `STREAMS_SELECTED` observability.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/decodebin_next/uridecodebin3-select-all.c`

- **Purpose:** `uridecodebin3` test that actively selects **all audio/video streams** from a collection and dynamically creates per-pad playback branches.
- **Important symbols/config:**
  - `AppData` stores pipeline, decodebin, and current collection.
  - `activate_all_av_streams()` scans stream types, builds stream-ID list for all video/audio streams, sends `select-streams` event to `decodebin`.
  - `_on_bus_message()` reacts to `STREAM_COLLECTION`, replaces collection, attaches `stream-notify`, and triggers all-AV activation.
  - `decodebin_pad_added_cb()` inspects `gst_pad_get_stream()` type and constructs sink chain:
    - Video: `queue -> videoconvert -> autovideosink`
    - Audio: `queue -> audioconvert -> audioresample -> autoaudiosink`
    - Non-AV streams ignored.
  - Uses `gst_element_sync_state_with_parent()` for late-added branch activation.
- **Dependencies:** GLib + GStreamer core and plugin elements (`uridecodebin3`, queue/convert/resample/auto sinks).
- **Integration role:** Demonstrates multi-stream exposure mode and dynamic branch creation pattern for uridecodebin3, useful for validating “select many streams” behavior.
- **Risks/limitations:**
  - Stream ID `GList` is not freed after sending select event (leak in looped usage).
  - Repeated pad-added events can create many sink chains; no teardown/reuse strategy.
  - Error paths quit main loop quickly, with partial cleanup only.
  - No caps/compatibility checks around `gst_pad_link`/`gst_element_link_many` return values.
- **Study notes:** Best example here for dynamic runtime topology changes and explicit all-stream activation; treat as behavioral test code, not production pipeline management pattern.

