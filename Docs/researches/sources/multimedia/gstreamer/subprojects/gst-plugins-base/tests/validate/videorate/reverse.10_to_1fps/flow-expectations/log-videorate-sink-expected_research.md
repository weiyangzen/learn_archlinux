# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.10_to_1fps/flow-expectations/log-videorate-sink-expected

Source group: `group-024911-0c65b699d814`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.10_to_1fps/flow-expectations/log-videorate-sink-expected`

- **Purpose**
  - Golden sink-side event/buffer trace for a `videorate` reverse-playback validation case with 10 fps raw input.
  - Verifies upstream timeline behavior (including flush/segment boundaries and reverse segments) before `videorate` output reduction is applied.

- **Important symbols / configuration**
  - `caps`: `video/x-raw`, `format=I420`, `framerate=10/1`, `320x240`, progressive.
  - Forward pre-roll: initial buffers at `pts=0.0` and `0.1` (`dur=100ms`).
  - Reverse segments:
    - Segment 1: `start=0`, `stop=5s`, `rate=-1.0`, `flags=0x01`, `position=5s`.
    - Segment 2: `start=5s`, `stop=10s`, `rate=-1.0`, `flags=0x01`, `position=10s`.
  - Dense descending PTS buffers in 100 ms steps within each reverse segment.
  - Frequent `flags=discont` on reverse buffers; EOS emitted per reverse segment.

- **Dependencies**
  - GStreamer event model: `stream-start`, `caps`, `segment`, `flush-start/stop`, `eos`.
  - Checksum-based frame identity matching (SHA-like digest strings) used by validate harness.

- **Integration role**
  - Serves as sink expectation input for validate tests to confirm reverse seek/segment emission and frame ordering from the source side into `videorate` pipeline path.
  - Paired with `log-videorate-src-expected` to ensure transformation from 10 fps sink stream to 1 fps source stream is correct.

- **Risks**
  - Highly brittle to any behavioral change in reverse-seek discontinuity handling (`discont` frequency).
  - Checksum expectations can break with tiny upstream decoding/color/layout differences.
  - Segment/EOS sequencing assumptions may fail across platform or scheduler variations.

- **Study notes**
  - Useful pattern: inspect reverse windows as closed intervals stepped by input frame duration (`100 ms`) with descending PTS.
  - The first reverse output in each window starts at segment `position` (5s, 10s), then decrements by one input-frame tick.


## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.10_to_1fps/flow-expectations/log-videorate-src-expected`

- **Purpose**
  - Golden src-side trace proving `videorate` converts 10 fps input into 1 fps output during reverse playback windows.

- **Important symbols / configuration**
  - `caps`: same raw format/size, but `framerate=1/1` (key assertion vs sink log’s `10/1`).
  - Output `dur=1.000000000` on buffers (1-second spacing).
  - Reverse segment 1 (`0..5s`, `rate=-1`): output PTS sequence `4,3,2,1,0`.
  - Reverse segment 2 (`5..10s`, `rate=-1`): output PTS sequence `9,8,7,6,5`.
  - First buffer after each flush/segment is `discont`; subsequent buffers mostly continuous.

- **Dependencies**
  - Depends on prior sink-side frame stream and deterministic frame selection policy inside `videorate`.
  - Uses checksum matching to confirm which original frame is chosen for each 1-second output slot.

- **Integration role**
  - Core oracle for `videorate` decimation logic under reverse playback + segmented seeks.
  - Confirms both temporal resampling (10:1 reduction) and timestamp normalization at src pad.

- **Risks**
  - Rounding/selection policy changes in `videorate` (e.g., nearest/previous frame choice) will invalidate expected checksums/PTS mapping.
  - Reverse boundary handling (inclusive/exclusive at 5s/10s) is sensitive and easy to regress.
  - EOS-per-segment behavior may vary if pipeline control flow changes.

- **Study notes**
  - Frame choice appears to select one representative per reverse second bucket, excluding the exact segment start’s top endpoint in output (`5s` window emits `4..0`, `10s` window emits `9..5`).
  - Compare against sink log to trace exact origin frame for each emitted 1 fps output sample.

