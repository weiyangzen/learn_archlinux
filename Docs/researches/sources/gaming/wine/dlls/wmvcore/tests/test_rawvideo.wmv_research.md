# Research: sources/gaming/wine/dlls/wmvcore/tests/test_rawvideo.wmv

Source group: `group-019827-3338a3991ee9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wmvcore/tests/test_rawvideo.wmv`

- **Purpose**: Binary test fixture for `wmvcore` tests in Wine. It appears to be a small ASF/WMV sample containing raw video, used to validate demux/decoder behavior with deterministic input.
- **Important symbols/configuration visible in payload**:
  - `rawvideo`
  - `I420` (YUV 4:2:0 planar format)
  - `AspectRatioX`, `AspectRatioY`
  - `WM/EncodingSettings`
  - `Lavf60.16.100` (suggests file was muxed with FFmpeg/libavformat)
- **Dependencies implied**: Consumed by Wine test code under `dlls/wmvcore/tests` (not by direct compilation). Runtime dependency is the media parsing/decoding path that reads ASF/WMV objects and stream descriptors.
- **Integration role**: Serves as a golden media asset for regression tests, especially around raw-video subtype handling (`I420`) and metadata/property parsing (aspect ratio, encoding settings).
- **Risks**:
  - Binary fixtures are opaque in diffs; accidental corruption is easy and hard to review.
  - Tooling (LFS, text filters, newline conversion) can silently damage binary assets.
  - If tests implicitly depend on exact container bytes/object ordering, re-encoding the sample can break tests even if playback still works.
- **Study notes**:
  - Treat this as immutable test data unless intentionally regenerating fixtures.
  - When debugging failures, inspect corresponding test source to see which ASF objects/fields are asserted.
  - If replacement is ever needed, preserve codec (`rawvideo`), pixel format (`I420`), and key metadata fields to keep coverage equivalent.

