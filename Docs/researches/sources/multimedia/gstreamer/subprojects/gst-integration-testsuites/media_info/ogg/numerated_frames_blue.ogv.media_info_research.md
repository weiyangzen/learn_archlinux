# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/ogg/numerated_frames_blue.ogv.media_info

Source group: `group-024130-d225668a297e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/ogg/numerated_frames_blue.ogv.media_info`

- **Purpose**: Golden media-info fixture for a Theora-in-Ogg video sample (`numerated_frames_blue.ogv`) used to validate container/stream discovery output.
- **Important symbols/config**
  - File-level: `duration=2500000000` (2.5s), `frame-detection=0`, `skip-parsers=0`, `seekable=true`.
  - One stream: `type=video`, caps `video/x-theora`, `320x240`, `framerate=30/1`, `pixel-aspect-ratio=1/1`.
  - Includes Theora `streamheader` blobs and stream/file taglists with encoder metadata (`libtheora 1.1 20090822`).
- **Dependencies**
  - Ogg container handling + Theora caps/tag parsing in GStreamer stack.
- **Integration role**
  - Baseline for tests that assert static stream caps/tags without per-frame extraction (`frame-detection=0`).
- **Risks**
  - Fragile against encoder/tag string drift or caps formatting changes.
  - Large embedded `streamheader` payloads make diffs noisy and hard to review.
- **Study notes**
  - Good “minimal video-only Ogg” reference fixture for non-frame-accurate checks.

---

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/ogg/opus.1.ogg.media_info`

- **Purpose**: Golden media-info fixture for an Opus-in-Ogg audio sample.
- **Important symbols/config**
  - File-level: `duration=21333333333` (~21.333s), `frame-detection=0`, `seekable=true`.
  - One stream: `type=audio`, caps `audio/x-opus`, `rate=48000`, `channels=1`, mapping family `0`.
  - `streamheader` includes OpusHead/OpusTags; tags include `description="audiotest wave"` and encoder string (`GStreamer Opusenc`).
- **Dependencies**
  - Ogg demux + Opus caps/tag extraction path.
- **Integration role**
  - Validates mono Opus metadata extraction and tag propagation at stream and container level.
- **Risks**
  - Tag escaping/format variations can break exact-string assertions.
  - Duration rounding differences across parser versions may cause regressions.
- **Study notes**
  - Useful contrast case against Vorbis fixtures: same container, different codec/tag conventions.

---

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/ogg/vorbis_theora.0.ogg.media_info`

- **Purpose**: High-detail golden fixture for multiplexed Ogg (`Theora video + Vorbis audio`) with **frame detection enabled**.
- **Important symbols/config**
  - File-level: `duration=10000000000` (10s), `frame-detection=1`, `skip-parsers=0`, `seekable=true`.
  - Stream 1: Theora video (`320x240`, `30/1`) with segment info and long per-frame list (IDs, keyframe flags, PTS/running-time, checksums).
  - Stream 2: Vorbis audio (`44100 Hz`, mono, nominal bitrate 80000) with its own frame list and checksums.
  - Uses sentinel values `18446744073709551615` for unknown timestamps/durations in early frames (effectively `GST_CLOCK_TIME_NONE`-style).
  - File/stream tags include codec + encoder metadata (`libtheora`, `libVorbis`).
- **Dependencies**
  - Ogg demux + Theora/Vorbis parsing + frame-level analysis/checksum path in integration tooling.
- **Integration role**
  - Regression anchor for deep validation: stream discovery, timestamp progression, keyframe cadence, and decoded-frame checksum stability.
- **Risks**
  - Extremely brittle across decoder, colorspace, checksum algorithm, or timestamp-handling changes.
  - Very large fixture increases maintenance and diff complexity.
- **Study notes**
  - Key comparison target for `.1` variant: same media family but `.0` exercises frame-analysis pipeline.

---

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/ogg/vorbis_theora.1.ogg.media_info`

- **Purpose**: Companion fixture for multiplexed Vorbis+Theora where **frame detection is disabled**.
- **Important symbols/config**
  - File-level: `duration=10000000000`, `frame-detection=0`, `seekable=true`.
  - Same two-stream structure and core caps as `.0`: Theora video (`320x240@30`) + Vorbis audio (`44.1kHz`, mono, nominal 80 kbps).
  - Includes streamheaders and taglists, but no `<frame>` dump.
- **Dependencies**
  - Same codec/container parsing stack as `.0`, without frame checksum path.
- **Integration role**
  - Baseline for metadata/caps validation without frame-level sensitivity; likely used to isolate parser/demux behavior from decode/checksum behavior.
- **Risks**
  - Still sensitive to tag/caps string representation changes.
  - Potential confusion if tests accidentally assume parity with `.0` frame-level assertions.
- **Study notes**
  - Treat `.0` and `.1` as paired fixtures to test “with vs without frame-detection” behavior on equivalent content class.

