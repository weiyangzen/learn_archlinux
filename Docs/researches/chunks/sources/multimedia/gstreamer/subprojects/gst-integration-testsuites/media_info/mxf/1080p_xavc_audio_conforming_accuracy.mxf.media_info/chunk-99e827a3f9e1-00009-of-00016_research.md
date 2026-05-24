## CHUNK Notes — `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/1080p_xavc_audio_conforming_accuracy.mxf.media_info`

- **Purpose (from this chunk):** Frame-level reference data for an MXF/XAVC asset used in integration/conformance checks, plus embedded container metadata (`<tags>` block) for validation of parsed MXF structure and codec descriptors.
- **Important symbols/configuration observed:**
  - Repeated `<frame ...>` entries with attributes: `id`, `duration`, `pts`, `running-time`, `checksum`, `is-keyframe`, `dts`, `offset`, `offset-end`.
  - `duration` alternates `16683333` / `16683334` ns, indicating ~`60000/1001` cadence (59.94 fps style timing).
  - `is-keyframe="true"` on all visible frames, consistent with all-intra style content expectations.
  - `dts`, `offset`, `offset-end` are `18446744073709551615` (uint64 max sentinel), implying “unknown/unset” in this dump format.
  - At chunk end, `<tag content="...">` includes `audio-codec="Uncompressed 24-bit AES3 audio"`, `bitrate=(uint)1152000`, and deeply escaped `mxf-structure` fields (preface/identification/material-package/timeline-track, Adobe Premiere Pro provenance, timestamps).
- **Dependencies:** This fixture depends on GStreamer media-info/discoverer-style serialization and MXF parser behavior; downstream tests likely compare these exact serialized values.
- **Integration role:** Acts as a golden oracle for regression detection in timestamp progression, keyframe flags, checksum sequence, and MXF metadata extraction.
- **Risks/gotchas:**
  - Extremely brittle to serialization changes (escaping, field ordering, 1 ns rounding differences).
  - Sentinel max-uint values can be misread as real offsets/timestamps if tooling is naive.
  - Large escaped `mxf-structure` blob is hard to diff/review and prone to accidental fixture churn.
- **Study notes:**
  - For timing checks, verify `pts` delta matches `duration` alternation exactly.
  - For content checks, inspect cadence of `checksum` values (`9c1d...` dominant with periodic `5be2...`) as part of expected frame pattern.
  - Unescape the tag payload before semantic inspection of MXF package/track fields.
