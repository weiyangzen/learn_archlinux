# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/webm/opus_vp9-alpha.webm.media_info

Source group: `group-024133-279701eb2ad9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/webm/opus_vp9-alpha.webm.media_info`

- **Purpose**: Golden `media_info` snapshot for a short WebM asset containing VP9 video with alpha plus Opus audio; used to validate container/stream discovery output.
- **Important symbols/configuration**:
  - File-level: `duration="2333000000"` (2.333s), `frame-detection="0"`, `skip-parsers="0"`, `seekable="true"`.
  - Video caps: `video/x-vp9` with `codec-alpha=true`, `1920x1080`, `60/1`, `alignment=super-frame`, `profile=0`, `level=4.1`.
  - Audio caps: `audio/x-opus`, `rate=48000`, `channels=2`, Opus `streamheader` blobs present.
  - Tags capture codec names, track IDs (`1` video, `2` audio), language `en`, container `Matroska`.
- **Dependencies**: Relies on stable WebM/Matroska demux + VP9/Opus caps reporting in GStreamer media-info tooling.
- **Integration role**: Baseline for regression checks around VP9 alpha signaling (`codec-alpha`) and Opus metadata propagation.
- **Risks**: High sensitivity to caps/tag formatting changes across plugin versions; no frame list (because `frame-detection=0`) means this file won’t catch per-frame timing/checksum regressions.
- **Study notes**: This is the key alpha-coverage fixture in the set; compare against non-alpha VP9 snapshots to isolate alpha-related capability handling.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/webm/vorbis_vp8.0.webm.media_info`

- **Purpose**: Full-detail WebM snapshot (VP8 + Vorbis) with frame analysis enabled; acts as a deep regression oracle for timing/checksum behavior.
- **Important symbols/configuration**:
  - File-level: `duration="10000000000"` (10s), `frame-detection="1"`, `skip-parsers="0"`, `seekable="true"`.
  - Video caps: `video/x-vp8`, `320x240`, `framerate=0/1` (container does not provide a fixed fps).
  - Audio caps: `audio/x-vorbis`, mono `44100 Hz`, large Vorbis `streamheader` triplet.
  - Extensive `<frame>` entries include `pts`, `running-time`, keyframe flags, and per-frame `checksum`.
  - Repeated sentinel values `18446744073709551615` appear for unknown/unset fields (`dts`, offsets, some durations).
  - Tags include Vorbis encoder string, nominal bitrate `80000`, description/title metadata.
- **Dependencies**: Depends on deterministic frame extraction/checksum generation path in GStreamer media-info + stable demux/parser behavior.
- **Integration role**: Strong regression target for frame timeline continuity, keyframe placement, and content checksums in both streams.
- **Risks**: Very brittle to any parser/timestamp policy changes; huge snapshot is costly to review/update and can create noisy diffs.
- **Study notes**: Use this as the “high-observability” counterpart to `.1`; differences should mostly come from frame-detection mode, not stream-level caps/tags.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/webm/vorbis_vp8.1.webm.media_info`

- **Purpose**: Companion snapshot for the same VP8+Vorbis style asset with frame analysis disabled; validates stream/container metadata only.
- **Important symbols/configuration**:
  - File-level: `duration="10000000000"`, `frame-detection="0"`, `skip-parsers="0"`, `seekable="true"`.
  - Same core caps family as `.0`: VP8 video (`320x240`, `framerate=0/1`) and Vorbis mono `44100 Hz` with full streamheaders.
  - No `<frame>` entries and empty `<segments>` blocks.
  - Tags mirror codec/bitrate/encoder metadata; top-level datetime differs (`2013-09-03T16:21:13Z` vs `.0`’s `16:21:10Z`).
- **Dependencies**: Same demux/typefind/tag extraction stack as `.0`, but without frame-detection pass.
- **Integration role**: Lightweight baseline for metadata correctness when frame-level probing is intentionally off.
- **Risks**: Cannot detect frame timing/checksum regressions; may mask issues only visible with `frame-detection=1`.
- **Study notes**: Best used with `.0` as an A/B pair to verify that enabling frame detection adds frame data without changing core caps/tags unexpectedly.

