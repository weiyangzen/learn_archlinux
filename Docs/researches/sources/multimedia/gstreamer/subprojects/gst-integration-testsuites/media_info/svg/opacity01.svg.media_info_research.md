# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/svg/opacity01.svg.media_info

Source group: `group-024132-51287901bb0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/svg/opacity01.svg.media_info`

**Purpose**
- Static media-info fixture describing expected probe output for `opacity01.svg` in GStreamer integration tests.
- Confirms that the target asset is treated as a non-seekable SVG image stream (not timed A/V media).

**Important symbols / configuration**
- Root `<file ...>` attributes:
  - `duration="0"`: image content is untimed in this expectation.
  - `frame-detection="0"` and `skip-parsers="0"`: parser/frame detection toggles reflected in captured metadata run.
  - `uri="file:///../../media/defaults/svg/opacity01.svg"`: relative test asset location encoded as file URI.
  - `seekable="false"`: expected non-seekable behavior for this input context.
- `<stream type="image" caps="image/svg+xml">`:
  - Single stream, MIME/caps explicitly SVG.
  - Empty `id` and empty `<segments>` indicate no segment timeline metadata expected.

**Dependencies**
- Depends on presence of the referenced SVG test asset at `media/defaults/svg/opacity01.svg` (relative to suite layout).
- Consumed by media-info comparison logic in `gst-integration-testsuites` (fixture-to-actual metadata matching).

**Integration role**
- Acts as golden/reference output for one SVG case (`opacity01`) in the media-info test matrix.
- Helps detect regressions in type detection (`image/svg+xml`), seekability reporting, and stream structure emission.

**Risks / fragility**
- Relative `file:///../../...` URI can break if test working-directory assumptions change.
- `seekable="false"` may vary by source element or environment; could cause platform/backend-specific test noise.
- Empty `caps=""` at `<streams>` and empty stream `id` rely on exact formatter behavior; output schema changes may fail tests.

**Study notes**
- Compare with other `.svg.media_info` fixtures to verify consistency of seekability and segment expectations.
- If tests fail, first check whether failure is semantic (SVG handling changed) vs formatting/path normalization drift.

