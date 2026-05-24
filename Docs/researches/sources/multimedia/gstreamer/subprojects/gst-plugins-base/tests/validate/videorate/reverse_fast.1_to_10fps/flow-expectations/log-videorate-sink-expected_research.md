# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_fast.1_to_10fps/flow-expectations/log-videorate-sink-expected

Source group: `group-024918-ebbb18071ade`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_fast.1_to_10fps/flow-expectations/log-videorate-sink-expected`

- **Purpose**: Golden expected sink-pad event/buffer trace for `videorate` in a reverse playback scenario (`rate=-2.0`) with a `1 fps` raw I420 stream.
- **Important symbols/configuration**:
  - `caps`: `video/x-raw`, `I420`, `320x240`, `framerate=1/1`.
  - Initial forward segment (`start=0`, `stop=none`), then `flush-start/flush-stop(reset-time=true)`.
  - Reverse segment: `stop=1.0s`, `rate=-2.000000`, `flags=0x01`, `position=1.0s`.
  - Buffers identified by checksums (`5074...` and `d13b...`), with `discont` on first forward and both reverse-emitted buffers.
- **Dependencies**:
  - GStreamer event model (`stream-start`, `caps`, `segment`, flush, `eos`).
  - Deterministic frame content/checksum generation in validate harness.
- **Integration role**:
  - Acts as strict oracle for sink-side behavior in gst-validate flow comparison.
  - Verifies reverse seek/segment handling and output frame order at sink-facing cadence.
- **Risks**:
  - Brittle to harmless changes in checksum generation, buffer flags, or segment formatting.
  - Any timing/segment semantics change in `videorate` can fail this expectation even if behavior is still acceptable.
- **Study notes**:
  - Reverse path outputs the later frame first (`pts=1.0s`) then earlier (`0.0s`), confirming backward traversal.
  - Sink trace is sparse (1 fps), unlike src trace’s expanded 10 fps pacing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_fast.1_to_10fps/flow-expectations/log-videorate-src-expected`

- **Purpose**: Golden expected source-pad trace showing `videorate` output behavior when converting to `10 fps` and then running reverse playback.
- **Important symbols/configuration**:
  - `caps`: same format/size, but `framerate=10/1`.
  - Initial forward segment outputs one `100 ms` buffer (`dur=0.1s`, `discont`).
  - After flush + reverse segment (`rate=-2.0`, `stop=1.0s`, `position=1.0s`), outputs descending PTS from `0.9s` to `0.0s`.
  - First reverse buffer is `discont`; remaining are `gap`, all with same checksum (`5074...`), indicating frame repetition/fill.
- **Dependencies**:
  - `videorate` frame interpolation/repetition semantics and gap-flag policy.
  - Validate log comparator requiring exact ordering/flags/timestamps.
- **Integration role**:
  - Encodes expected src-side rate-conversion contract under reverse seeking.
  - Cross-checks that reverse timeline is emitted in 10 fps quanta with proper discontinuity and gap marking.
- **Risks**:
  - High sensitivity to policy changes for `gap` vs non-`gap` buffers.
  - Small timestamp rounding or segment interpretation changes can break expected lines.
- **Study notes**:
  - This file is the key evidence that reverse playback is represented as backward 100 ms steps.
  - Comparing with sink expectation highlights `videorate` expansion at src vs downstream consumption cadence at sink.

