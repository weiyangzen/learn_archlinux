# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.30fps/flow-expectations/log-videorate-sink-expected

Source group: `group-024914-73ff62e4fbab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.30fps/flow-expectations/log-videorate-sink-expected`

- **Purpose**
  - Golden expected sink-side event/buffer trace for a 30fps reverse-playback validate scenario.
  - Verifies downstream-observed flow after a flush + negative-rate segment seek.

- **Important symbols / configuration**
  - `caps`: `video/x-raw`, `I420`, `320x240`, progressive, `framerate=30/1`.
  - Timeline control: initial forward `segment`, then `flush-start`, `flush-stop reset-time=true`, then reverse `segment` with `rate=-1.000000`, `stop=1.0s`, `position=1.0s`, `flags=0x01`.
  - Buffers identified by `checksum`, with explicit `pts`, `dur` (~33.333 ms), and flags (`discont` heavily used).
  - Includes terminal `event eos`.

- **Dependencies**
  - Depends on deterministic upstream frame content (checksums must match).
  - Depends on GStreamer event semantics (`stream-start`, `caps`, `segment`, `flush-*`, `eos`) and videorate behavior under reverse segmenting.

- **Integration role**
  - Serves as regression oracle for validate flow checks at the sink boundary.
  - Confirms reverse ordering and timestamp stepping from `1.000000000` down to `0.000000000`.

- **Risks**
  - High brittleness to tiny timing/rounding differences (`0.033333333` vs `0.033333334`).
  - Checksum-based assertions can fail if upstream generation/conversion changes, even when behavior is functionally acceptable.
  - Frequent `discont` flags imply strict discontinuity expectations that may vary with implementation tweaks.

- **Study notes**
  - Sink trace shows a frame at exactly `1.0s` after reverse segment, then descending.
  - Compare with src trace: sink keeps `discont` on nearly all reverse buffers and differs at segment boundary handling.


### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.30fps/flow-expectations/log-videorate-src-expected`

- **Purpose**
  - Golden expected src-side trace for videorate in the same reverse 30fps scenario.
  - Captures how videorate itself emits frames/timestamps during reverse playback.

- **Important symbols / configuration**
  - Same caps and structural events as sink log, including reverse `segment` (`rate=-1.0`, `stop=1.0s`, `position=1.0s`).
  - Notable flags pattern:
    - First reverse buffer is `discont`.
    - Next reverse buffer is `gap` and reuses prior checksum (frame duplication/fill behavior).
    - Most subsequent buffers are unflagged.
  - PTS grid uses recurring 30fps values with nanosecond rounding (`...666667` / `...333334`).

- **Dependencies**
  - Depends on videorate’s reverse stepping and gap-filling policy.
  - Depends on validate harness parsing exact event/buffer text and checksums.

- **Integration role**
  - Defines element-output contract before downstream sink effects.
  - Used with sink expectation to isolate whether differences originate inside videorate or later pipeline stages.

- **Risks**
  - Precision/rounding sensitivity in expected PTS/duration text.
  - Behavioral coupling to current videorate gap/discontinuity logic; internal algorithm refactors can invalidate this oracle.

- **Study notes**
  - Src and sink expectations intentionally differ: src emits a `gap` frame near reverse start, while sink expectation uses pervasive `discont`.
  - Boundary behavior differs too: src starts reverse output at `0.966666667`, sink includes `1.000000000` first.  


