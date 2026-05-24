# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/interactive/pitch-playback-test.c

Source group: `group-024676-c8f85d478f50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/interactive/meson.build`

- **Purpose**
  - Conditionally builds interactive pitch-related test executables and stages a local audio fixture file for playback testing.

- **Important symbols/configuration**
  - Gate: `if not get_option('soundtouch').disabled() and soundtouch_dep.found()`
    - Tests are only built when SoundTouch support is enabled and dependency resolution succeeded.
  - Targets:
    - `executable('pitch-test', 'pitch-test.c', dependencies: [gst_dep, gstcontroller_dep])`
    - `executable('pitch-playback-test', 'pitch-playback-test.c', dependencies: [gst_dep])`
  - Test asset staging:
    - `configure_file(... audio-8s-then-reverse.ogg, copy: true)` copies fixture into build dir.
  - `install: false` for both binaries (dev/test-only artifacts).

- **Dependencies**
  - Build/runtime dependency path is anchored on `soundtouch_dep` and GStreamer deps (`gst_dep`, `gstcontroller_dep`).

- **Integration role**
  - Connects interactive test sources to Meson build graph and ensures required media sample is colocated with `pitch-playback-test`.

- **Risks**
  - Silent skip risk: tests not built if SoundTouch is absent/disabled.
  - Fixture path assumptions: playback test expects copied OGG in executable directory context.

- **Study notes**
  - This file defines test availability policy more than test logic; behavior validation lives in the C sources.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/interactive/pitch-playback-test.c`

- **Purpose**
  - Interactive/manual validation harness for `pitch` element behavior under forward/reverse playback, pitch shift, and tempo/playback-rate combinations.

- **Important symbols/configuration**
  - `TestCase { playback_rate, pitch, tempo }` and `test_cases[]` define 14 scenario matrix.
  - `SeekState` (`SEEK_REQUIRED`, `SEEK_RUNNING`, `SEEK_DONE`) drives paused->seek->play transition.
  - `on_pad_added_cb` links `decodebin` dynamic source pad to `audioconvert`.
  - `on_downstream_data_cb` probe logs buffer timestamps/offsets and segment/EOS events; toggles interpretation for reverse playback via `reverse_playback_atomic`.
  - `--passthrough` CLI flag swaps `pitch` element with `identity` for baseline comparison.
  - Input asset expected: `audio-8s-then-reverse.ogg` next to executable.
  - Seeks:
    - Forward: `0 -> 8s`
    - Reverse: `8s -> segment end` with negative rate and `GST_SEEK_TYPE_END` stop.

- **Dependencies**
  - GStreamer core runtime (`gst/gst.h`) and plugin availability for:
    - `filesrc`, `decodebin`, `audioconvert`, `queue`, `pitch` (or `identity`), `autoaudiosink`.

- **Integration role**
  - Serves as interactive regression/behavior probe for the `pitch` plugin and reverse-seek handling in a realistic decode pipeline.

- **Risks**
  - Minimal error checking on element creation/linking; null factories or link failures may crash/fail late.
  - Manual/subjective assertions (“must sound the same”) are not machine-verified.
  - Environment-sensitive sink behavior (`autoaudiosink`) may vary by platform.
  - Reverse timing/offset logs depend on upstream timestamp/duration quality.

- **Study notes**
  - Useful for understanding seek semantics and segment flow with negative rates.
  - `GST_DEBUG` augmentation (`pitchtest:7`) is central for diagnosing timeline/event behavior.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/interactive/pitch-test.c`

- **Purpose**
  - Interactive tone-generation test that continuously modulates `pitch` element property over time using GStreamer controller bindings.

- **Important symbols/configuration**
  - Pipeline: `audiotestsrc -> audioconvert -> pitch -> audioconvert -> <audiosink argv[1]>`.
  - Requires exactly one argument: sink factory name.
  - Control setup:
    - `gst_interpolation_control_source_new()`
    - `mode = GST_INTERPOLATION_MODE_LINEAR`
    - `gst_direct_control_binding_new(..., "pitch", cs)`
    - Timed values alternate between `1.5` and `0.5` each second for 100 seconds.

- **Dependencies**
  - GStreamer core plus controller subsystem headers:
    - `gsttimedvaluecontrolsource.h`
    - `gstinterpolationcontrolsource.h`
    - `gstdirectcontrolbinding.h`
  - Runtime availability of `pitch` element and user-specified sink element.

- **Integration role**
  - Legacy-style interactive test for dynamic property control integration with `pitch`; complements playback-file scenario by using synthetic source and control API.

- **Risks**
  - Uses `g_assert` for element creation, causing abrupt termination in non-debug-friendly contexts.
  - No bus/error handling loop; failures during playback may be opaque.
  - Infinite main loop run until external interruption; not self-terminating despite 100 control points.

- **Study notes**
  - Good reference for GStreamer control-binding APIs on element properties.
  - Header/comment history indicates older test lineage (0.10-era compile note) but code uses modern include paths present in current tree.

