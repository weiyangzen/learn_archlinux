# Research: sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/pipelines/simple-launch-lines.c

Source group: `group-025297-8e38b8e6a75a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/pipelines/cleanup.c`
- **Purpose:** Verifies pipeline teardown/refcount behavior after normal playback to EOS.
- **Important symbols/config:**
  - `setup_pipeline()` builds from `gst_parse_launch()` and requires a `GstPipeline`.
  - `run_pipeline()` drives `PLAYING`, polls bus for allowed messages, expects terminal `tevent`, then forces `NULL` and unrefs.
  - `test_pipeline_unref` checks `src`/`sink` refs return to 1 after pipeline shutdown (`THREAD_SWITCH()` loop + `ASSERT_OBJECT_REFCOUNT`).
  - Suite timeout set to 20s.
- **Dependencies:** `gst/check/gstcheck.h`, core bus/state/message APIs, `fakesrc`/`fakesink`.
- **Integration role:** Regression guard for object lifetime cleanup in basic pipelines.
- **Risks:** Poll timeout (0.5s) can make failures timing-sensitive; refcount wait loop can be flaky under unusual scheduler/plugin behavior.
- **Study notes:** Good reference for validating element ownership rules (`gst_bin_get_by_name` adds refs).

### `sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/pipelines/parse-disabled.c`
- **Purpose:** Confirms parse APIs fail with `GST_CORE_ERROR_DISABLED` when parser support is disabled at build/runtime mode.
- **Important symbols/config:**
  - `test_parse_launch_errors` checks `gst_parse_launch`, `gst_parse_bin_from_description`, `gst_parse_launchv`.
  - Requires `err != NULL`, returned element `NULL`, error domain/code exact match.
- **Dependencies:** `gst/check/gstcheck.h`, `gst/gstconfig.h`, parse API.
- **Integration role:** Ensures disabled-feature contract is stable and explicit for callers.
- **Risks:** Only meaningful in configurations where parsing is disabled; otherwise expectations would mismatch build profile.
- **Study notes:** Clear template for asserting disabled-feature error semantics.

### `sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/pipelines/parse-launch.c`
- **Purpose:** Large parser/grammar conformance and regression suite for `gst_parse_launch*` behavior, including success/failure cases and delayed linking.
- **Important symbols/config:**
  - `setup_pipeline`, `expected_fail_pipe`, `check_pipeline_runs`.
  - `test_lines`/`PIPELINE1..15`: coverage of linking syntax, caps syntax/escaping, URI handling, named references, request pads, bin syntax.
  - `expected_failures` and `leaking_failures`: invalid grammar/linking/caps/URI cases must fail.
  - `run_delayed_test` + custom `GstParseTestElement` (`GST_PAD_SOMETIMES` ghost pad added during `READY->PAUSED`) validate delayed-linking.
  - `test_missing_elements` uses `GstParseContext` + `GST_PARSE_FLAG_FATAL_ERRORS` and checks missing element list.
  - `test_flags`, `test_preset`, `test_parsing` verify API edge semantics.
- **Dependencies:** GStreamer core parse APIs, check framework, plugin feature/factory APIs, base object model/type system.
- **Integration role:** Core compatibility net for parser syntax, partial-construction policy, fatal/non-fatal error modes, and delayed pad linking.
- **Risks:** Some cases marked with historical leaks/FIXMEs; timing/state transitions and plugin availability can influence flakiness. The double `gst_object_unref(efac)` pattern is subtle and easy to misread during maintenance.
- **Study notes:** This file is the primary map of parse grammar expectations and historical regressions.

### `sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/pipelines/queue-error.c`
- **Purpose:** Reproduces queue-path error handling when downstream renegotiation breaks at EOS boundary.
- **Important symbols/config:**
  - `modify_caps` pad probe on queue sink: on EOS event, mutates `capsfilter` caps to force negotiation failure.
  - Pipeline: `fakesrc num-buffers=1 ! video/x-raw ! queue min-threshold-buffers=2 ! capsfilter name=nasty ! fakesink`.
  - Test waits for `ERROR|EOS` within 5s; then enforces clean transition to `NULL`.
