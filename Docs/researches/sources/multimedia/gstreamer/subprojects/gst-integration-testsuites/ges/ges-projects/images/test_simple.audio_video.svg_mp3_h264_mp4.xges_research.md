# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/images/test_simple.audio_video.svg_mp3_h264_mp4.xges

Source group: `group-024096-243827a80664`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/images/test_simple.audio_video.svg_mp3_h264_mp4.xges`

**Purpose**
- Serialized GES (`.xges`) test project combining a static SVG image layer with an MP4 (H.264 video + MP3 audio) clip.
- Exercises mixed media timeline behavior: image compositing, A/V clip playback, per-track bindings, grouping, and project-level encoding profile metadata.

**Important symbols / configuration**
- Root/project:
  - `<ges version='0.1'>` with project metadata (`name`, `author`, `render-scale`).
- Encoding profiles:
  - Container profile `pitivi-profile` targeting `application/ogg` (`oggmux`) with Theora video + Vorbis audio stream profiles.
  - Restriction caps set to `720x576 @ 25fps`, audio `2ch @ 44100`.
- Assets (`<ressources>`):
  - MP4 URI asset (`mp3_h264.0.mp4`) with declared duration `10031000000` ns.
  - SVG URI asset (`opacity01.svg`) with image-like infinite duration marker (`18446744073709551615`).
  - Transition asset `crossfade` declared but not instantiated as a clip in layers.
- Timeline/tracks:
  - Video track `track-id='0'`, audio track `track-id='1'`.
  - Timeline duration `10031000000` ns, `auto-transition=true`.
- Layers/clips:
  - Layer 0: SVG `GESUriClip`, video-only (`track-types='4'`), full timeline span.
  - Layer 1: MP4 `GESUriClip`, audio+video (`track-types='6'`), full timeline span.
- Bindings:
  - SVG alpha binding fixed at `1`.
  - MP4 video alpha fixed at `1`.
  - MP4 audio volume binding fixed at `0.1`.
- Grouping:
  - `<group id='2'>` contains only `uriclip1` (the MP4 clip).

**Dependencies**
- GStreamer Editing Services parser/runtime for `.xges` schema and interpolation bindings.
- External media files referenced by absolute `file:///home/...` URIs.
- Track caps negotiation with raw audio/video formats and stated restriction caps.

**Integration role**
- Acts as an integration test fixture for GES project loading and playback/render graph assembly with layered image + A/V media.
- Useful for validating timeline serialization/deserialization stability and deterministic property bindings over clip duration.

**Risks / fragility**
- Absolute filesystem URIs are environment-specific; fixture portability depends on test harness asset remapping/staging.
- Declared encoding profile (`ogg/theora/vorbis`) differs from source media codecs (H.264/MP3), so render-path tests may involve transcoding assumptions.
- `auto-transition=true` with overlapping full-length clips can introduce transition behavior sensitivity depending on layer/track handling.
- Very large SVG asset duration sentinel can expose edge-case duration math if not normalized properly.

**Study notes**
- `track-types` appears as bitmask-style values (`4` video, `2` audio, `6` combined).
- Binding timestamps are in nanoseconds and align with timeline duration.
- This fixture is good for studying how GES treats still-image clips versus finite A/V clips when both start at `0` and span the same project duration.

