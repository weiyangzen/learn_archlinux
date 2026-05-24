# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/check_keyframes_in_compositor_two_sources/flow-expectations/log-videosink-sink-expected

Source group: `group-024001-46580a7dc856`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/check_keyframes_in_compositor_two_sources/flow-expectations/log-videosink-sink-expected`

**Purpose**
Golden sink-trace for a GES/GStreamer scenario test (`check_keyframes_in_compositor_two_sources`). It defines the exact event/buffer sequence the test expects from `log-videosink` to validate timeline playback and keyframe behavior around seeks/flushes.

**Important symbols / configuration captured**
- `stream-start` with `GST_STREAM_FLAG_NONE`.
- Fixed output caps: `video/x-raw`, `I420`, `500x500`, `10/1` fps, `bt601`, `jpeg` chroma-site, `1/1` PAR.
- Initial TIME segment: `0s -> 2s`, then a boundary segment `2s -> 2s+1ns`.
- Buffer cadence: mostly `100ms` duration (10 fps), plus one `1ns` tail buffer at `2.000000000`.
- `content-id` progression pattern:
  - Forward: `0..10` (0.0s to 1.0s)
  - Reverse: `9..1` (1.1s to 1.9s)
  - Tail: `11` at 2.0s
- Post-EOS seek/flush cycles:
  - Flush + segment `1s->2s`, emits `content-id=10` at `1.0s`
  - Flush + segment `1s->3s`, emits `content-id=0` at `1.0s`

**Dependencies**
- GStreamer event semantics (`segment`, `flush-start/stop`, `eos`, timestamps/durations).
- `GstVideoMeta` presence on every buffer.
- Test harness comparator that treats this file as expected output for `log-videosink`.

**Integration role**
Acts as a strict oracle in scenario-based regression tests. If compositor/keyframe selection, seek handling, or segment math changes, the actual log diverges and the test fails.

**Risks / fragility**
- Highly brittle to tiny timing changes (`1ns` segment/buffer at 2s).
- Sensitive to exact event ordering (`eos` followed by flush/segment restarts).
- `content-id` mapping is implementation-dependent; changes in frame identity generation can fail test even if visual output is acceptable.
- Caps lock-in (`I420`, `500x500`, `10fps`) may fail if negotiation behavior evolves.

**Study notes**
- This expectation verifies both continuous playback and post-EOS re-segmentation behavior.
- The reverse `content-id` run suggests deliberate keyframe/compositor timeline logic under test, not simple linear frame emission.
- The two post-flush one-frame outputs at the same PTS (`1.0s`) but different `content-id` values are likely the core assertion for “two sources + keyframe selection” correctness.