- **Dependencies:** GStreamer bus/state APIs, pad probes/events/caps, `queue`, `capsfilter`, fake elements.
- **Integration role:** Guards against deadlock/hang in queue + EOS + late caps-change error path.
- **Risks:** Outcome allows either EOS or ERROR; does not assert exact message type, so narrower regressions may slip through.
- **Study notes:** Useful pattern for triggering downstream negotiation failures deterministically via probe.

### `sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/pipelines/seek.c`
- **Purpose:** Validates seek behavior and timing correctness, especially non-flush segment seeks in pull mode.
- **Important symbols/config:**
  - Custom `TimedTestSrc` (`GstBaseSrc`) emits timestamped/duration buffers and supports seeking (`do_seek` sets `next_time`).
  - Custom `DummyParser` (`GstBaseParse`) pushes caps, sets frame duration, and forwards events.
  - `test_seek`: simple pipeline seek then expects EOS.
  - `test_loopback_1`: flush segment seek warm-up then non-flush seek; expects timely `segment-done` (no “wait forever”).
  - `test_loopback_2`: checks non-flush seek does not play instantly; verifies `segment-done` position and wall-clock playback duration.
- **Dependencies:** `gst/gst.h`, `gst/base/gstbaseparse.h`, `gst/base/gstbasesrc.h`, check framework.
- **Integration role:** Regression net for scheduler/base-time/segment handling across source-parser-sink pipeline.
- **Risks:** Time-based assertions (`> 1s`, message waits) can be environment-sensitive under heavy CI load.
- **Study notes:** Strong example of building minimal custom test elements to isolate pipeline semantics.

### `sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/pipelines/simple-launch-lines.c`
- **Purpose:** Exercises basic launch-line pipeline behavior, state transitions, and selected failure paths.
- **Important symbols/config:**
  - `run_pipeline` drives pipeline, checks bus messages against expected mask/terminal message, logs critical on mismatch.
  - `test_2_elements` varies push/pull activation and `num-buffers`; uses `ASSERT_CRITICAL` for expected-invalid setup.
  - `test_state_change_returns` validates immediate/final `gst_element_set_state/get_state` returns.
  - `test_stop_from_app` posts application message from fakesink handoff callback and verifies receipt.
  - `test_typefind_force_sink_caps` expects critical path with incompatible forced caps.
  - Test case timeout set to `0` (disabled).
- **Dependencies:** check framework, fake elements, typefind, bus/state APIs, GLib signals.
- **Integration role:** Baseline behavioral checks for simple parsed pipelines and state-change contracts.
- **Risks:** Several tests rely on `g_critical`-style failure signaling (`ASSERT_CRITICAL`), which can be brittle if logging/assert behavior changes.
- **Study notes:** Helpful for understanding expected message sequences in minimal pipelines.

### `sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/pipelines/stress.c`
- **Purpose:** Stress-tests repeated state changes and preroll/play toggling over time.
- **Important symbols/config:**
  - Global flags `playing`, `quit`; timers `change_state_timeout` (every 500ms toggle `PLAYING`/`NULL`) and `quit_timeout` (after 10s stop loop).
  - `test_stress`: 100 loops of aggressive state transitions across `PAUSED/PLAYING/READY/NULL`.
  - `test_stress_preroll`: main-loop-driven timed toggling test.
  - Timeout disabled for suite (`tcase_set_timeout(..., 0)`).
- **Dependencies:** check framework, GLib main loop/timers, fake elements, state API.
- **Integration role:** Detects race/deadlock/regression in rapid state machine transitions.
- **Risks:** Uses mutable globals not reset per test; order-dependent behavior is possible if suite order changes. Stress tests can be nondeterministic on slow/busy systems.
- **Study notes:** Simple but effective harness for lifecycle robustness under repeated transitions.

