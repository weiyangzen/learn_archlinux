# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/dashdemux_tfdt_per_segment_not_per_fragment/flow-expectations/log-video-fakesink-sink-expected

Source group: `group-024171-8d98c1ba2892`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/dashdemux_tfdt_per_segment_not_per_fragment/flow-expectations/log-video-fakesink-sink-expected`

**Purpose**
- Golden expected sink log for a GStreamer validate test case targeting MP4 DASH demuxing when `tfdt` is applied per segment (not per fragment).
- Encodes the exact event/buffer timeline that `dashdemux -> video path -> fakesink` should produce.

**Important symbols / configuration in this artifact**
- `event segment`: `format=TIME`, zero-based start/base/time; establishes timeline origin.
- `buffer` fields: `dts`, `pts`, `dur`, `flags` are the core assertions.
- `dur` is consistently ~`0:00:00.041708333` (about 23.976 fps cadence).
- `flags` patterns:
  - First buffer has `discont` (expected stream start discontinuity).
  - Many buffers are `delta-unit` (non-keyframe/inter frames).
  - Some buffers have no explicit `delta-unit` flag (likely keyframe/access-point positions).
  - `tag-memory` appears on many entries and is part of expected output matching.
- `event eos` ends the expected flow.

**Dependencies**
- GStreamer validate framework log comparison machinery.
- DASH/MP4 demux behavior from `dashdemux`.
- The corresponding test media/manifest for this testcase.
- `fakesink` logging format stability (field names/precision/order).

**Integration role**
- Regression guard for timestamp derivation across DASH fragments/segments.
- Verifies decode-order output (`dts` monotonic) while allowing presentation reordering (`pts` not strictly monotonic in log order), consistent with B-frame streams.
- Confirms stream continuity from segment start through EOS for ~15.3s of content.

**Risks / brittleness**
- Highly brittle to tiny timing/rounding/flag-format changes in upstream GStreamer components.
- Log-format changes (even cosmetic) can fail test comparison.
- `tag-memory` behavior may vary with allocator/memory-path changes, increasing false negatives.
- If content encoding changes (GOP/B-frame pattern), many expected lines become invalid.

**Study notes**
- Check monotonic `dts` increments as the primary decode timeline invariant.
- Treat `pts` reordering as expected for inter-frame coded video.
- For failures, diff around first mismatch and classify by: segment event mismatch, per-buffer timestamp drift, or flag-set divergence.
- This file is expectation data, not executable logic; meaning comes from surrounding validate harness and testcase naming.

