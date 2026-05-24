# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/audioresample.c

Source group: `group-024832-9fee382f3d0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/audiomixer.c`

- **Purpose**
  - Comprehensive behavioral regression suite for `audiomixer` (caps negotiation, segment seeks, live/non-live behavior, dynamic pad add/remove, clipping, duration reporting, sync/discont handling, caps changes mid-stream, QoS, controller bindings).

- **Important symbols/config**
  - Shared test harness helpers: `setup_pipeline()`, `set_state_and_wait()`, `play_and_wait()`, `new_buffer()`.
  - Global state used across tests: `main_loop`, `format/position`, `play_count`, `play_seek_event`, `handoff_buffer`, `looped`.
  - Timing-sensitive mixer settings:
    - `output-buffer-duration` (e.g., 50ms, 500ms, 1s, 1.5s).
    - Segment seeks with `GST_SEEK_FLAG_SEGMENT` and `GST_SEEK_FLAG_FLUSH`.
  - Controller API use on sink pads: `gst_interpolation_control_source_new()` + direct control binding for `volume`.

- **Dependencies**
  - GStreamer check framework and harness (`gstcheck`, `gstharness`), consistency checker, audio/base/controller libs.
  - Uses `audiotestsrc`, `fakesink`, `capsfilter`, `appsink`, `queue`.

- **Integration role**
  - Verifies aggregator/mixer invariants under real pipeline and pad-chain style feeding.
  - Guards edge cases in stream-time math and format conversion when renegotiating output caps or handling discontinuities.
  - Validates bus-level observability (`segment-done`, `qos`, `error/warning/eos`).

- **Risks**
  - Heavy use of global mutable state can create inter-test coupling if fixtures fail.
  - Timing/thread sensitivity (`g_main_loop`, drain queries, async aggregation) can cause flakes on slow/loaded systems.
  - Some assertions depend on exact byte-level mixed output and timestamp boundaries; fragile to algorithmic changes.

- **Study notes**
  - Key regression targets: `test_sync_*`, `test_change_output_caps*`, `test_qos_message_live`.
  - Compare with `compositor.c` patterns: many aggregator behaviors are intentionally mirrored between audio/video mixers.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/audiorate.c`

- **Purpose**
  - Validates `audiorate` continuity correction: filling/dropping/injecting buffers while preserving coherent timestamps, offsets, and stats.
  - Includes caps/rate-change and segment-base regression checks.

- **Important symbols/config**
  - Custom in-test element `TestInjector` injects overlapping buffers with configurable probability.
  - Randomized behavior knobs:
    - `drop_probability` via pad probe.
    - `injector_inject_probability` via custom chain function.
  - Core invariant checker: `statistics_check()` enforces `out - in == add - drop`.
  - Rate/caps transition scenario: `test_rate_change_down` with `appsrc` and runtime caps switch.

- **Dependencies**
  - `gstcheck`, `gst/audio/audio.h`, `gst/app/gstappsrc.h`.
  - Dynamic pipeline construction via `gst_parse_launch`.

- **Integration role**
  - Stress-tests `audiorate` as a stream repair element under packet loss/overlap simulation.
  - Ensures emitted stream remains monotonic/consistent for downstream consumers and statistics APIs.

- **Risks**
  - Randomized drop/inject paths can hide rare nondeterministic failures or make debugging harder.
  - `test_rate_change_down` appears to call `statistics_check(audiorate)` after unref (possible test bug/use-after-unref risk in test code itself).

- **Study notes**
  - `do_perfect_stream_test()` is the primary behavior model.
  - `test_segment_update` documents a historical bug: timestamps resetting to segment start after segment base changes.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/audioresample.c`

- **Purpose**
  - Large regression suite for `audioresample`: timestamp/offset continuity, discontinuities, state reuse, live caps/rate switches (upstream/downstream), FFT-based signal-shape checks, drift, and GAP handling.

- **Important symbols/config**
  - Pad-based test scaffold: `setup_audioresample()` / `cleanup_audioresample()` with global `mysrcpad`, `mysinkpad`.
  - Continuity checks: `fail_unless_perfect_stream()`.
  - Live-switch logic:
    - Upstream caps changes via `live_switch_push`.
    - Downstream accept-caps/caps query customization via `live_switch_sink_query`.
  - FFT verification macros (`FFT_HELPERS`) for formats F32/F64/S16/S32.
  - Recent regression guard: `test_gap_no_extra_samples` ensures GAP buffers do not generate extra tail output.

