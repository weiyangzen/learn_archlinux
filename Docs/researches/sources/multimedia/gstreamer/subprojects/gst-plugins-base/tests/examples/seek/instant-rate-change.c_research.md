# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/seek/instant-rate-change.c

Source group: `group-024879-0cfaf4ab7345`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/seek/instant-rate-change.c`
- **Purpose:** Minimal CLI test harness for `GST_SEEK_FLAG_INSTANT_RATE_CHANGE` behavior on `playbin`, with 5 predefined scenarios mixing rate toggles, pause/resume, and one flushing seek.
- **Important symbols/config:** `MyDataStruct` (runtime state), `TARGET_RATE_1`/`TARGET_RATE_2` (`0.25`/`2.0`), `PLAY_PAUSE_DELAY` (`10s`), `IDLE_CYCLE_DELAY` (`2s`), scenario switch in `on_preroll()` and `do_play_pause()`.
- **Control flow:** Starts in `PLAYING`; scenario scheduling is triggered from `GST_MESSAGE_ASYNC_DONE` (`on_preroll`), then uses GLib timers/idle callbacks to send seek events and state changes.
- **Dependencies:** GLib main loop/timers, GStreamer core (`playbin`, bus watch, seek events, position query), optional compile-time toggles `DISABLE_AUDIO` and `FORCE_SYSTEM_CLOCK`.
- **Integration role:** Example/test program under `tests/examples/seek` used to manually probe instant-rate behavior rather than unit-test assertions.
- **Risks/edge cases:** No explicit cleanup of `mainloop`/timer IDs on exit; no validation of seek-event success; scenario timing depends on pipeline preroll and clock behavior; frequent idle toggling (scenario 0) can stress elements unevenly.
- **Study notes:** Compare scenario 2 vs 3 to see interaction between instant-rate and paused-state operations; scenario 4 provides deterministic periodic rate toggling (250ms timeout code vs comment’s 500ms text mismatch worth noting).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/seek/jsseek.c`
- **Purpose:** Full GTK interactive seek/rate/step/shuttle playground supporting many pipeline topologies and media formats; demonstrates pad-level vs element-level seeking, buffering handling, stream selection, and video embedding.
- **Important symbols/config:** Global seek flags (`accurate_seek`, `keyframe_seek`, `loop_seek`, `flush_seek`, `skip_seek`), `rate`, `elem_seek`; update timers (`UPDATE_INTERVAL=40ms`, `FILL_INTERVAL=100ms`); pipeline catalog `pipelines[]` (`NUM_TYPES`), seek targets in `seekable_pads` / `seekable_elements`.
- **Pipeline construction:** Many `make_*_pipeline()` builders plus `construct_playerbin()`, dynamic pad linkage via `setup_dynamic_link()`/`dynamic_link()`, optional wildcard input expansion via `handle_wildcards()`.
- **UI/interaction core:** Seek bar drag (`start_seek`/`stop_seek`/`seek_cb`), rate spinbutton (`rate_spinbutton_changed_cb`), step events (`step_cb`), shuttle mode (`shuttle_toggled`, `shuttle_value_changed`, sync `STEP_DONE` loop), optional joystick axis mapping to shuttle rate.
- **Bus/message integration:** Centralized signal wiring in `connect_bus_signals()`; handles `state-changed`, `async-done`, `segment-done`, `buffering`, `clock-lost`, EOS, and sync messages; X11 overlay handle is set in sync handler when available.
- **Dependencies:** GStreamer core/video overlay APIs, GTK3, GLib/GIO, Linux joystick headers/devices (`/dev/input/js0` default), optional X11 (`HAVE_X11`).
- **Integration role:** Canonical manual regression tool for seek/rate/segment/buffering behavior across demuxers/decoders/sinks; broader than a single-format example.
- **Risks/edge cases:** Heavy global mutable state; many legacy element names may be unavailable on modern plugin sets; hard dependency on joystick open in `main` (program exits if device missing); some code paths noted as FIXME/disabled; thread-sensitive state changes guarded only partially (`state_mutex` used selectively).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/seek/meson.build`
- **Purpose:** Build wiring for seek example executables.
- **Important symbols/config:** Conditional `gtk_x11_dep.found()` gate; additional compile probe requiring Linux joystick headers before building `jsseek`; shared `c_args: gst_plugins_base_args`, include dirs `[configinc, libsinc]`.
- **Targets:** `jsseek` (conditional), `scrubby` (GTK/X11-conditional), always-built `stepping`, `stepping2`, `instant-rate-change`; all `install: false`.
- **Dependencies:** `gst_dep`, `video_dep`, `libm`, and `gtk_dep` where needed.
- **Integration role:** Keeps example binaries as non-installed developer/test artifacts and avoids failing builds on systems missing joystick headers.
- **Risks/edge cases:** `jsseek` availability varies by platform/config; runtime requirements (e.g., joystick device) are not captured by Meson checks beyond headers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/seek/scrubby.c`
- **Purpose:** Smaller GTK demo focused on dynamic playback-speed changes and segmented scrub seeking.
- **Important symbols/config:** `RANGE_PREC` (`10000`) for slider precision, `SEGMENT_LEN` (defined but effectively unused), `UPDATE_INTERVAL` (`500ms`), speed state (`cur_speed`) and timing/range tracking (`prev_time`, `cur_time`, `prev_range`, `cur_range`) to derive seek rate from drag velocity.
- **Seek/rate mechanics:** `speed_cb()` sends non-positional seek with new rate; `do_seek()` computes start/stop segment and dynamic rate, uses `GST_SEEK_FLAG_SEGMENT` during scrubbing, then final non-segment seek on release.
- **Dependencies:** GLib, GTK, GStreamer; two pipeline modes (`wav` custom pipeline and `playbin`).
- **Integration role:** Focused pedagogical companion to `jsseek` for understanding rate-from-UI-motion and segment-done driven iterative seeks.
- **Risks/edge cases:** `make_playerbin_pipeline()` stores URI in `const gchar *` without freeing; timing-based rate can be unstable for very fast/slow UI events; relies on blocking `gst_element_get_state()` in seek path (can stall UI responsiveness).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/seek/stepping.c`
- **Purpose:** Minimal stepping demo: after preroll in `PAUSED`, periodically sends `GST_EVENT_STEP` with varying step length.
- **Important symbols/config:** Global `period`; `do_step()` computes sinusoidal step duration (`~10ms..210ms`); `handle_message()` reacts to `ASYNC_DONE` by scheduling next step.
- **Dependencies:** GStreamer + GLib main loop + libm (`sin`).
- **Integration role:** Compact reference for step-event generation and EOS/error termination handling.
- **Risks/edge cases:** Continues posting timed steps without explicit stop condition besides EOS/error; no explicit check of step event success return value.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/seek/stepping2.c`
- **Purpose:** Variant stepping demo where next step is chained from sync `GST_MESSAGE_STEP_DONE` instead of timer callbacks.
- **Important symbols/config:** `do_step()` sends fixed `40ms` step with sinusoidally varying rate (`sin(period)+1.2`), `handle_sync_message()` triggers continuous stepping on `STEP_DONE`.
- **Dependencies:** GStreamer, GLib main loop, libm; uses bus signal watch plus sync-message emission.
- **Integration role:** Demonstrates event-driven stepping feedback loop and use of sync bus messages for tighter control.
- **Risks/edge cases:** Sync-message handler runs in sync context; careless extension could add thread/latency issues; warnings don’t quit loop (only errors/EOS do), so problematic streams may keep running.

