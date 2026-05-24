# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.10_to_30fps/flow-expectations/log-videorate-sink-expected

Source group: `group-024912-00209b4cc76e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.10_to_30fps/flow-expectations/log-videorate-sink-expected`

- **Purpose**: Golden trace for the `videorate` **sink-side** flow during a reverse-playback scenario. It captures what arrives before rate conversion (input cadence).
- **Important symbols/configuration**:
  - Caps are `video/x-raw` `I420` at `320x240`, `framerate=10/1`.
  - Initial forward segment is open-ended, then `flush-start`/`flush-stop(reset-time=true)`.
  - Reverse segment has `rate=-1.0`, `stop=1.0s`, `position=1.0s`, `flags=0x01`.
  - Buffer duration is consistently `0.100000000` (10 fps).
  - Buffers in reverse phase are all marked `discont`; checksums run from `1.0s` down to `0.0s`.
- **Dependencies**:
  - GStreamer event model (`stream-start`, `caps`, `segment`, `flush-*`, `eos`).
  - Validate harness that compares per-buffer checksum/PTS/duration/flags to this file.
- **Integration role**:
  - Acts as the sink-pad expectation in `flow-expectations`, ensuring reverse seek/segment behavior is correct at input cadence before upsampling.
- **Risks**:
  - Very brittle to timing/segment behavior changes (flag placement, boundary handling, timestamp formatting).
  - Any upstream frame-content shift changes checksum baselines and fails validation.
- **Study notes**:
  - Sequence shows 10 fps reverse stepping (`1.0 -> 0.0` in 100 ms steps).
  - Forward pre-roll includes two frames before reverse flush/seek.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse.10_to_30fps/flow-expectations/log-videorate-src-expected`

- **Purpose**: Golden trace for the `videorate` **src-side** output during reverse playback after converting 10 fps input to 30 fps output.
- **Important symbols/configuration**:
  - Caps change to `framerate=30/1` (same format/size otherwise).
  - Reverse segment uses same seek semantics (`rate=-1.0`, `stop=1.0s`, `position=1.0s`).
  - Output buffers are ~`0.033333333` long; timestamps descend in 33.333 ms steps.
  - Repeated checksums plus `gap` flags show frame duplication/fill behavior.
  - First reverse output starts at `0.966666667` (not `1.0s`), indicating 30 fps grid alignment near upper boundary.
- **Dependencies**:
  - `videorate` duplication/gap signaling behavior.
  - Validate comparator for exact PTS/duration/flags/checksum stream matching.
- **Integration role**:
  - Confirms rate-conversion policy under reverse playback: each 10 fps frame expands into ~3 output ticks, with gap-marked synthetic continuity frames.
- **Risks**:
  - Nanosecond rounding differences (`0.033333333` vs `0.033333334`) are intentionally encoded and can regress easily.
  - Changes to gap-flag policy or boundary inclusion/exclusion will break this expected log.
- **Study notes**:
  - Pattern is consistent: a content frame followed by repeated checksum frames marked `gap`.
  - Reverse output covers exactly the 1-second window on a 30 fps timeline and ends at `0.0s` before `eos`.