- **Dependencies**
  - `gstcheck`, `gstharness`, audio API, FFT libs (`gstfft*`).
  - Optional parse-launch tests under `#ifndef GST_DISABLE_PARSE`.

- **Integration role**
  - Protects both algorithmic quality (frequency-domain checks) and timeline correctness (PTS/OFFSET drift).
  - Exercises negotiation paths important for live pipelines and audiorate+audioresample chaining.

- **Risks**
  - FFT tests currently avoid actual resampling ratio changes (comment notes known failing path), so frequency preservation under true rate conversion is under-covered.
  - Many tests rely on exact output buffer sizing/count; internal implementation adjustments can require coordinated test updates.
  - Global `buffers` list usage from gst-check framework increases shared-state sensitivity.

- **Study notes**
  - High-value tests for production issues: `test_live_switch*`, `test_timestamp_drift`, `test_gap_no_extra_samples`.
  - The “FIXME” in `test_fft` marks a known coverage gap worth future follow-up.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/audiotestsrc.c`

- **Purpose**
  - Validates `audiotestsrc` across all waveforms and verifies equivalence between interleaved and non-interleaved output layouts for deterministic waves.

- **Important symbols/config**
  - Basic fixture with global sink pad `mysinkpad`.
  - `test_all_waves`: iterates enum values of `wave` property dynamically.
  - `test_layout`: dual-harness comparison (`interleaved` vs `non-interleaved`) over 6 channels; checks raw mapping and `GstAudioMeta` plane mapping.
  - Random-noise waveforms are intentionally skipped for value-equality checks.

- **Dependencies**
  - `gstcheck`, `gstharness`, audio API.
  - Uses harness test clock and live mode to keep source progression controlled.

- **Integration role**
  - Ensures source generator stability and data-layout correctness for downstream elements expecting either packed or planar audio.
  - Acts as a correctness baseline for tests in mixer/resampler/rate elements that use `audiotestsrc`.

- **Risks**
  - Assumes deterministic cross-channel equality for non-random waves; any waveform generator changes can break strict sample equality.
  - Minimal validation of spectral correctness; focus is structural/data-layout correctness.

- **Study notes**
  - `test_layout` is the key interoperability guard with `GstAudioMeta` and channel plane access APIs.
  - Enum iteration makes this future-proof when new waves are added (except explicit skip list may need update).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/compositor.c`

- **Purpose**
  - Extensive suite for video `compositor` (aggregator): caps negotiation, interlace handling, event routing, dynamic pads, clipping, duration logic, z-order/pad numbering, EOS/restart semantics, reverse playback, obscured-layer optimization, task-pool context, emitted signals.

- **Important symbols/config**
  - Caps helpers:
    - `_compositor_get_all_supported_caps()`
    - `_compositor_get_non_alpha_supported_caps()`
  - Shared main-loop/bus handlers for async tests.
  - Obscured optimization tests override `GstVideoMeta->map` to detect whether hidden layer buffers are mapped.
  - EOS behavior tests:
    - `repeat-after-eos` sink-pad property.
    - restart on new stream/new pad after EOS.
  - Aggregator signal tests:
    - `samples-selected` on element.
    - `buffer-consumed` on sink pad.
  - Start-time selection tested with dropped initial live buffers.

- **Dependencies**
  - `gstcheck`, `gstharness`, `gstconsistencychecker`, `gstvideometa`, `gstbasesrc`.
  - Uses parse-launch and manual pad-link patterns heavily.

- **Integration role**
  - Serves as primary regression net for compositor’s aggregator contract in dynamic, live, and negotiated topologies.
  - Validates behavior parity with audio aggregator-style components (notably tests mirrored in `audiomixer.c`).

- **Risks**
  - Many tests are asynchronous and event-order sensitive (`main_loop`, bus watchers), potential flake surface.
  - Deep internal-behavior assertions (sinkpad ordering list, obscured fast-path) may be brittle across refactors.
  - Uses direct access to internals like `GST_ELEMENT(compositor)->sinkpads` ordering assumptions.

- **Study notes**
  - Priority cases for real-world regressions: `test_downstream_negotiation`, `test_caps_query*`, `test_obscured_skipped`, EOS restart tests, `test_reverse`.
  - `test_task_pool_context` is important for thread-pool integration correctness in multi-stream workloads.

