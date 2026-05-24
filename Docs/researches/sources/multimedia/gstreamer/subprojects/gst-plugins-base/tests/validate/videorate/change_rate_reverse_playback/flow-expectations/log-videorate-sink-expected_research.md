# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/change_rate_reverse_playback/flow-expectations/log-videorate-sink-expected

Source group: `group-024900-375dbab61f5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/change_rate_reverse_playback/flow-expectations/log-videorate-sink-expected`

- Purpose: Expected event/buffer trace at `videorate` sink pad during reverse playback with runtime `videorate.rate` changes (`0.5`, `0.1`, `2.0`).
- Important symbols/config:
  - Events: `stream-start`, raw-video `caps`, initial forward `segment`, `flush-start/flush-stop`, reverse `segment` with `rate=-1.0`, `stop=5s`, `position=5s`, final `eos`.
  - Media config: `video/x-raw`, `I420`, `320x240`, `10/1` fps, `dur=100ms` per frame.
  - Buffer flags: almost all reverse buffers marked `discont`.
  - Checkpoints: textual markers for property updates of `videorate.rate`.
- Dependencies: GStreamer core event/segment semantics, `videorate` element property handling, gst-validate flow-expectation matcher.
- Integration role: Baseline “input-side” truth for the test; confirms upstream reverse frame sequence remains dense and monotonic in descending PTS regardless of output-rate policy.
- Risks:
  - High brittleness to exact PTS/count/flag ordering across implementation changes.
  - Heavy reliance on `discont` pattern may fail if discontinuity marking policy changes.
- Study notes:
  - Reverse path starts at `5.0s` and walks down by `100ms` to `0.0s`.
  - Rate changes do not alter sink cadence here; transformation effects are expected on src side.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/change_rate_reverse_playback/flow-expectations/log-videorate-src-expected`

- Purpose: Expected `videorate` src pad output for same scenario; captures frame drop/duplication behavior under reverse playback plus live rate retuning.
- Important symbols/config:
  - Same event scaffold as sink file (including reverse `segment rate=-1.0` after flush).
  - `gap` flags are key: represent duplicated/filled output intervals without new source content.
  - `content-id` progression shows policy shifts:
    - Around `rate=0.5`: periodic duplicate-with-gap.
    - Around `rate=0.1`: long runs of same `content-id` with many `gap` buffers.
    - Around `rate=2.0`: skipping input IDs (`18,20,22,...`) consistent with faster playback output.
- Dependencies: `videorate` frame selection/duplication logic, reverse timestamp handling, validate log comparator.
- Integration role: Output-side oracle proving `videorate` adapts emission strategy when rate changes at runtime during reverse segment playback.
- Risks:
  - Exact `content-id` and `gap` placement may vary with subtle algorithm or rounding changes.
  - Reverse + dynamic rate is edge-case-heavy; regressions may appear as off-by-one at checkpoint boundaries.
- Study notes:
  - Contrast with sink log to understand transform: sink is dense descending frames; src rewrites cadence via gaps/drops.
  - Checkpoint transitions are the highest-value lines for debugging behavior drift.

