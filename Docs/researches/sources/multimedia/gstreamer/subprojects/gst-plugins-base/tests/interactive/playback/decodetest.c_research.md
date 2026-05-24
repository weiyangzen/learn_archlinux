# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/playback/decodetest.c

Source group: `group-024883-aa9884c1c1bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `decodetest.c`
- **Purpose:** Minimal decode-path exerciser: reads one URI via `giosrc -> decodebin`, dynamically links each decoded stream to a `fakesink`, and runs to EOS/error.
- **Important symbols/config:** `pad_added_cb` creates per-pad `fakesink`; bus callbacks `warning_cb`/`error_cb`/`eos_cb`/`state_cb`; URI handling accepts raw path or `://` URI.
- **Dependencies:** GStreamer core + `giosrc`, `decodebin`, `fakesink`; GLib main loop and signal system.
- **Integration role:** Interactive sanity test for decodebin autoplugging and dynamic pad linking without real A/V renderers.
- **Risks:** Sets newly added `fakesink` directly to `PLAYING` (comment notes it is questionable), possible state-sync fragility; no unlink/removal path; limited cleanup (no loop unref).
- **Study notes:** Compare with `test6.c` for a more explicit “wait for PAUSED then inspect caps” approach.

## `test.c`
- **Purpose:** Builds custom audio/video sink bins for decodebin pads and performs preroll (`PAUSED`) before `PLAYING`.
- **Important symbols/config:** `gen_video_element()` and `gen_audio_element()` create ghost-pad sink bins using `videoconvert/audioconvert` + `DEFAULT_VIDEOSINK`/`DEFAULT_AUDIOSINK`; `pad_added_cb` chooses sink by caps name (`audio`/`video`).
- **Dependencies:** `config.h` defaults for sink elements; `filesrc`, `decodebin`, converter elements, platform sinks.
- **Integration role:** Demonstrates decodebin dynamic topology assembly with explicit preroll sequencing.
- **Risks:** Caps-type detection via substring match is simplistic; potential leak on link/state error paths (`sinkpad` not always unref’d); pipeline teardown omitted.
- **Study notes:** Useful reference for ghost-pad bin pattern and staged `PAUSED -> get_state -> PLAYING` flow.

## `test2.c`
- **Purpose:** Smallest `playbin` playback smoke test for a single URI.
- **Important symbols/config:** `error_eos_cb` quits loop on EOS/error; `player` is `playbin`; directly sets `"uri"` from `argv[1]`.
- **Dependencies:** GStreamer `playbin`, GLib main loop.
- **Integration role:** Baseline integration check of high-level playback stack.
- **Risks:** No argc validation before `argv[1]` access; minimal diagnostics; no explicit teardown.
- **Study notes:** Serves as contrast to lower-level decodebin tests (`test.c`, `test6.c`).

## `test3.c`
- **Purpose:** `playbin` playback plus periodic position/duration reporting.
- **Important symbols/config:** `UPDATE_INTERVAL=500`; `update_scale()` queries `GST_FORMAT_TIME`; bus warning/error/eos handlers with printed diagnostics.
- **Dependencies:** `playbin`, GLib timeout source.
- **Integration role:** Interactive monitoring example for timeline queries during playback.
- **Risks:** No argc check; timer is never removed explicitly; query outputs may be unset early and print placeholder.
- **Study notes:** Good template for implementing CLI progress display in GStreamer apps.

## `test4.c`
- **Purpose:** Exercises manual state transitions on `playbin` (`PLAYING`, `PAUSED`, `READY`, back to `PLAYING`) with sleeps between.
- **Important symbols/config:** Hard-coded `g_usleep(2s)` intervals; checks `argc`; eos/error quit callback.
- **Dependencies:** `playbin`, GLib sleep/main loop.
- **Integration role:** Interactive regression probe for state-machine robustness and resume behavior.
- **Risks:** Uses blocking sleeps instead of async state observation; expects `READY` transition to return immediate success; limited cleanup.
- **Study notes:** Helpful for understanding practical state change semantics beyond straight-line playback.

## `test5.c`
- **Purpose:** Uses decodebin pad discovery to print stream caps and duration metadata after pausing pipeline.
- **Important symbols/config:** `start_finding()` sets pipeline to `PAUSED` via idle callback; `no_more_pads` ends loop; `dump_element_stats()` iterates decodebin src pads and runs duration queries.
- **Dependencies:** `filesrc`, `decodebin`, iterator/query APIs.
- **Integration role:** Metadata-introspection test focused on decodebin pad exposure rather than rendering.
- **Risks:** `pad_added_cb` is informational only (no sink linking), so caps/duration readiness may depend on internal buffering behavior; no explicit bus error handling.
- **Study notes:** Precursor to `test6.c`, which addresses pad readiness more deterministically.

## `test6.c`
- **Purpose:** Improved decodebin stats probe that links each new decoded pad to a `fakesink` to force data flow before caps/duration inspection.
- **Important symbols/config:** `pad_added_cb` creates/links `fakesink` and sets it `PAUSED`; blocking wait for pipeline `PAUSED`; `show_error()` polls bus for error details.
- **Dependencies:** `filesrc`, `decodebin`, `fakesink`, iterator/query APIs, bus polling.
- **Integration role:** More reliable diagnostic utility for stream caps/duration extraction in paused preroll.
- **Risks:** `sinkpad` unref missing in callback (resource leak); no teardown to NULL; link failure path removes sink but does not report bus-level context unless state change fails.
- **Study notes:** Key file for understanding why sink attachment affects decodebin pad caps determinism.

## `test7.c`
- **Purpose:** Advanced `playbin` interactive test with progress printing, clock event handling, and gapless-like URI chaining via `about-to-finish`.
- **Important symbols/config:** Global `arg_count/max_count`; `about_to_finish_cb` sets next `"uri"`; bus handlers for `new-clock` and `clock-lost` (pause/play recovery); `UPDATE_INTERVAL=500`.
- **Dependencies:** `playbin`, bus message signal watch, GLib timeout.
- **Integration role:** Demonstrates higher-level playback lifecycle concerns: clock renegotiation and multi-item playback sequencing.
- **Risks:** URI list/state held in globals; no validation of URI format beyond argv presence; simplistic clock-lost recovery; limited resource cleanup (`loop` not unref).
- **Study notes:** Useful pattern for playlist continuation without rebuilding pipeline.

