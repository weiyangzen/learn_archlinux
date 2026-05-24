# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/xdcam-pal-d10-imx30.mxf.media_info

Source group: `group-024129-a1b92ed66d43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [xdcam-pal-d10-imx30.mxf.media_info](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/xdcam-pal-d10-imx30.mxf.media_info)

- **Purpose**: Golden `media_info` fixture for a PAL XDCAM D-10 IMX30 MXF sample; captures expected demuxed stream caps, timing, frame checksums, and parsed MXF metadata for integration regression tests.
- **Important symbols/configuration**:
  - File-level: `duration="1720000000"` ns, `frame-detection="1"`, `skip-parsers="0"`, `seekable="true"`.
  - Streams: audio `id="/003"` (`S16LE`, `48000 Hz`, `8ch`), video `id="/002"` (`MPEG-2 4:2:2 Main`, `25/1`, interlaced TFF, `720x608`, PAR `16/15`).
  - Frame cadence: all frames `duration="40000000"` ns (25 fps); 43 frames (`id 0..42`).
  - Video byte offsets grow by `150000` per frame (consistent with ~30 Mb/s essence payload).
  - MXF tag payload includes operational/descriptor fields (`index-sid=512`, `body-sid=2`, UL-based essence/container IDs, long escaped `mxf-structure` blob).
- **Dependencies**: Depends on GStreamer MXF demux/parsing behavior and media-info snapshot tooling that emits this XML schema (streams/segments/frames/tags with checksums).
- **Integration role**: Baseline for asserting parser stability: caps negotiation, per-frame timestamps/offsets/checksums, and deep MXF metadata extraction must match this snapshot.
- **Risks**:
  - Extremely brittle fixture: any parser normalization/change in tag serialization, unknown-value formatting (`18446744073709551615`), or checksum algorithm can fail tests.
  - Large duplicated escaped metadata blocks increase maintenance and review difficulty.
  - Some metadata fields are non-obvious (e.g., unusual `track-number` values), so accidental “cleanup” could break expected semantics.
- **Study notes**:
  - Verify IMX30 by offset step (`150000`) + frame count (`43`) + codec UL/coding IDs.
  - Audio frames have unknown DTS/offset sentinels, unlike video; this is expected in this fixture and should not be “fixed” casually.

---

### [xdcam-pal-d10-imx50.mxf.media_info](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/xdcam-pal-d10-imx50.mxf.media_info)

- **Purpose**: Golden `media_info` fixture for PAL XDCAM D-10 IMX50 MXF; same test role as IMX30 but for the higher-bitrate profile.
- **Important symbols/configuration**:
  - File-level: `duration="2160000000"` ns, `frame-detection="1"`, `skip-parsers="0"`.
  - Streams: same structural layout as IMX30 (`/003` audio, `/002` video), same 25 fps interlaced MPEG-2 4:2:2 profile/level family.
  - Frame cadence: `40000000` ns/frame, 54 frames (`id 0..53`).
  - Video byte offsets grow by `250000` per frame (consistent with ~50 Mb/s essence payload).
  - Different `codec_data` and MXF UL/coding identifiers vs IMX30; tag timestamps/UIDs also differ.
- **Dependencies**: Same pipeline dependencies as IMX30 fixture (GStreamer MXF demux/parser + snapshot comparison logic).
- **Integration role**: Complements IMX30 coverage by validating bitrate/profile-specific parsing behavior and ensuring timestamp/checksum stability on IMX50 content.
- **Risks**:
  - Same brittleness from full-string metadata snapshots and per-frame checksums.
  - Easy to regress profile distinction: if IMX30/IMX50 UL or codec_data handling changes, tests may fail or accidentally converge.
  - Repeated massive escaped tag blocks can hide real signal in diffs.
- **Study notes**:
  - Fast diff heuristics vs IMX30: duration/frame-count (`54` vs `43`), offset step (`250000` vs `150000`), and coding/container UL values.
  - Keep an eye on the MXF `descriptor` and `essence-container` ULs; they are key to profile identity in this fixture.

