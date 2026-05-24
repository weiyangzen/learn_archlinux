# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/defaults/online-streams-infos/http/vorbis_theora.1.ogg.stream_info

Source group: `group-024119-51a0a93798b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `mp3_h264.1.mp4.stream_info`
- **Purpose**: Golden metadata fixture for an HTTP-served MP4 containing H.264 video + MP3 audio (`uri=http://127.0.0.1:8079/defaults/mp4/mp3_h264.1.mp4`), used to validate media discovery/introspection output.
- **Important symbols/config**:
  - File-level: `duration=10031000000`, `seekable=true`, `frame-detection=0`, `skip-parsers=0`.
  - Container caps: `video/quicktime`.
  - Video caps: `video/x-h264` (`stream-format=avc`, `alignment=au`, `profile=high`, `level=2`, `320x240`, `30/1`, parsed=true).
  - Audio caps: `audio/mpeg` (`mpegversion=1`, `layer=3`, `rate=44100`, `channels=1`).
  - Tags include per-stream and aggregate codec/bitrate/language/container metadata.
- **Dependencies**: Requires HTTP test media server at `127.0.0.1:8079`; relies on GStreamer typefind/demux/parser behavior for QuickTime/MP4 + H.264 + MP3 caps/tag extraction.
- **Integration role**: Baseline for mixed-codec MP4-over-HTTP expectations (caps + tags + seekability).
- **Risks**:
  - Tag values/bitrate can drift across plugin/library changes.
  - Escaped tag strings and exact caps ordering can cause brittle comparisons.
- **Study notes**: Good reference case for “compressed video + compressed audio” in MP4 with explicit `codec_data`.

### `raw_h264.1.mp4.stream_info`
- **Purpose**: Golden fixture for HTTP MP4 with H.264 video + raw PCM audio.
- **Important symbols/config**:
  - File-level: `duration=10000000000`, `seekable=true`.
  - Container caps: `video/quicktime`.
  - Video caps: H.264 AVC, `320x240`, `30/1`, `parsed=true`.
  - Audio caps: `audio/x-raw`, `S16LE`, `interleaved`, `44100`, `1ch`.
  - Audio tag identifies `"Raw 16-bit PCM audio"` and high bitrate (`704524`).
- **Dependencies**: HTTP fixture server plus MP4 demux and raw-audio caps reporting.
- **Integration role**: Contrasts encoded vs raw audio handling inside MP4; validates raw audio stream typing/tags.
- **Risks**:
  - Raw audio tag naming can vary by plugin/version.
  - Minor duration/bitrate normalization differences may break strict tests.
- **Study notes**: Useful A/B with previous file to isolate audio-path differences while video stays H.264.

### `raw_video.mkv.stream_info`
- **Purpose**: Golden fixture for HTTP Matroska containing only raw video.
- **Important symbols/config**:
  - File-level: `duration=3333333333`, `seekable=true`.
  - Container caps: `video/x-matroska`.
  - Single stream caps: `video/x-raw`, `I420`, `320x240`, `30/1`, `bt601`, progressive.
  - Tags identify uncompressed planar YUV 4:2:0.
- **Dependencies**: HTTP fixture server and Matroska demux/raw video caps mapping.
- **Integration role**: Validates single-stream, raw-video-only Matroska introspection.
- **Risks**:
  - Raw colorimetry/pixel-format strings may differ across versions.
  - Track ID format (`/001:...`) may be parser-specific.
- **Study notes**: Minimal case to test container + raw video interpretation without audio interactions.

### `raw_video.mov.stream_info`
- **Purpose**: Golden fixture for HTTP QuickTime/MOV containing only raw packed video.
- **Important symbols/config**:
  - File-level: `duration=3333000000`, `seekable=true`.
  - Container caps: `video/quicktime`.
  - Single stream caps: `video/x-raw`, `UYVY`, `320x240`, `30/1`, `bt601`.
  - Very high bitrate tag (`36867725`) consistent with uncompressed 4:2:2.
- **Dependencies**: HTTP fixture server and QuickTime demux/raw video format mapping.
- **Integration role**: MOV-side counterpart to raw Matroska fixture; checks raw format reporting (`UYVY` vs `I420`).
- **Risks**:
  - Raw-video bitrate/tag values may vary with muxer metadata generation.
- **Study notes**: Useful for container-dependent raw video representation differences.

### `vorbis_theora.1.ogg.stream_info`
- **Purpose**: Golden fixture for HTTP Ogg with Theora video + Vorbis audio.
- **Important symbols/config**:
  - File-level: `duration=9984580498`, `seekable=true`.
  - Container caps: `video/ogg`.
  - Video caps: `video/x-theora`, `320x240`, `30/1`, includes large `streamheader`.
  - Audio caps: `audio/x-vorbis`, `44100`, mono, includes large `streamheader`.
  - Tags include encoder strings (`libtheora`, `libVorbis`) and nominal audio bitrate (`80000`).
- **Dependencies**: HTTP fixture server; Ogg demux + Theora/Vorbis caps/tag extraction.
- **Integration role**: Non-ISO container baseline with codec headers embedded in caps.
- **Risks**:
  - Extremely long `streamheader` blobs are fragile under exact-text diffs.
  - Encoder/version tags may differ with regenerated assets/toolchain updates.
- **Study notes**: Key case for validating handling of codec-private data carried in caps.

### `vorbis_vp8.1.webm.stream_info`
- **Purpose**: Golden fixture for HTTP WebM (Matroska profile) with VP8 video + Vorbis audio.
- **Important symbols/config**:
  - File-level: `duration=10000000000`, `seekable=true`.
  - Container caps: `video/webm`.
  - Video caps: `video/x-vp8`, `320x240`, `framerate=0/1` (not explicitly resolved).
  - Audio caps: `audio/x-vorbis`, mono `44100`, large `streamheader`, track/title tags.
  - File tags report `container-format=Matroska` plus VP8/Vorbis codec tags.
- **Dependencies**: HTTP fixture server; WebM/Matroska demux and VP8/Vorbis metadata mapping.
- **Integration role**: WebM-specific baseline, especially for VP8 framerate ambiguity and Vorbis headers.
- **Risks**:
  - `framerate=0/1` can be misinterpreted by downstream logic expecting fixed FPS.
  - Matroska/WebM naming differences in tags may cause expectation mismatches.
- **Study notes**: Good fixture for testing “valid stream with unknown/unspecified framerate” behavior.

