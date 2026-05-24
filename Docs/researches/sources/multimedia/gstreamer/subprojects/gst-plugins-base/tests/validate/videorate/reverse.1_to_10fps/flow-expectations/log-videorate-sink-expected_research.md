# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.1_to_10fps/flow-expectations/log-videorate-sink-expected

Source group: `group-024913-c7309b310d1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.1_to_10fps/flow-expectations/log-videorate-sink-expected`

- **Purpose**: Golden flow log for the `videorate` test’s sink-side behavior when switching to reverse playback in the `reverse.1_to_10fps` scenario. It verifies event ordering and buffer timeline at the downstream sink probe.
- **Important symbols/configuration**:
  - `caps` shows sink stream is `video/x-raw` `I420` at **1/1 fps** (`320x240`).
  - Initial forward `segment` starts at `0`, then reverse phase uses a new `segment` with `rate=-1.0`, `flags=0x01` (segment update), `stop=1s`, `position=1s`.
  - `flush-start`/`flush-stop reset-time=true` marks direction/segment transition.
  - Buffer checksums (`5074...`, `d13b...`) identify two distinct source frames at `pts=0s` and `1s`.
  - `discont` appears on first buffer after each segment boundary.
- **Dependencies**:
  - Depends on GStreamer core event semantics (`stream-start`, `caps`, `segment`, `flush`, `eos`).
  - Depends on deterministic frame content/checksum generation in the test pipeline.
- **Integration role**:
  - Used by gst-validate flow comparison to assert that reverse seek/segment handling preserves expected sink-visible timing and frame order.
  - Complements the src-side expectation to separate upstream `videorate` output behavior from downstream sink reception.
- **Risks**:
  - Highly timing-sensitive fixture; small behavioral changes in segment handling or discont flagging can break tests.
  - Checksum-based assertions can fail if upstream test assets or color conversion behavior changes.
- **Study notes**:
  - Sink sees sparse 1 fps cadence (two unique frames total), even though testcase name mentions `1_to_10fps`; rate expansion happens at `videorate` src side, not reflected here.
  - Reverse segment outputs frames in reverse temporal order (`1s` then `0s`) with discontinuities around flush/segment reset.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.1_to_10fps/flow-expectations/log-videorate-src-expected`

- **Purpose**: Golden flow log for `videorate` src-pad output during reverse playback, validating frame interpolation/duplication policy when converting from low input rate to higher output rate.
- **Important symbols/configuration**:
  - `caps` at src are `video/x-raw` `I420` at **10/1 fps**.
  - Initial forward phase emits one `discont` buffer at `pts=0`, `dur=100ms`.
  - After `flush` + reverse `segment` (`rate=-1.0`, `stop=1s`, `position=1s`), output runs from `pts=0.9s` down to `0.0s` in `100ms` steps.
  - First reverse buffer is `discont`; following repeated synthetic frames are marked `gap`.
  - All reverse buffers share checksum `5074...`, showing duplication of the same source frame to satisfy 10 fps cadence.
- **Dependencies**:
  - Depends on `videorate` internal policy for reverse stepping, duplication, `gap` flag emission, and timestamp quantization.
  - Depends on validator comparing exact event/buffer sequence and metadata.
- **Integration role**:
  - Core oracle for this test case: proves `videorate` can emit correctly timestamped reverse stream at higher framerate than input.
  - Ensures upstream/downstream negotiation difference is correct (`1 fps` sink-side source frames vs `10 fps` videorate output).
- **Risks**:
  - Reverse timestamp rounding/ordering regressions will surface here first.
  - `gap` flag semantics may vary across plugin changes, causing fixture churn.
  - Assumes deterministic flush/segment transition ordering; scheduler changes may require expectation updates.
- **Study notes**:
  - This fixture encodes a key rule: in reverse mode with insufficient historical frames, `videorate` back-fills target cadence using duplicated buffers flagged as `gap`.
  - Useful reference for debugging seek-related regressions where playback direction changes and frame pacing must stay monotonic in reverse time.

