# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/python/basic-tutorial-1.py

Source group: `group-023849-9d3767702b14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/python/basic-tutorial-1.py`
- **Purpose:** Minimal “hello world” playback example using one `playbin` pipeline and blocking until `ERROR`/`EOS`.
- **Important symbols/config:**
  - `Gst.parse_launch("playbin uri=...sintel_trailer-480p.webm")`
  - Bus wait: `bus.timed_pop_filtered(Gst.CLOCK_TIME_NONE, ERROR | EOS)`
  - Lifecycle: `PLAYING -> NULL`
- **Dependencies:** PyGObject (`gi`), GStreamer 1.0 runtime/plugins, network access to the hardcoded remote WebM URI.
- **Integration role:** Baseline tutorial showing the shortest path from init to playback and teardown.
- **Risks / caveats:** No explicit error parsing; blocking wait can hang indefinitely if neither `EOS` nor `ERROR` arrives; unused imports (`GObject`, `GLib`).
- **Study notes:** Good reference for state transitions and bus blocking pattern before moving to manual element graphs.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/python/basic-tutorial-2.py`
- **Purpose:** Introduces manual element creation/linking and property configuration (`videotestsrc -> autovideosink`).
- **Important symbols/config:**
  - `Gst.ElementFactory.make(...)`, `Gst.Pipeline.new(...)`
  - `source.props.pattern = 0`
  - State-change return check with `Gst.StateChangeReturn.FAILURE`
  - Error parsing via `msg.parse_error()`
- **Dependencies:** Same Python/GStreamer stack; requires video sink plugin availability.
- **Integration role:** Demonstrates explicit pipeline assembly and robust failure checks vs tutorial 1’s `parse_launch`.
- **Risks / caveats:** Infinite bus wait (`CLOCK_TIME_NONE`) if no terminal message; unused `GLib`/`GObject` imports.
- **Study notes:** Key script for learning element factory usage, link validation, and structured bus error handling.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/python/basic-tutorial-3.py`
- **Purpose:** Demonstrates dynamic pad handling with `uridecodebin` for runtime linking of decoded audio to a fixed chain.
- **Important symbols/config:**
  - Callback: `pad_added_handler(src, new_pad)`
  - Type gate: only link pads whose caps start with `"audio/x-raw"`
  - Pipeline: `uridecodebin -> audioconvert -> audioresample -> autoaudiosink`
  - Bus loop watches `STATE_CHANGED | ERROR | EOS`
- **Dependencies:** Decode plugins for remote WebM, audio conversion/resample/sink plugins, network for URI.
- **Integration role:** Teaches dynamic linking, caps inspection, and selective stream routing.
- **Risks / caveats:**
  - `sys.exit()` inside pad callback when already linked is abrupt for event-driven code.
  - Callback relies on global `convert` (tight coupling).
  - `logger.info("Pipeline state changed from", old_state, "to", new_state)` uses logging args incorrectly (format string mismatch risk).
- **Study notes:** Core pattern for any demux/decode scenario where pads appear asynchronously.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/python/basic-tutorial-4.py`
- **Purpose:** Class-based playback loop adding position/duration querying and conditional seeking.
- **Important symbols/config:**
  - Class `Tutorial4` state flags: `playing`, `terminate`, `seek_enabled`, `seek_done`, `duration`
  - Periodic poll (`100 * Gst.MSECOND`) with bus and idle-time position queries
  - Seeking intent: after 10s, seek to 30s with `seek_simple(... FLUSH | KEY_UNIT ...)`
  - `handle_message()` handles `ERROR/EOS/DURATION_CHANGED/STATE_CHANGED`
- **Dependencies:** `playbin`, bus/query APIs, remote WebM URI, network access.
- **Integration role:** Progresses from simple playback to interactive playback control logic (queries + seek capability detection).
- **Risks / caveats (notable correctness issues):**
  - Uses `seek_done` instead of `self.seek_done` in loop (scope bug).
  - Sets local `playing` instead of `self.playing` in `handle_message` (state bug).
  - Sets local `seek_enabled` from query parse, not `self.seek_enabled` (seeking never enabled at instance level).
  - These bugs can prevent intended seek flow and make condition logic inconsistent.
- **Study notes:** Conceptually valuable for query/seek workflow, but should be treated as pedagogical and corrected before reuse.

