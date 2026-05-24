# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/xdcam-pal-dv25.mxf.media_info

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/xdcam-pal-dv25.mxf.media_info`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/xdcam-pal-dv25.mxf.media_info/chunk-e2dcfd36d6bb-00001-of-00002_research.md` |
| 2 | 262144-492322 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/xdcam-pal-dv25.mxf.media_info/chunk-e2dcfd36d6bb-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e2dcfd36d6bb-00001-of-00002`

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

### Chunk 2: `chunk-e2dcfd36d6bb-00002-of-00002`

### CHUNK `chunk-e2dcfd36d6bb-00002-of-00002` (`xdcam-pal-dv25.mxf.media_info`, bytes 262144-492322)

**Purpose**
- This chunk is the tail of a GStreamer `media_info`/XML-like golden output for an MXF sample, capturing parsed MXF structural metadata plus per-stream segment/frame checksums used for regression validation.

**Important symbols/configuration seen in this chunk**
- Stream-level caps:
  - Audio stream `/002`: `audio/x-raw`, `S16LE`, `48000 Hz`, `1` channel.
  - Video stream `/006/video`: `video/x-dv`, `720x576`, `25/1`, `pixel-aspect-ratio=16/15`.
- Timing/frame model:
  - 89 frames (`id 0..88`) at `duration=40000000` ns each (25 fps, ~3.56 s).
  - Audio has `dts=18446744073709551615` and unknown offsets (`UINT64_MAX` sentinel style), while PTS increments regularly.
- MXF structure tags (escaped/serialized):
  - `preface`, `content-storage`, `material-package`, `source-package`, `timeline-track`, `sequence`, `source-clip`, `timecode-component`.
  - `operational-pattern` UL present.
  - `multiple-descriptor` with:
    - `cdci-picture-essence-descriptor` (linked to track `6`), PAL-like field parameters (`stored-height=288`, `frame-layout=1`, `aspect-ratio=4/3`, `field-dominance=1`, 8-bit, 4:2:0-like subsampling fields).
    - Four `aes3-audio-essence-descriptor` entries (linked to track IDs `2..5`, `48000/1`, `16-bit`, mono each, `avg-bps=96000`).
- Validation data:
  - Per-frame `checksum` entries for audio and video.
  - Container tags include `container-format=DV`, `audio-codec=Uncompressed 16-bit AES3 audio`, `bitrate=768000`.

**Dependencies**
- Depends on GStreamer MXF parsing/tagging behavior (demuxer/typefind/tag extraction).
- Encodes SMPTE MXF UL-driven semantics in serialized tag form; consumers/tests depend on stable field naming and formatting.

**Integration role**
- Acts as a deterministic fixture for `gst-integration-testsuites`: verifies decoded caps, timing, MXF metadata graph, and frame payload identity (checksums) against expected output.

**Risks / fragility**
- Extremely escaped and duplicated metadata blobs (`mxf-structure` appears repeatedly) are brittle to harmless formatter/parser changes.
- Sentinel max-uint DTS/offset values can be misinterpreted by tooling that assumes concrete timestamps/byte offsets.
- Apparent dual representation (`stored-height=288` descriptor vs `caps height=576`) can cause false mismatch if field/frame semantics are not understood.
- Track metadata indicates multiple audio descriptors/tracks; this chunk only shows one audio stream view, so partial analysis can miss mapping details.

**Study notes**
- Treat this as a **partial tail chunk**; correlate with chunk 1 for full stream inventory and earlier tags.
- Build a UL reference map (operational pattern, data definitions, essence containers) to avoid repeated manual decoding.
- For future fixture maintenance, prioritize semantic assertions (caps/timing/track linkage) over exact serialized escaping when possible.
