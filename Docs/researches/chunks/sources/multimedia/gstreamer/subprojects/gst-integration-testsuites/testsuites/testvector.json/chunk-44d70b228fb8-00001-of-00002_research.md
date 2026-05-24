## CHUNK Notes — `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/testvector.json` (bytes 0–262144)

### Purpose
This chunk is the first part of a large JSON array that catalogs MPEG-DASH test vectors. Each object describes one stream/MPD scenario (URL + metadata) used to drive integration/compliance-style playback tests.

### Important symbols/configuration
- Core identity/selection fields:
  - `A__ID`, `active`, `feature`, `featureGroup`, `testcase`, `testvector_description`
- Stream location and playback links:
  - `url` (actual MPD), `play` (reference-player URL with embedded MPD)
- DASH behavior knobs:
  - `mpd_type` (`static`/`dynamic`)
  - `min_update_period`, `time_shift_buffer_depth`
  - `num_periods`, `early_terminated_period`
  - `period_xlink_href`, `period_xlink_actuate`
- Segment addressing modes:
  - `segment_template`, `segment_template_duration`, `segment_template_number`, `segment_template_time`, `segment_timeline`, `segment_template_presentation_timeoffset`
- Media/capability descriptors:
  - `mime_types`, `audio_codec`, `video_codec`, `max_video_resolution`, `max_num_audio`, `max_num_video`, `Bit Depth`
- Advanced signaling:
  - `content_protection_schemeid_uri`, `cenc_pssh`
  - `utc_timing_schemeid_uri`
  - `inband_event_stream_schemeid_uri`
  - `urn_mpeg_dash_period_continuity_2014`, `asset_identifier`, `default_content`

### Dependencies
- Heavy external-network dependency on public MPD hosts (`dash.akamaized.net`, `vm2.dashif.org`, `html5.cablelabs.com`, `54.72.87.160`, etc.).
- Runtime dependency on DASH features and codecs represented here:
  - AVC profiles, AAC/HE-AAC, EC-3, AC-4, DTS variants
  - TTML subtitles, SCTE-35 events, CENC/DRM signaling, XLink period resolution, UTC timing schemes.

### Integration role
This file functions as a test vector manifest for the integration suite: a data-driven matrix of DASH scenarios spanning baseline on-demand/live playback, dynamic MPD updates, multi-period/XLink, subtitles, trick mode, encryption/key rotation, and multi-channel audio variants (Dolby/DTS).

### Risks and data-quality issues (from this chunk)
- External URL fragility and staleness; many links are plain `http`.
- Stringly-typed booleans are inconsistent (`true/false`, `yes/no`, `1/0`, empty string).
- Inconsistent/nullable metadata (`duration` empty for dynamic cases, `testvector_description: null`, empty `source`).
- Duplicate-looking entries exist (e.g., repeated `A__ID`/URL with different `feature` labeling).
- Typo/inconsistency in category labels (e.g., `Standard Defnition`, `Extentions`) may break strict matching.
- Chunk ends mid-object (`url` truncated), so this is not parseable standalone.

### Study notes
- Treat schema as loosely normalized; add a coercion layer for booleans/enums/durations before analysis.
- Group vectors primarily by `feature` + `mpd_type` + segment mode flags to understand coverage.
- For reproducibility, consider health-checking URLs and tagging unstable/offline vectors.
- Need chunk 2 to complete object list and validate full JSON structure.
