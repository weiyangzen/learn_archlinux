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
