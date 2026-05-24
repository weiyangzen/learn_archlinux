# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_vtt_subtitles.play/flow-expectations/log-sink-sink-expected

Source group: `group-024182-6bf9cb0139b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_vtt_subtitles.play/flow-expectations/log-sink-sink-expected](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_vtt_subtitles.play/flow-expectations/log-sink-sink-expected)

- **Purpose**
  - Golden expected sink trace for a GStreamer validate test of MP4 demuxed WebVTT subtitles (`qtdemux_vtt_subtitles.play`).
  - Encodes exact event/buffer sequence the test harness should observe.

- **Important symbols/config**
  - `event stream-start` with `GST_STREAM_FLAG_SPARSE` and `group-id=1` (subtitle stream semantics).
  - `event caps: application/x-subtitle-vtt` (decoded stream type expectation).
  - `event segment` in `TIME`, `start=0`, `stop=10s` (timeline contract).
  - Stream tags include `subtitle-codec="WebVTT subtitles"` and `container-specific-track-id=4`.
  - Global tags include `datetime=2025-02-20T17:37:42Z`, `encoder=GPAC-2.4-revrelease`, `container-format="ISO fMP4"`.
  - First buffer is `WEBVTT\n\n` with `flags=discont`, then 30 numbered cues.
  - Cue pacing alternates `0.333s/0.334s` durations to cover exactly 10s total.
  - Terminal `event eos`.

- **Dependencies**
  - Consumed by gst-validate flow-expectation comparison logic (log sink expected-vs-actual).
  - Implicitly depends on deterministic behavior from MP4 sample muxing metadata and `qtdemux` subtitle extraction.

- **Integration role**
  - Regression oracle for subtitle demux/timestamping correctness: ordering, caps, tags, timestamps, payload text, and EOS behavior.

- **Risks**
  - High brittleness: exact tag values (datetime/encoder string), track id, and cue text must match byte-for-byte.
  - Timing tolerance appears strict; rounding/timestamp normalization changes can fail test without functional regression.
  - Any upstream metadata regeneration of the test asset can invalidate expectations.

- **Study notes**
  - Verify three layers separately when debugging failures:
    1. Event protocol (`stream-start/caps/segment/tag/eos`).
    2. Temporal continuity (PTS/DTS monotonicity, 333/334ms cadence, 10s closure).
    3. Payload integrity (`WEBVTT` header + cue text formatting/newlines).

