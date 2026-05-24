### CHUNK `chunk-99e827a3f9e1-00016-of-00016` (final part of `1080p_xavc_audio_conforming_accuracy.mxf.media_info`)

**Purpose**
- Captures the tail of a serialized `media_info`/tag dump for an MXF test asset, mainly the full `mxf-structure` (preface, packages, tracks, descriptors, and essence container metadata).
- Acts as golden-reference metadata for integration/regression checks (parsing, MXF structure interpretation, and codec/track reporting).

**Important symbols/configuration observed**
- Repeated MXF structural objects: `preface`, `material-package`, `source-package`, `timeline-track`, `sequence`, `source-clip`, `timecode-component`, `multiple-descriptor`, `essence-container-data`.
- Timing core:
  - `edit-rate=(fraction)60000/1001`
  - `duration=(gint64)3012`
  - Timecode `drop-frame=true`, `rounded-timecode-base=60`, `start-timecode=0`
- Video descriptor (`cdci-picture-essence-descriptor`):
  - `1920x1080` sampled/displayed, stored height `1088`
  - `10-bit`, `4:2:2` (`horizontal-subsampling=2`, `vertical-subsampling=1`)
  - `aspect-ratio=16/9`
  - `picture-essence-coding` UL consistent with XAVC/H.264-in-MXF labeling
- Audio descriptors (`aes3-audio-essence-descriptor`) for linked tracks `3/4/5/6`:
  - `48000 Hz`, `24-bit`, `channel-count=1` each (multi-mono layout)
  - `block-align=3`, `avg-bps=144000`, `locked=true`
- Container-level IDs:
  - `operational-pattern` UL present
  - `essence-containers` list includes video/audio container ULs
  - `index-sid=1`, `body-sid=2`
- Provenance in identification:
  - `company-name="Adobe Inc."`, `product-name="Premiere Pro"`, `version-string=14.0.3`

**Dependencies**
- Depends on MXF UL semantics and GStreamer-style typed serialization (`(gint64)`, `(fraction)`, `(buffer)`, etc.).
- Heavily tied to tooling that emits/consumes escaped tag blobs (XML entity escaping plus backslash escaping).

**Integration role**
- Provides expected structural truth for the `gst-integration-testsuites` MXF media-info corpus.
- Validates that demux/discovery metadata stays stable for 1080p XAVC + AES3 multi-track audio assets, including UMID/track linking and descriptor mapping.

**Risks / fragility**
- Extremely escaped and duplicated payload sections increase brittleness for string-based comparisons.
- Repetition of large `mxf-structure` blocks in both stream tags and top-level tags can cause noisy diffs.
- Potential interpretation ambiguity in bitrate/tag summaries versus per-track mono descriptor data.
- Any change in serializer formatting (escaping/order) can fail tests even if semantics are unchanged.

**Study notes**
- If building robust checks, prefer semantic normalization:
  - parse ULs, track linkages, durations, rates, descriptor fields
  - avoid raw blob equality on escaped text
- Key conformance anchors from this chunk: `60000/1001`, `3012`, drop-frame timecode, `1920x1080` display, 10-bit 4:2:2 video, multiple mono AES3 descriptors linked to tracks 3-6.
