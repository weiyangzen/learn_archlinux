# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/matroska/numerated_frames_blue.mkv.media_info.skipped

Source group: `group-024121-ee7dcded8317`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/matroska/numerated_frames_blue.mkv.media_info.skipped`

**Purpose**
- Serialized media-info fixture for a Matroska file carrying H.264 (`video/x-h264`) used to validate frame/timestamp extraction behavior.
- `.skipped` in filename indicates this fixture is likely excluded from normal assertions in this suite variant.

**Important symbols / configuration**
- File-level: `duration=2500000000` ns (2.5s), `frame-detection=1`, `skip-parsers=0`, `seekable=true`.
- Stream caps: H.264 High Profile Level 2, `stream-format=avc`, `alignment=au`, `320x240`, `30/1`, progressive, `parsed=true`.
- Segment starts at `start=66000000` (non-zero timeline start), duration matches 75 frames at ~33.333 ms.
- Frames: IDs `0..74`; first frame keyframe, others non-key.
- Timestamps: `running-time` increases monotonically, but `pts` is intentionally reordered/non-monotonic (B-frame-style presentation order).
- `dts` and many `offset-end` values use `18446744073709551615` (sentinel “unknown/none”).

**Dependencies**
- Depends on Matroska demux + H.264 caps/parsing behavior in GStreamer media-info tooling.
- Checks checksum stability per frame (`checksum=...`) and metadata tag propagation (`encoder=x264`, `video-codec=H264`).

**Integration role**
- Regression fixture for handling reordered PTS, non-zero segment start, and parsed AVC stream metadata.
- Useful for validating that media-info reports stable frame checksums/timing despite decode/presentation reordering.

**Risks**
- Reordered PTS can break naive monotonic-timestamp checks.
- Sentinel max-uint fields may be misread as valid offsets/times by downstream consumers.
- Being marked `.skipped` may hide regressions if no active equivalent test exists.

**Study notes**
- Compare `pts` vs `running-time` to understand reorder semantics.
- Validate expected 75-frame count from `2.5s * 30fps`.
- Confirm tooling interpretation of unknown `dts/offset-end` sentinel values.

---

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/matroska/raw_video.mkv.media_info`

**Purpose**
- Media-info fixture for Matroska containing uncompressed raw video (`video/x-raw`, I420) used as a baseline for straightforward frame extraction.

**Important symbols / configuration**
- File-level: `duration=3333333333` ns (~3.333s), `frame-detection=1`, `skip-parsers=0`, `seekable=true`.
- Stream caps: `video/x-raw`, `format=I420`, `320x240`, progressive, `bt601`, `framerate=30/1`.
- Segment starts at `0`; frames IDs `0..99` (100 frames).
- All frames marked `is-keyframe=true` (expected for intra/raw representation).
- `pts` and `running-time` progress in ~33.333 ms steps, monotonic.
- `offset`/`offset-end` and `dts` are sentinel max-uint values throughout (no meaningful byte/DTS mapping exposed).

**Dependencies**
- Depends primarily on Matroska container parsing and raw-video caps interpretation.
- Uses per-frame checksums for deterministic content validation.
- Tag metadata declares codec string as uncompressed planar YUV 4:2:0.

**Integration role**
- “Clean” reference fixture to verify timing, frame count, and checksum handling without inter-frame compression complexity.
- Contrasts with compressed/reordered fixtures (like H.264 cases) for differential regression detection.

**Risks**
- Sentinel offsets/DTS can cause false assumptions in tools expecting real byte positions.
- Large checksum tables are brittle if source media is regenerated/transcoded.
- Quoted/escaped codec tag strings may cause parser normalization edge cases.

**Study notes**
- Treat this as control data: monotonic timing, all-keyframes, exact `100 = 30fps * 3.333...s`.
- Useful baseline when debugging failures in compressed-stream fixtures.

