# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/seek_with_stop/flow-expectations/log-videosink-sink-expected

Source group: `group-024005-aafe19cc35c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/seek_with_stop/flow-expectations/log-audiosink-sink-expected`

- **Purpose**: Golden sink-trace fixture for the `seek_with_stop` scenario, defining the exact expected **audio** event/buffer flow after a sequence of seeks with explicit stop times.
- **Important symbols/config**:
  - `event stream-start`, then `caps` = `audio/x-raw` (`S32LE`, interleaved, 2ch, 44.1kHz).
  - Repeated `segment` events in `TIME` with different `start/stop` windows: `0→1.0`, `0→0.5` (twice), `0→1.0`, `1.0→1.5`.
  - `flush-start` + `flush-stop(reset-time=true)` before each new seek window.
  - Buffers are 10ms each (`dur=0:00:00.010000000`), with PTS resetting to segment start after flush.
  - `eos` appears at each segment end.
- **Dependencies**: Relies on GStreamer core event semantics (`segment`, `flush`, `eos`) and the GES test harness that records sink flow and compares to this file.
- **Integration role**: Acts as a strict regression oracle for seek/stop behavior on audio sinks, especially timeline reset and bounded playback correctness.
- **Risks**:
  - Highly brittle to timestamp quantization or scheduler behavior changes.
  - Exact PTS/duration matching can fail with minor upstream format/timing adjustments even if behavior is functionally acceptable.
- **Study notes**:
  - Pattern confirms each seek is “hard reset then bounded playback until EOS”.
  - Duplicate `0→0.5` pass suggests repeated identical seek should remain deterministic.
  - Final segment `1.0→1.5` validates non-zero seek start handling.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/seek_with_stop/flow-expectations/log-videosink-sink-expected`

- **Purpose**: Golden sink-trace fixture for expected **video** flow under the same `seek_with_stop` scenario.
- **Important symbols/config**:
  - `caps` = `video/x-raw`, `I420`, `1280x720`, `framerate=30/1`, `colorimetry=bt709`, `meta=GstVideoMeta` on each buffer.
  - Same segment/flush structure as audio: `0→1.0`, `0→0.5` (twice), `0→1.0`, `1.0→1.5`.
  - Frame durations around 1/30s, alternating `0:00:00.033333333` / `0:00:00.033333334` due rational-time rounding.
  - `eos` at each segment boundary.
- **Dependencies**: Depends on GStreamer video timing/caps propagation plus the scenario checker that validates sink logs against this expected sequence.
- **Integration role**: Regression guard for seek-stop correctness in video path, including frame cadence, timestamp continuity inside each segment, and flush/reset behavior between segments.
- **Risks**:
  - Rounding-sensitive expectations (`...333` vs `...334`) can create fragile failures.
  - Any change in frame stepping, decoder output cadence, or timestamp policy may require fixture updates.
- **Study notes**:
  - Segment lengths map to expected frame counts: ~15 frames for 0.5s, ~30 for 1.0s at 30fps.
  - PTS reset on repeated `0→0.5` seeks and offset to `1.0` on final seek verifies correct segment-origin handling.

