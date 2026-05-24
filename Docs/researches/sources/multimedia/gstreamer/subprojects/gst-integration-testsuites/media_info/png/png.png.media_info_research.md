# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/png/png.png.media_info

Source group: `group-024131-60c88f962bca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/png/png.png.media_info`

### Purpose
Expected media-inspection fixture for a PNG sample (`png.png`) in GStreamer integration tests. It records the canonical stream/tag metadata that test logic can compare against actual discovery output.

### Important symbols / configuration
- Root attributes:
  - `duration="0"`: static image, no timeline duration.
  - `frame-detection="0"`, `skip-parsers="0"`: parsing/detection flags captured in fixture context.
  - `uri="file:///../../media/defaults/png/png.png"`: target media asset.
  - `seekable="true"`: expected seek behavior from the inspected source.
- Stream declaration:
  - `<stream type="image" ...>` with caps  
    `image/png, width=(int)320, height=(int)240`
  - Encodes expected format and dimensions.
- Tags:
  - Both stream-level and file-level tags include  
    `video-codec=(string)PNG`.

### Dependencies
- Depends on the presence of referenced asset: `media/defaults/png/png.png`.
- Depends on test harness/parser that reads `.media_info` XML-like fixtures and compares values against GStreamer-discovered metadata/caps/tags.

### Integration role
Acts as a golden reference in `gst-integration-testsuites/media_info` for PNG handling, validating that discovery/introspection reports:
- image stream type,
- PNG caps with expected dimensions,
- consistent codec tagging at stream and container/file scopes.

### Risks / fragility
- Relative `uri` can break if test working-directory assumptions change.
- Exact caps/tag string matching is brittle across parser/version behavior changes (ordering/formatting differences).
- Duplicate codec tags at two levels may cause false negatives if one level is omitted or normalized differently by newer components.

### Study notes
- Compare with other image fixtures (JPEG/GIF/etc.) to confirm expected conventions for `duration`, `seekable`, and tag placement.
- Verify whether tests perform strict string equality or semantic normalization for caps/tags; this determines maintenance cost when upstream metadata formatting shifts.

