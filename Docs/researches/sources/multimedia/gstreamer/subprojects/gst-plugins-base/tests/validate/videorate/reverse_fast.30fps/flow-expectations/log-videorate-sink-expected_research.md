# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_fast.30fps/flow-expectations/log-videorate-sink-expected

Source group: `group-024919-51544f79c8ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_fast.30fps/flow-expectations/log-videorate-sink-expected`

- **Purpose**
  - Golden expected event/buffer trace at the `videorate` **sink pad** for the `reverse_fast.30fps` validate scenario.
  - Captures what upstream delivers into `videorate` before `videorate` retimes/normalizes output.

- **Important symbols / configuration**
  - `caps`: `video/x-raw`, `I420`, `320x240`, `framerate=30/1`, progressive.
  - Initial forward segment, then `flush-start` / `flush-stop(reset-time=true)`.
  - Reverse segment: `rate=-2.0`, `stop=1.0s`, `position=1.0s`, `flags=0x01` (segment flag set).
  - Buffers include SHA-like `checksum` values plus `pts`/`dur`.
  - Nearly every reverse buffer is `flags=discont`; durations alternate `0.033333333` / `0.033333334` due to timestamp quantization.

- **Dependencies**
  - GStreamer event model (`stream-start`, `caps`, `segment`, `flush`, `eos`).
  - Validate harness comparing runtime trace to this fixture.
  - `videorate` reverse-playback handling logic and timestamp math.

- **Integration role**
  - Acts as regression oracle for input behavior during reverse fast playback.
  - Verifies upstream/discontinuity behavior presented to `videorate` after seek/flush.

- **Risks / fragility**
  - High sensitivity to tiny timing/rounding changes (ns-level duration/PTS differences).
  - Frequent `discont` flags imply tests may fail if discontinuity policy changes.
  - Checksum-based assertions depend on deterministic frame content/order.

- **Study notes**
  - Sink trace includes frame at `pts=1.000000000` after reverse segment, then descending frames to `0.0`.
  - Repeated first/last checksums (`d13b...`, `5074...`) indicate boundary reuse/edge handling.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_fast.30fps/flow-expectations/log-videorate-src-expected`

- **Purpose**
  - Golden expected trace at the `videorate` **src pad** for the same scenario.
  - Shows how `videorate` transforms sink input into output timing/content.

- **Important symbols / configuration**
  - Same caps and same reverse segment control sequence (`flush` + `rate=-2.0` segment).
  - Output starts reverse stream at `pts=0.966666667` (not `1.0`), then regular descending 30fps cadence.
  - One explicit `flags=gap` buffer at `pts=0.933333334` reusing checksum `012c...`.
  - After first reverse `discont`, most buffers are continuous (few/no `discont` flags), indicating normalization by `videorate`.

- **Dependencies**
  - `videorate` frame duplication/drop/gap logic.
  - Segment-to-output timestamp mapping for negative playback rates.
  - Validate comparator expecting exact PTS/duration/flags/checksum sequence.

- **Integration role**
  - Primary behavioral contract for `videorate` output in reverse-fast mode.
  - Confirms `videorate` converts irregular/discontinuous sink input into stable output timeline with gap signaling.

- **Risks / fragility**
  - Timestamp rounding pattern (`...667`/`...334`) is implementation-sensitive.
  - `gap` flag semantics can shift with algorithm updates, causing fixture churn.
  - Any change in reverse boundary policy (whether to emit `1.0s` frame) will break this expected log.

- **Study notes**
  - Key sink-vs-src delta: sink has pervasive `discont`; src mostly cleans this up and emits one `gap`.
  - Missing `1.0s` output frame plus duplicated checksum at first two reverse outputs suggests deliberate boundary clipping/interpolation policy in `videorate`.

