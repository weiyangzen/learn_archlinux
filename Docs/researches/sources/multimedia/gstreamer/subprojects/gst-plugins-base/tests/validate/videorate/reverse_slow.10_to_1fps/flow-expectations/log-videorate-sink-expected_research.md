# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.10_to_1fps/flow-expectations/log-videorate-sink-expected

Source group: `group-024921-585de8a3d56b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.10_to_1fps/flow-expectations/log-videorate-sink-expected`

- **Purpose**: Golden expected sink-pad trace for `videorate` in reverse slow playback (`rate=-0.5`) with input at `10/1` fps; captures full pre-videorate buffer flow/events for validation.
- **Important symbols/config**: `caps` stays `video/x-raw, format=I420, framerate=10/1`; `segment` switches from normal playback to reverse segments `0→5s` and `5→10s`; repeated `flush-start/flush-stop(reset-time=true)` before each reverse segment; frequent `flags=discont`.
- **Behavior encoded**: In reverse segments, buffers descend by `0.1s` PTS steps (10 fps), e.g. `5.0, 4.9, ... 0.0` then `10.0 ... 5.0`; sink log preserves dense frame timeline and content checksums.
- **Dependencies**: Depends on deterministic upstream frame generator/checksum pipeline, GStreamer event ordering (`stream-start`, `caps`, `segment`, `eos`), and stable timestamp math for reverse seeks.
- **Integration role**: Baseline for validate harness to confirm input-side continuity/discontinuity and exact reverse-segment packetization before `videorate` drops/retimes frames.
- **Risks**: Highly brittle to tiny timing/rounding changes (seek boundary inclusion, reverse segment position semantics), source pattern changes (checksum drift), or discont-flag policy updates.
- **Study notes**: This file is the “high-rate truth” used to explain `log-videorate-src-expected`; src outputs are a sparse subset derived from this dense reverse stream.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/reverse_slow.10_to_1fps/flow-expectations/log-videorate-src-expected`

- **Purpose**: Golden expected src-pad trace after `videorate` conversion from `10/1` fps to `1/1` fps under reverse slow segments.
- **Important symbols/config**: `caps` shows negotiated `framerate=1/1`; output `dur=1.000000000` for each buffer; same reverse segment definitions as sink (`rate=-0.5`, stops at `5s` and `10s`).
- **Behavior encoded**: For each 5-second reverse chunk, output is 5 frames at 1-second PTS spacing (`4,3,2,1,0` then `9,8,7,6,5`), with first frame in each chunk marked `discont`.
- **Dependencies**: Depends on `videorate` frame selection policy in reverse mode, segment/seek event handling, and deterministic mapping from sink-frame checksums to selected output frames.
- **Integration role**: Primary assertion of `videorate` functionality: decimation + retimestamping from dense reverse input to 1 fps output while maintaining expected content ordering across flush/segment boundaries.
- **Risks**: Off-by-one boundary behavior is sensitive here (notably output starts at `4.0`/`9.0`, not `5.0`/`10.0`), so algorithmic tweaks in reverse windowing can break this expectation without obvious regressions elsewhere.
- **Study notes**: Cross-check with sink log confirms checksum lineage: src frames correspond to selected near-boundary sink frames from each 1-second reverse interval, then normalized to integer-second PTS at 1 fps.

