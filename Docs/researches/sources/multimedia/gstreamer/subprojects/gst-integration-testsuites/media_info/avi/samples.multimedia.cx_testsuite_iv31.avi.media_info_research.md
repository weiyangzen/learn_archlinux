# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/avi/samples.multimedia.cx_testsuite_iv31.avi.media_info

Source group: `group-024116-29a2780f331b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/avi/samples.multimedia.cx_testsuite_iv31.avi.media_info`

- **Purpose**
  - Golden `media_info` fixture for a legacy AVI sample (`Intel Video 3` + PCM audio), used to assert demux/stream-discovery, timing, keyframe marking, and checksum stability in GStreamer integration tests.

- **Important symbols / configuration**
  - Root attributes: `duration="47416477000"` (~47.416s), `frame-detection="1"`, `skip-parsers="0"`, `seekable="true"`.
  - Video stream caps: `video/x-indeo`, `indeoversion=3`, `width=160`, `height=120`, `framerate=1000000/83333` (~12 fps).
  - Video timing pattern:
    - Per-frame duration mostly `83333000` ns.
    - Keyframes every 6 frames (`id` 0, 6, 12, ...).
    - Many delta frames have `pts=18446744073709551615` (sentinel/no PTS) while `dts` advances.
  - Audio stream caps: `audio/x-raw`, `format=U8`, `channels=1`, `rate=11025`.
  - Audio timing pattern:
    - Frame durations alternate mainly around `83356009` and `83265306` ns (rounding at 11025 Hz), final short frame `82811791`.
  - Integrity fields: per-frame `checksum=...` for both streams; tags include `video-codec="Intel Video 3"` and `audio-codec="Uncompressed 8-bit PCM audio"`.

- **Dependencies**
  - Consumed by GStreamer media-info/integration test logic that parses this XML schema.
  - Semantically depends on AVI demuxing + caps negotiation for Indeo3 video and raw PCM audio; checksum comparisons assume deterministic decode output.

- **Integration role**
  - Acts as a regression baseline for:
    - Stream caps discovery.
    - Segment/timebase correctness.
    - Keyframe detection cadence.
    - Timestamp behavior (including missing PTS cases).
    - Metadata/tag extraction.
    - Frame content stability via checksums.

- **Risks**
  - Sentinel timestamp values (`18446744073709551615`) can break code that assumes valid monotonic PTS.
  - Legacy codec coverage risk: environments lacking Indeo3 decode support may fail checksum-based expectations.
  - Audio/video rounding differences can create apparent drift if tests use strict per-frame arithmetic instead of segment duration tolerance.
  - Large fixture size is brittle to any decode-path change (even benign pixel/audio differences will trip checksums).

- **Study notes**
  - Treat this file as an oracle, not source logic.
  - When debugging failures, first classify mismatch type: caps, timestamps, keyframe flags, or checksums.
  - For timestamp issues, focus on handling of `GST_CLOCK_TIME_NONE`-like sentinel values and DTS-driven ordering for non-key video frames.

