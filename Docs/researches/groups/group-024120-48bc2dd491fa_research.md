## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/imagesequences/jpeg/00000.jpeg.media_info`

### Purpose
Defines expected media metadata for a JPEG image-sequence test asset, likely used by GStreamer integration tests to validate discovery/parsing behavior for `imagesequence:` URIs.

### Important symbols / configuration
- Root `<file>` attributes:
  - `duration="3333333333"`: total timeline duration in nanoseconds (~3.333s).
  - `frame-detection="0"`: frame detection disabled in this expectation context.
  - `skip-parsers="0"`: parsers are expected to run.
  - `uri="imagesequence:.../%2505d.jpeg?start-index=0&framerate=30"`:
    - pattern `%2505d.jpeg` (URL-escaped form) indicates numbered filename template.
    - `start-index=0`, `framerate=30` drive sequence timing/indexing.
  - `seekable="true"`: expected seek support.
- `<stream type="video">` caps:
  - `image/jpeg, parsed=true`
  - `width=320`, `height=240`
  - `colorspace=sYUV`, `sampling=YCbCr-4:2:0`
  - `interlace-mode=progressive`
  - `framerate=30/1`
  - `pixel-aspect-ratio=1/1`
- `<segments>` present but empty, implying no explicit segment boundaries captured in this snapshot.

### Dependencies
- Depends on GStreamer media-info / integration-test harness XML schema.
- Depends on `imagesequence` handling and JPEG caps parsing in the pipeline under test.
- Depends on corresponding on-disk JPEG sequence assets matching naming/template and dimensions.

### Integration role
Acts as a golden/reference metadata file for regression testing: pipeline output is compared against these expected attributes to ensure stable behavior for JPEG image-sequence ingestion.

### Risks
- URI encoding sensitivity (`%2505d`) can break tests if decoding/escaping behavior changes.
- Brittle caps matching: minor upstream caps-format shifts (field order, naming, optional fields) may fail comparisons.
- Hard-coded framerate/duration coupling may fail if frame count or timing logic changes.
- Empty `id`/`caps` attributes at parent levels may hide assumptions in consumers about optional values.

### Study notes
- Verify how test harness compares caps (strict string vs normalized structure).
- Check duration derivation against sequence length and framerate to confirm expected frame count assumptions.
- Review other `imagesequences/*/*.media_info` fixtures for pattern consistency (PNG/JPEG variants, parser flags, seekability).
