## CHUNK Notes: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/xdcam-pal-dv25.mxf.media_info` (bytes `0-262144`)

### Purpose
- This is a golden-reference `media_info` snapshot for a GStreamer MXF integration test asset (`xdcam-pal-dv25.mxf`).
- It captures expected demux/parse results (stream caps, timing, per-frame checksums, MXF metadata) for regression testing.

### Important symbols/configuration observed
- Root file attrs:
  - `duration="3560000000"` (3.56s total)
  - `frame-detection="1"`, `skip-parsers="0"`, `seekable="true"`
  - URI points to MXF test media under `media/defaults/mxf/`.
- Container caps: `application/mxf`.
- Audio stream entries (seen: `/005`, `/004`, `/003`):
  - Caps: `audio/x-raw`, `S16LE`, `48000 Hz`, `channels=1`, `interleaved`.
  - Frame timing: `duration=40000000` ns per frame, ids `0..88` (89 frames => 3.56s at 25 fps cadence).
  - `dts`, `offset`, `offset-end` often set to `18446744073709551615` (sentinel/unknown value).
  - Per-frame `checksum` values provide deterministic validation points.
- Tags include large escaped `mxf-structure` blob:
  - Preface/content-storage/material-package/source-package topology.
  - `edit-rate=25/1`, timecode component (`drop-frame=false`), PAL-aligned video descriptor values (`720x288` field-based, `4/3`, line map 23/335).
  - Multiple AES3 audio essence descriptors (`audio-sampling-rate=48000/1`, `quantization-bits=16`, `channel-count=1`).
  - Operational pattern and essence container ULs are explicitly recorded.

### Dependencies
- Consumed by GStreamer integration test tooling that reads this XML-like media info format and compares runtime extraction against these expected values.
- Depends on stable MXF demuxing/parsing behavior and consistent checksum generation.

### Integration role
- Acts as a baseline oracle for MXF/XDCAM PAL DV25 behavior across parser, demux, timestamping, and metadata mapping paths.
- Verifies both high-level negotiated caps and low-level frame-by-frame payload identity.

### Risks / fragility
- Extremely verbose escaped metadata is brittle to formatting/escaping differences.
- Unknown/sentinel DTS/offset semantics may be misinterpreted if parser behavior changes.
- Repeated large tag payload per stream can hide real diffs in noise.
- This is chunk `1/2`; full stream inventory and closing structure are not visible here.

### Study notes
- Compare stream checksum sequences: `/005` and `/004` appear identical in this chunk; `/003` differs, suggesting distinct channel content mapping.
- Confirm in chunk 2 whether additional audio/video streams are listed and how `linked-track-id` maps to stream IDs.
- If modifying MXF handling, prioritize checks around:
  - 25 fps timing normalization,
  - AES3 descriptor translation to `audio/x-raw`,
  - preservation of UL/timecode metadata fields.
