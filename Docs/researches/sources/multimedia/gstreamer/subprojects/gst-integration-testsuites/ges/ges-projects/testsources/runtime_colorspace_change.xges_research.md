# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/testsources/runtime_colorspace_change.xges

Source group: `group-024100-b8d1845d222f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/testsources/runtime_colorspace_change.xges`

**Purpose**
- Defines a minimal GES timeline to test **runtime video colorspace/format change** across clip boundary.
- Two back-to-back 1s `GESTestClip` segments force caps change from `I420` to `Y444`.

**Important symbols / configuration**
- Root: `<ges version='0.1'>`, project `format-version=0.1`.
- Timeline duration: `1000000000` ns (metadata), but clips span `0..2000000000` ns total.
- One video track: `track-type='4'`, caps `video/x-raw(ANY)`.
- Assets:
  - `GESEffect` asset id: `video capsfilter`.
  - `GESTestClip` asset.
- Clip 0 (`start=0`, `duration=1s`):
  - `GstCapsFilter::caps="video/x-raw,format=I420"`.
  - `GstVideoTestSrc::pattern=3`.
- Clip 1 (`start=1s`, `duration=1s`):
  - `GstCapsFilter::caps="video/x-raw,format=Y444"`.
  - `GstVideoTestSrc::pattern=5`.
- `auto-transition=true` at timeline/layer; no overlap is defined.

**Dependencies**
- GES project loader (`.xges` parsing).
- GStreamer Editing Services objects: `GESTestClip`, `GESEffect`.
- Underlying elements/properties: `GstCapsFilter`, `GstVideoTestSrc`, `GstFramePositioner`, `GstDeinterlace`.

**Integration role**
- Acts as a test resource in `gst-integration-testsuites`, likely consumed by a harness that loads the timeline and validates stable playback/re-negotiation when raw video format changes at runtime.

**Risks / oddities to verify**
- Second clip’s `<effect ... clip-id='0'>` while clip id is `1` (could be benign serializer quirk or potential mismatch).
- Both clips use `name=testclip0` (non-unique naming).
- Timeline metadata duration (`1s`) disagrees with clip coverage (`2s`), worth checking expected behavior in tests.

**Study notes**
- Trace where this `.xges` file is referenced in the testsuite to confirm asserted outcomes (caps renegotiation success, no crash/stall, expected frame output).

