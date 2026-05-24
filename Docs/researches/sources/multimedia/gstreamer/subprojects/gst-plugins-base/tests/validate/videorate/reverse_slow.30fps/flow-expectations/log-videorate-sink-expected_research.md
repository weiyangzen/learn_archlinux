# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.30fps/flow-expectations/log-videorate-sink-expected

Source group: `group-024924-eec57c3fe99e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.30fps/flow-expectations/log-videorate-sink-expected`

- **Purpose**: Expected sink-pad flow trace for `videorate` in a reverse, slow-rate scenario (`rate=-0.5`) at 30 fps. It captures what arrives *into* `videorate` around a flush+reverse segment transition.
- **Important symbols/configuration**:
  - `caps`: `video/x-raw`, `I420`, `320x240`, `framerate=30/1`, progressive.
  - Initial forward segment (`stop=none`) then `flush-start`/`flush-stop reset-time=true`.
  - Reverse segment: `stop=1.0s`, `rate=-0.500000`, `flags=0x01`, `position=1.0s`.
  - Buffer cadence is ~`33.333ms`; sink log alternates `0.033333333/334` durations due to nanosecond quantization.
  - Reverse-side buffers are all marked `discont`.
- **Dependencies**:
  - GStreamer event model (`stream-start`, `caps`, `segment`, `flush-*`, `eos`).
  - GstValidate flow-expectation comparison logic (exact event order + timestamps + checksums).
- **Integration role**:
  - Serves as a golden input-side oracle for regression tests of reverse playback handling and segment/flush behavior.
  - Confirms deterministic frame content ordering via checksums from `1.0s` down to `0.0s`.
- **Risks**:
  - Very sensitive to tiny timestamp rounding/segment semantics changes.
  - Widespread `discont` expectations can fail if upstream discontinuity propagation changes.
  - Checksum-based assertions will fail on any pixel-generation change, even if behavior is functionally acceptable.
- **Study notes**:
  - Pre-flush, sink sees two forward buffers (`0.0s`, `0.0333s`), showing upstream feed before reverse seek.
  - Reverse starts with a buffer at exactly `1.0s`, then decrements frame-stepwise.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.30fps/flow-expectations/log-videorate-src-expected`

- **Purpose**: Expected source-pad flow trace for the same reverse/slow test, showing what `videorate` outputs after retiming/frame selection.
- **Important symbols/configuration**:
  - Same caps and segment transition pattern as sink side.
  - After reverse segment, first emitted frame is `pts=0.966666667` (`discont`), then a duplicated checksum at `0.933333334` marked `gap`.
  - Subsequent output runs backward to `0.0s` at ~`33.333ms` cadence, mostly without `discont`.
- **Dependencies**:
  - `videorate` frame duplication/gap signaling policy.
  - GstValidate expected-flow matcher for flags (`gap`, `discont`) and precise PTS/duration values.
- **Integration role**:
  - Golden output-side oracle validating `videorate`’s reverse slow-motion behavior, especially gap generation and timestamp continuity on src pad.
  - Paired with sink expectation to distinguish upstream input behavior vs element output behavior.
- **Risks**:
  - `gap`-flag behavior is implementation-sensitive; policy adjustments can break tests.
  - Off-by-one-frame boundary behavior near `1.0s` and `0.0s` is fragile.
  - Nanosecond rounding (`...333/334`) can create false negatives across platforms/versions.
- **Study notes**:
  - Unlike sink, src pre-flush shows only one forward buffer, indicating internal buffering/selection effects.
  - Repeated checksum + `gap` frame is the key semantic marker that `videorate` is synthesizing continuity rather than passing unique source frames 1:1.

