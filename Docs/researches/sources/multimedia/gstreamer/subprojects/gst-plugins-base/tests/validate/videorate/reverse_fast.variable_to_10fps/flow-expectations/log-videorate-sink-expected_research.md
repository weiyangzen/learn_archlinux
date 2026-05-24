# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_fast.variable_to_10fps/flow-expectations/log-videorate-sink-expected

Source group: `group-024920-845af9ed5e2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_fast.variable_to_10fps/flow-expectations/log-videorate-sink-expected`

- **Purpose**: Golden expected sink-pad flow log for a `videorate` reverse-playback scenario (`reverse_fast.variable_to_10fps`), capturing upstream/raw cadence before `videorate` output normalization.
- **Important symbols/configuration**:
  - Events: `stream-start`, `caps`, `segment`, `flush-start`, `flush-stop(reset-time=true)`, `eos`.
  - Caps: `video/x-raw`, `I420`, `320x240`, progressive, **framerate `0/1`** (not fixed at sink input here).
  - Reverse segments: `rate=-2.0`, `flags=0x01`, windows `0..1s` then `1..2s`, positions at segment stop (`1s`, `2s`).
  - Buffers: ~30fps pacing (`dur` ~`0.033333333/334`), descending PTS during reverse, frequent `discont` flags.
  - Frame identity tracked by SHA1-like `checksum=...` per buffer.
- **Dependencies**:
  - Depends on GStreamer event/segment semantics and deterministic frame checksums from test media.
  - Consumed by validate/flow-expectation comparison tooling (exact ordering/timestamps matter).
- **Integration role**:
  - Acts as reference for sink-side behavior across flush/seek boundaries and reverse stepping at high temporal density.
  - Pairs with src expected log to verify `videorate` transformation from dense input cadence to target output cadence.
- **Risks**:
  - Highly brittle to timestamp rounding, segment math, or checksum drift from codec/color conversion changes.
  - Heavy `discont` usage can mask subtle continuity regressions if checker expectations are overly permissive.
- **Study notes**:
  - Compare checksum sequence against src log: sink contains many intermediate frames that src drops.
  - Key validation axis: reverse ordering and correct segment boundary handling after each flush-stop.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_fast.variable_to_10fps/flow-expectations/log-videorate-src-expected`

- **Purpose**: Golden expected src-pad flow log showing `videorate` output after rate conversion in the same reverse-fast test.
- **Important symbols/configuration**:
  - Caps are fixed to **framerate `10/1`** at src output.
  - Initial forward pre-roll emits one `0.0s` frame with `dur=0.1s`.
  - Reverse segments match sink control flow (`rate=-2.0`, `0..1s`, then `1..2s`, with flush reset-time).
  - Buffers are decimated to 10fps (`pts` step `0.1s`), descending in reverse windows.
  - First frame after each reverse segment is `discont`; subsequent frames mostly continuous.
- **Dependencies**:
  - Depends on `videorate` frame selection policy and GStreamer segment/seek behavior.
  - Uses checksum identity linkage to sink/source expectations for frame-pick correctness.
- **Integration role**:
  - Primary oracle for `videorate` functional outcome: from variable/high-density input to stable 10fps output under reverse playback.
  - Verifies both temporal normalization (`dur=0.1s`) and frame choice at boundaries.
- **Risks**:
  - Off-by-one frame selection near segment edges (`1.0s`, `2.0s`) can fail expectations.
  - Any policy change in `videorate` (rounding/selection) may require updating checksums and PTS list.
- **Study notes**:
  - Directly map each src checksum to sink sequence to understand which source frames are retained.
  - Boundary behavior is critical: output starts at `0.9s`/`1.9s` for reverse windows, not exactly at segment stop frame except where selected.

