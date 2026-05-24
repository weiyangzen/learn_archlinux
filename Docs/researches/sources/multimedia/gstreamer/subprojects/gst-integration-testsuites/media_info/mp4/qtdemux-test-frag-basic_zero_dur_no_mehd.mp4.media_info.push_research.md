# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/qtdemux-test-frag-basic_zero_dur_no_mehd.mp4.media_info.push

Source group: `group-024123-32d354b67d72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/mp3_h265.0.mp4.media_info`

**Purpose**
- Golden `media_info` snapshot for an MP4 containing **MP3 audio + H.265 video**, used to validate demux/parsing output (timestamps, frame ordering, checksums, caps, tags).

**Important symbols / configuration**
- File-level: `duration="10031000000"` (~10.031s), `frame-detection="1"`, `skip-parsers="0"`, `seekable="true"`.
- Audio stream (`id=/001`): `audio/mpeg` (MPEG-1 Layer III), `rate=44100`, `channels=1`, constant frame duration `26122448` ns, per-frame checksums.
- Video stream (`id=/002`): `video/x-h265`, `stream-format=hvc1`, `profile=main-10`, `level=2.1`, `320x240`, `30/1`, 10-bit 4:2:0, codec_data embedded.
- Video timing shows reordering: PTS is not monotonic while DTS/running-time progression reflects decode/display separation (B-frame behavior).
- Sentinel values appear repeatedly: `offset-end=18446744073709551615`, segment `duration=18446744073709551615` (unknown/unbounded markers).

**Dependencies**
- Depends on GStreamer demux/parser behavior and the media-info extraction pipeline producing deterministic caps/timestamps/checksums.
- Implicitly tied to MP4 demux + MP3/H265 parsing behavior in integration tests.

**Integration role**
- Regression oracle for mixed-codec MP4 handling: stream discovery, caps negotiation metadata, timestamp math, A/V track tags, and frame checksum stability.

**Risks**
- Very brittle to benign pipeline changes (caps field ordering, parser behavior, timestamp normalization, checksum differences).
- Huge frame list increases maintenance cost and diff noise.
- Tag values (e.g., bitrate fields) may reflect mux metadata rather than measured throughput; easy to misinterpret in tests.

**Study notes**
- Focus on invariants: stream count/types, key caps fields, segment start offsets, PTS/DTS pattern class, keyframe cadence, checksum continuity.
- Treat unknown-value sentinels as expected behavior in this fixture, not parse failure.

---

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/qtdemux-test-frag-basic_zero_dur_no_mehd.mp4.media_info`

**Purpose**
- Golden snapshot for a **fragmented MP4 (fMP4)** qtdemux scenario: “zero duration, no `mehd`”, validating demux timing and frame ordering under incomplete movie-duration signaling.

**Important symbols / configuration**
- File-level: `duration="2000000000"` (2s), `skip-parsers="1"`, `frame-detection="1"`.
- Single video stream: `video/x-h264` (`avc`, High@L1.1), `320x240`, `framerate=3/1`.
- Segment starts at `333333333` ns with open-ended stop/duration (`184467...` unknown markers).
- 6 frames total at ~333ms each; PTS/DTS show reorder pattern; keyframes at frame IDs `0` and `3`.
- All frame offsets are unknown sentinel (`184467...`), expected for this fixture shape.

**Dependencies**
- Depends on qtdemux fragmented-MP4 timestamp reconstruction and parser-skipping path (`skip-parsers=1`).
- Uses checksum validation to ensure deterministic decoded-frame identity.

**Integration role**
- Targeted regression test for tricky fMP4 metadata edge case (missing `mehd`, zero duration) while still producing coherent stream timing.

**Risks**
- Highly sensitive to timestamp policy changes in qtdemux.
- Unknown byte offsets limit ability to catch byte-position regressions.
- Small sample size (6 frames) may not catch longer-run drift issues.

**Study notes**
- Verify timeline consistency despite missing duration metadata: segment start, DTS progression, PTS reorder correctness, final file duration coherence.

---

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/qtdemux-test-frag-basic_zero_dur_no_mehd.mp4.media_info.push`

**Purpose**
- Push-mode counterpart of the previous fixture (`pushfile:///` URI), validating that **push-based ingestion** yields the same demuxed media characteristics.

**Important symbols / configuration**
- Same structural/test data as non-push file: duration 2s, `skip-parsers=1`, one H.264 stream, same 6-frame timing/checksums, same unknown offset sentinels.
- Main observable delta is transport URI scheme (`pushfile:///...`) and minor caps field ordering.

**Dependencies**
- Depends on push-mode source path plus identical qtdemux/media-info extraction behavior as pull-mode case.

**Integration role**
- Confirms pull vs push parity for this fragmented MP4 edge case; guards against mode-specific regressions.

**Risks**
- Duplicate golden data can drift if one fixture updates without the other.
- Exact text comparison may fail on harmless serialization-order changes.

**Study notes**
- Compare against the non-push fixture by semantic fields (timestamps/checksums/caps values), not textual key ordering only.

