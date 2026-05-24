# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mpegps/sample_mpeg_program_stream_scr.mpg.media_info

Source group: `group-024126-ec0e5bf349a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mpegps/sample_mpeg_program_stream_scr.mpg.media_info`

- **Purpose**: Golden media-metadata fixture for an MPEG Program Stream (`.mpg`) sample used by GStreamer integration tests. It captures expected demux/parsing results at container, stream, segment, frame, and tag levels.

- **Important symbols/configuration**:
  - Top-level `<file>`: `duration="6120000000"`, `frame-detection="1"`, `skip-parsers="0"`, `seekable="true"`, URI points to `../../media/defaults/mpegps/sample_mpeg_program_stream_scr.mpg`.
  - Container caps: `video/mpeg, systemstream=true, mpegversion=2` (program stream context).
  - Video stream `/e0`: MPEG-2, `1280x720`, `60000/1001` fps, `progressive`, `profile=main`, `level=high`, `parsed=true`.
  - Audio streams `/c0` and `/c1`: both MPEG-1 Layer II (MP2), `48000 Hz`, stereo, `parsed=true`, with tags indicating `nominal-bitrate=384000`.
  - Per-frame records include `id`, `is-keyframe`, `offset`, `pts`, `dts`, `running-time`, `checksum` (used as deterministic validation anchors).
  - Segment blocks define timing base/rate and start position for each stream.

- **Observed timing/pattern details**:
  - Video frame duration is `16683333` ns (~59.94 fps).
  - Video has frequent PTS/DTS reordering (expected for coded frame reordering/B-frames).
  - Video keyframes appear periodically (e.g., ids `0, 15, 30, ...`), indicating a regular GOP cadence.
  - Audio frame duration is `24000000` ns (consistent with MP2 1152-sample frames at 48 kHz).

- **Dependencies**:
  - Depends on the referenced binary media sample existing at the relative URI.
  - Depends on GStreamer media-info generation/consumption semantics (caps parsing, segment timing, frame checksum comparison).
  - Depends on stable parser output formatting; this is effectively a snapshot contract.

- **Integration role**:
  - Acts as an oracle file for regression tests: if demux, parser, timestamp handling, or frame extraction changes, diffs in caps/timestamps/checksums should surface immediately.
  - Especially relevant for SCR/timestamp behavior in MPEG-PS scenarios (as implied by filename).

- **Risks**:
  - Very brittle to legitimate parser/runtime behavior changes (timestamp normalization, frame ordering presentation, checksum algorithm differences).
  - Large static frame dump is costly to review and maintain.
  - Apparent duration/timeline tension between top-level duration and some listed running-time extents can create false-positive churn if tooling interpretation changes.

- **Study notes**:
  - Treat this file as expected-output data, not source logic.
  - For regressions, diff in this order: stream caps/tags → segment timing → first divergence in frame `pts/dts/running-time/checksum`.
  - If only checksums differ but timing/caps match, focus on decode/bitstream-path differences; if timing diverges early, focus on demux/parser timestamp handling.

