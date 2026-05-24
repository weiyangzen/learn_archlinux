# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.variable_to_10fps/flow-expectations/log-videorate-sink-expected

Source group: `group-024915-ce57fe122d36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.variable_to_10fps/flow-expectations/log-videorate-sink-expected`

- **Purpose**
  - Golden expected sink-side event/buffer trace for a `videorate` reverse-playback validation case (`reverse.variable_to_10fps`).
  - Captures what enters `videorate` (or downstream sink probe before rate conversion), including dense ~30 fps timing (`dur` ≈ 33.333 ms).

- **Important symbols/configuration**
  - `caps`: `video/x-raw`, `I420`, `320x240`, **`framerate=0/1`** (unknown/variable on this side).
  - Forward preroll/start: first buffers at `pts 0.0` and `0.033333333`.
  - Reverse segments: `rate=-1.000000`, `flags=0x01`, with windows:
    - `start=0s, stop=1s, position=1s`
    - `start=1s, stop=2s, position=2s`
  - Frequent `flush-start` / `flush-stop reset-time=true` before each reverse segment.
  - Almost every reverse buffer marked `flags=discont`.
  - Checksums are canonical frame identities used for deterministic frame-order validation.

- **Dependencies**
  - GStreamer event model (`stream-start`, `caps`, `segment`, `flush-*`, `eos`).
  - `videorate` behavior under reverse playback and segment seeks.
  - Validate harness comparing runtime trace vs this expectation file.

- **Integration role**
  - Serves as baseline for sink-side frame cadence/order before/around `videorate` output shaping.
  - Confirms reverse traversal across two 1-second segments and exact frame stepping at source cadence.

- **Risks / fragility**
  - High brittleness: checksum/timestamp expectations can fail with tiny decoder/color-conversion/platform differences.
  - `dur` alternation (`0.033333333` vs `0.033333334`) reflects rounding; parser/comparator must tolerate exact expected pattern.
  - Heavy `discont` usage means changes in discontinuity policy could cause non-functional test failures.

- **Study notes**
  - Reverse order is explicit: frame checksums descend from segment end to start.
  - First reverse buffer in each segment starts at exact segment boundary (`1.0`, `2.0`) then decrements by ~33.33 ms.


### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.variable_to_10fps/flow-expectations/log-videorate-src-expected`

- **Purpose**
  - Golden expected src-side trace for the same scenario, showing `videorate` output after conversion to target cadence.
  - Validates decimation/resampling from dense input to **10 fps** during reverse playback.

- **Important symbols/configuration**
  - `caps`: `video/x-raw`, `I420`, `320x240`, **`framerate=10/1`**.
  - Output buffer `dur=0.100000000` throughout (100 ms frame period).
  - Reverse segments mirror sink file (`rate=-1`, same 0–1s and 1–2s windows with flush/reset-time).
  - Per segment, output `pts` sequence is descending by 100 ms:
    - first reverse second: `0.9 ... 0.0`
    - second reverse second: `1.9 ... 1.0`
  - First buffer after each reverse segment is `discont`; subsequent are continuous.

- **Dependencies**
  - `videorate` frame-selection policy in reverse mode.
  - Segment/seek handling and timestamp rewriting consistency.
  - Validate flow comparison infrastructure.

- **Integration role**
  - Primary assertion that `videorate` enforces configured output cadence/timestamps under negative-rate segments.
  - Bridges sink-side dense timeline to sparse, normalized 10 fps source-side timeline.

- **Risks / fragility**
  - Any algorithmic tweak in frame picking near segment boundaries can alter expected checksums.
  - Reverse boundary handling (`0.9` vs `1.0` inclusion rules) is sensitive and can regress subtly.
  - EOS between segment runs is part of expected control flow; pipeline-control changes may invalidate this fixture.

- **Study notes**
  - Compare this file against sink expectation to understand exact decimation mapping (roughly every third source frame selected).
  - This pair is useful for diagnosing whether failures are due to upstream ordering (sink log) or `videorate` output policy (src log).

