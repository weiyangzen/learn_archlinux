# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.10_to_30fps/flow-expectations/log-videorate-sink-expected

Source group: `group-024922-c38c42ef1405`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.10_to_30fps/flow-expectations/log-videorate-sink-expected`

- **Purpose**: Golden expectation for the **sink-side flow** in a `videorate` validate test covering reverse playback (`rate=-0.5`) while the original stream is 10 fps.
- **Important symbols/configuration**:
  - Input caps at sink: `video/x-raw`, `I420`, `320x240`, `framerate=10/1`.
  - Control events sequence: `stream-start` -> `caps` -> forward `segment` -> `flush-start/flush-stop(reset-time=true)` -> reverse `segment` with `stop=1.0s`, `flags=0x01`, `position=1.0s` -> `eos`.
  - Reverse buffers descend in PTS from `1.0s` to `0.0s` at `dur=100ms`.
  - Frequent `discont` flags indicate timeline discontinuity across reverse stepping/seek boundaries.
- **Dependencies**:
  - GStreamer event/segment model (`GstEventSegment`, flush semantics, reverse rate handling).
  - Deterministic frame content checksums used by validate comparisons.
- **Integration role**:
  - Acts as fixture data for gst-validate flow comparison to ensure sink-observed ordering/timestamps in reverse slow playback remain stable.
- **Risks**:
  - Timestamp/segment behavior can vary with rounding or implementation changes, making this fixture brittle.
  - Heavy `discont` expectations may fail if flagging policy changes without behavioral regression.
- **Study notes**:
  - This log represents **pre-videorate cadence** at 10 fps and verifies reverse traversal correctness more than interpolation behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.10_to_30fps/flow-expectations/log-videorate-src-expected`

- **Purpose**: Golden expectation for the **source-side output** of `videorate` when converting 10 fps content to 30 fps during reverse slow playback.
- **Important symbols/configuration**:
  - Output caps at src: `framerate=30/1` (same format/resolution as sink side).
  - Reverse `segment` after flush matches sink control (`rate=-0.5`, bounded stop at `1.0s`).
  - Output duration is ~`33.333ms` per frame (30 fps), with repeated checksums and `flags=gap` on synthesized duplicates.
  - Pattern: one “real” frame then two gap-marked repeats per original 10 fps frame, matching 3x rate up-conversion.
  - PTS values descend from `0.966666667` to `0.0`, showing reverse timeline at finer granularity.
- **Dependencies**:
  - `videorate` duplication/gap-marking logic.
  - GStreamer timestamp precision and fraction-to-nanosecond rounding behavior.
  - Validate harness comparing exact event/buffer traces.
- **Integration role**:
  - Core regression oracle for `videorate` reverse + upsample behavior; ensures both temporal spacing and gap semantics are preserved.
- **Risks**:
  - Very sensitive to nanosecond rounding and gap-flag policy changes.
  - Any internal change in “which duplicate is marked canonical vs gap” can break this expected log.
- **Study notes**:
  - Compare with sink expectation to isolate `videorate` effects: sink shows 10 fps originals; src shows 30 fps expanded stream with explicit synthetic-frame signaling.

