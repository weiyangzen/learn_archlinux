# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.variable_to_10fps/flow-expectations/log-videorate-sink-expected

Source group: `group-024925-b6c4462f0ef3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.variable_to_10fps/flow-expectations/log-videorate-sink-expected`

- **Purpose**: Golden sink-pad trace for `videorate` in a reverse, slow-rate (`rate=-0.5`) seek scenario. It records what arrives at `videorate` input before frame-rate conversion.
- **Important symbols/configuration**:
  - Caps show raw input as `video/x-raw`, `I420`, `320x240`, `framerate=0/1` (unknown/variable input cadence).
  - Buffers are mostly ~`33.333ms` duration, indicating ~30fps source cadence.
  - Two reverse segments are validated: `[0s,1s]` then `[1s,2s]`, each preceded by `flush-start/flush-stop(reset-time=true)`.
  - Reverse segments use `flags=0x01` (segment flag present in trace) and `rate=-0.500000`.
  - Frequent `flags=discont` marks discontinuities during reverse stepping and seek boundaries.
- **Dependencies**: Consumed by GstValidate flow-expectation comparison logic; relies on deterministic event ordering, timestamps, and frame checksums produced by the test media/pipeline.
- **Integration role**: Acts as the upstream oracle to confirm seek/segment behavior and exact reverse input frame sequence into `videorate`.
- **Risks**:
  - Highly brittle to timing/rounding changes (e.g., nanosecond edge handling around segment boundaries).
  - Any checksum drift from media generation/path changes will fail validation even if behavior is functionally close.
  - Discontinuity flag behavior is strict; internal flag policy changes can cause regressions in this test.
- **Study notes**:
  - Sequence clearly descends in PTS during reverse playback (e.g., `1.000 -> 0.966... -> ... -> 0.000`, then `2.000 -> ... -> 1.000`).
  - This file is best read alongside the src expectation to see which input frames are retained/dropped for 10fps output.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.variable_to_10fps/flow-expectations/log-videorate-src-expected`

- **Purpose**: Golden src-pad trace for the same scenario, validating `videorate` output after conversion to a fixed 10fps stream during reverse playback.
- **Important symbols/configuration**:
  - Caps change to `framerate=10/1`, proving `videorate` normalization target.
  - Output buffer duration is fixed at `100ms`.
  - Reverse segment structure matches sink expectations (`rate=-0.5`, `[0,1]` then `[1,2]`, with flush/reset-time between runs).
  - Output PTS decrements in `100ms` steps (`0.9, 0.8, ...` and `1.9, 1.8, ...`), with `discont` mainly on first frame after discontinuities.
- **Dependencies**: Same GstValidate expectation machinery; semantically depends on `videorate` frame-selection policy under reverse/seek conditions.
- **Integration role**: Regression oracle for the core behavior under test: downsampling variable/~30fps reverse input to exact 10fps reverse output with correct timing/events.
- **Risks**:
  - Sensitive to frame-picking policy changes (which exact checksum lands on each 100ms output slot).
  - Timestamp quantization or segment-boundary policy changes can shift first emitted frame (`0.9` vs nearby candidates), causing strict mismatch.
  - EOS/flush ordering is part of contract here; scheduler/event-order changes can break test.
- **Study notes**:
  - Checksums correspond to a subset of sink-side frames, showing deterministic decimation rather than interpolation in this case.
  - Together with sink log, this file is the clearest evidence of how reverse seeks plus fixed-fps output are expected to behave.

