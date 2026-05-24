# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.1_to_10fps/flow-expectations/log-videorate-sink-expected

Source group: `group-024923-bccf0c8a3a90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.1_to_10fps/flow-expectations/log-videorate-sink-expected`

- Purpose: Golden flow log for the `videorate` **sink pad** (input side) in a reverse-playback slow-rate scenario. It asserts what upstream delivers before `videorate` transforms timing/rate.
- Important symbols/configuration: `stream-start` (`group-id=1`), raw video caps `I420 320x240`, input framerate `1/1`, initial TIME segment, then `flush-start`/`flush-stop(reset-time=true)` and a new reverse segment (`rate=-0.5`, `stop=1s`, `position=1s`, `flags=0x01`).
- Buffer behavior: Two distinct frame checksums appear at `pts=0s` and `1s` in forward phase; after reverse segment they appear in reverse timestamp order (`1s` then `0s`), both marked `discont`.
- Dependencies: Consumed by gst-validate flow-expectation matching; depends on stable event ordering, deterministic frame content (checksums), and GStreamer segment/flush semantics.
- Integration role: Baseline for validating seek/segment handling at `videorate` input, and for cross-checking against the corresponding src-side transformed output.
- Risks: Fragile against changes in seek/flush sequencing, segment-flag encoding (`0x01` numeric form), checksum drift from upstream test pattern changes, or subtle discontinuity-flag policy changes.
- Study notes: This file is best read together with the `src` expectation to isolate whether regressions are input propagation vs `videorate` frame synthesis/timestamping.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.1_to_10fps/flow-expectations/log-videorate-src-expected`

- Purpose: Golden flow log for the `videorate` **src pad** (output side), showing how `videorate` converts sparse 1 fps input into 10 fps output during reverse slow playback.
- Important symbols/configuration: Output caps switch to framerate `10/1` (same format/size otherwise), same flush-and-resegment pattern, reverse segment with `rate=-0.5`, `stop=1s`, `position=1s`.
- Buffer behavior: Forward phase emits one `discont` frame at `pts=0.0` with `dur=0.1s`; reverse phase emits frames from `0.9s` down to `0.0s` in `0.1s` steps. First reverse output is `discont`, subsequent ones are `gap`.
- Dependencies: gst-validate expectation comparator; `videorate` duplicate/gap generation rules; deterministic checksum source frame used for repeated output.
- Integration role: Verifies core `videorate` contract under reverse slow playback: timestamp grid quantization to 10 fps, descending PTS in reverse segment, and GAP marking for synthesized/duplicated frames.
- Risks: High sensitivity to off-by-one boundary handling (`0.9..0.0` set), GAP-flag policy changes, and reverse-segment interpretation differences across versions.
- Study notes: Repeated identical checksum across reverse outputs indicates frame reuse rather than novel content; this is the key signal distinguishing rate-converted duplicates from true decoded frame sequence.

