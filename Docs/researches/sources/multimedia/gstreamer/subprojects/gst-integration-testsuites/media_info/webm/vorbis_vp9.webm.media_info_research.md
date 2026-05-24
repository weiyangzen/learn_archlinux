# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/webm/vorbis_vp9.webm.media_info

Source group: `group-024134-0550c15cb4f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/webm/vorbis_vp9.webm.media_info](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/webm/vorbis_vp9.webm.media_info)

- **Purpose**: Golden `media_info` snapshot for a 5s WebM sample containing VP9 video + Vorbis audio, used to validate demux/parse/metadata/frame reporting stability in integration tests.
- **Important symbols/config**:
  - Top-level: `duration=5000000000`, `frame-detection=1`, `skip-parsers=0`, `seekable=true`.
  - Video stream caps: `video/x-vp9`, `320x240`, `30/1`, `profile=0`, `level=2`, `alignment=super-frame`, `parsed=true`, `codec-alpha=false`.
  - Video frames: explicit per-frame records with `id`, `pts`, `running-time`, `duration=33333333`, `checksum`; keyframes at least at `id=0` and `id=128`.
  - Audio stream caps: `audio/x-vorbis`, `channels=1`, `rate=44100`, large `streamheader` blob.
  - Audio frames: many packet records with per-frame `duration/pts/checksum`; several fields use sentinel `18446744073709551615` (unknown/unset).
  - Tags include container (`Matroska`), codec labels, bitrate/nominal bitrate, encoder string, language, datetime.
- **Dependencies**:
  - WebM/Matroska container handling plus VP9 and Vorbis capability in the GStreamer stack.
  - Parser behavior matters (`skip-parsers=0`) because caps/frames/checksums reflect parsed output.
- **Integration role**:
  - Acts as a regression oracle for stream caps, timestamps, keyframe placement, and frame checksums.
  - Verifies both track-level tags and merged file-level tags.
- **Risks**:
  - Highly brittle to benign pipeline/parser/version changes (timing rounding, checksum drift, tag formatting).
  - Sentinel max-`uint64` timestamp fields can cause false diffs if handling changes.
  - Relative `uri` path assumptions can break in nonstandard test layouts.
- **Study notes**:
  - Treat this file as expected-output contract, not source-of-truth media semantics.
  - Useful invariants to watch: 5s duration, VP9 30fps cadence, dual-stream presence, consistent codec/tag metadata.

## FILE: [sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/webm/vp8-alpha.webm.media_info](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/webm/vp8-alpha.webm.media_info)

- **Purpose**: Minimal `media_info` golden file for a VP8 WebM asset with alpha channel signaling.
- **Important symbols/config**:
  - Top-level: `duration=2033000000`, `frame-detection=0`, `skip-parsers=0`, `seekable=true`.
  - Video caps: `video/x-vp8`, `codec-alpha=true`, `1920x1080`, `pixel-aspect-ratio=1/1`, `framerate=30/1`.
  - No frame list and empty `<segments>` due `frame-detection=0`.
  - Tags: track and file-level `container-format=Matroska`, `video-codec="VP8 video"`, `language-code=en`.
- **Dependencies**:
  - WebM/Matroska + VP8 caps extraction, including alpha capability propagation.
- **Integration role**:
  - Focused metadata/caps regression check ensuring alpha flag survives discovery.
  - Complements frame-heavy fixtures by validating a metadata-only path.
- **Risks**:
  - No frame/segment/checksum coverage, so decode/timestamp regressions can pass unnoticed.
  - If alpha signaling conventions change, this fixture may fail even when playback is acceptable.
- **Study notes**:
  - Key assertion is `codec-alpha=true`; this is the highest-value field in this fixture.
  - Use alongside frame-detected fixtures for broader confidence.

