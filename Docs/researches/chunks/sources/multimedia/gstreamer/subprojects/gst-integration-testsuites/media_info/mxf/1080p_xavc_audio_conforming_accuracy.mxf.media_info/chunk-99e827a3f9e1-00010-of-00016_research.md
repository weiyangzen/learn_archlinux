## CHUNK Notes — `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/1080p_xavc_audio_conforming_accuracy.mxf.media_info` (chunk `00010/00016`)

### Purpose
This chunk is a golden media-info dump used by GStreamer integration tests for an MXF sample (`1080p_xavc_audio_conforming_accuracy`). It captures both MXF structural metadata and per-frame stream timing/checksum data, likely for regression checks on demux/timestamp/audio conformance.

### Important symbols / configuration observed
- **Timeline/edit-rate core**
  - `edit-rate=(fraction)60000/1001` (59.94 timebase)
  - `duration=(gint64)3012`
  - `origin=0`
  - Timecode component: `start-timecode=0`, `rounded-timecode-base=60`, `drop-frame=true`
- **MXF package structure**
  - Repeated `timeline-track` + `sequence` + `source-clip` blocks
  - Track IDs include `2..6` in this region
  - `source-package` UID links are present; some source-clip references use all-zero package UL + `source-track-id=0` (placeholder/null reference style)
- **Descriptor configuration**
  - `multiple-descriptor` with sub-descriptors:
    - `cdci-picture-essence-descriptor`:
      - `stored 1920x1088`, `sampled/display 1920x1080`, `aspect-ratio 16/9`
      - `component-depth=10`, `horizontal-subsampling=2`, `vertical-subsampling=1` (4:2:2)
      - `black-ref-level=64`, `white-ref-level=940`
    - Multiple `aes3-audio-essence-descriptor` entries:
      - `sample-rate=48000/1`, `audio-sampling-rate=48000/1`
      - `channel-count=1`, `quantization-bits=24`, `block-align=3`, `avg-bps=144000`
      - linked to track IDs `3..6`
- **Operational/container labels**
  - `operational-pattern=06.0e.2b.34...01.09.00`
  - `essence-containers` list includes audio/video container ULs.
- **Stream payload section (audio stream `/003`)**
  - Caps: `audio/x-raw, format=S24LE, interleaved, rate=48000, channels=1`
  - Frame list shows long run of frames with:
    - alternating durations `16683333` / `16683334` ns
    - monotonic PTS increments at 59.94 cadence
    - per-frame `checksum=...` values (test oracle data)
    - `dts`, `offset`, `offset-end` often set to `18446744073709551615` (sentinel/unknown)

### Dependencies and integration role
- Depends on MXF parsing and descriptor interpretation in GStreamer/GstValidate media-info tooling.
- Serves as a **reference artifact** for integration tests that compare parsed metadata, timing cadence, and frame checksums against expected output.
- Bridges container-level MXF semantics (tracks, descriptors, ULs) with decoded/raw stream-level expectations (caps, per-frame timing, checksums).

### Risks / pitfalls
- Heavy escaped/serialized structure (`\\\\`, XML-embedded structures) is hard to diff and brittle to formatting/tool-output changes.
- UL/data-definition values are opaque without SMPTE mapping; easy to misinterpret.
- Sentinel `UINT64_MAX` fields (`dts/offset`) may be mistaken for real values.
- Partial chunk only: cannot confirm final frame count, stream termination, or whether this stream is one of several audio tracks in full file.

### Study notes
- Verify consistency between `duration=3012`, edit-rate `60000/1001`, and frame timestamp cadence.
- Confirm why some source clips point to zeroed source-package ULs (intentional null refs vs. parser artifact).
- Map key ULs (operational pattern, essence container, picture coding) to SMPTE labels for clearer future diagnostics.

