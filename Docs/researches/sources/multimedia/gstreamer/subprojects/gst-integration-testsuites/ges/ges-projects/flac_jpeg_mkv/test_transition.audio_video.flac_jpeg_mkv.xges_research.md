# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/flac_jpeg_mkv/test_transition.audio_video.flac_jpeg_mkv.xges

Source group: `group-024095-bc915a62ae0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/flac_jpeg_mkv/test_basic.audio_only.flac_jpeg_mkv.xges`
- **Purpose:** Minimal sequential timeline test for audio path using two MKV URI clips, no transitions/effects.
- **Important symbols/config:** One `audio/x-raw` track (`track-type='2'`), two `GESUriClip` assets, two 1s clips at `start=0` and `start=1s`, timeline duration `2s`, `auto-transition=false`.
- **Dependencies:** GES parser/serializer (`.xges` v0.1), media files `flac_jpeg.0.mkv` and `.1.mkv` under `$HOME/Videos/gst-qa-assets/media/`.
- **Integration role:** Baseline fixture to validate plain audio clip placement, asset loading, and timeline concatenation.
- **Risks:** Hardcoded `$HOME` asset paths; `track-types='6'` on clips while only audio track exists (relies on track filtering logic); short timeline may hide drift issues.
- **Study notes:** Compare with `audio_video` and `video_only` variants to isolate track-selection behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/flac_jpeg_mkv/test_basic.audio_video.flac_jpeg_mkv.xges`
- **Purpose:** Basic A/V sequential edit of two clips; validates simultaneous audio+video track handling.
- **Important symbols/config:** Two tracks (`audio` type `2`, `video` type `4`), video `restriction-caps` fixed at `320x240@25fps`, two 1s clips back-to-back, timeline `2s`.
- **Dependencies:** Same two MKV assets; GStreamer raw audio/video negotiation.
- **Integration role:** Canonical “happy path” baseline for mixed-media project load/play/render.
- **Risks:** Restrictive video caps can force conversion paths; `track-id='0'` reused across tracks in this file (parser must tolerate per-type identity model).
- **Study notes:** Useful control case when debugging failures in effects/transitions/mixing scenarios.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/flac_jpeg_mkv/test_basic.video_only.flac_jpeg_mkv.xges`
- **Purpose:** Minimal sequential timeline test for video path only.
- **Important symbols/config:** Single `video/x-raw` track (`track-type='4'`) with `320x240@25fps` restriction, two 1s clips concatenated to `2s`.
- **Dependencies:** Same MKV URI assets, GES URI clip extraction, video raw caps conversion.
- **Integration role:** Isolates video composition path without audio-track interactions.
- **Risks:** `track-types='6'` includes audio+video on clip metadata despite no audio track; may mask clip metadata inconsistencies.
- **Study notes:** Pair with `audio_only` for split-path regression triage.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/flac_jpeg_mkv/test_effect.audio_video.flac_jpeg_mkv.xges`
- **Purpose:** Tests effect attachment and processing on video while keeping audio present.
- **Important symbols/config:** One URI clip (1s) on A/V timeline; `GESEffect` asset `agingtv` attached to clip with `track-type='4'`; effect properties include `active=true`, `scratch-lines=7`, `pits/color-aging/dusts=true`.
- **Dependencies:** GES effect infrastructure, underlying GStreamer `agingtv` effect plugin, one MKV asset.
- **Integration role:** Verifies clip-level effect serialization, track-scoped effect routing, and co-existence with audio track.
- **Risks:** Plugin availability differences can break test; effect priority/order (`priority=2`) may be sensitive if more effects are added.
- **Study notes:** Good reference for XML shape of embedded `<effect>` blocks and `children-properties` encoding.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/flac_jpeg_mkv/test_mixing.audio_video.flac_jpeg_mkv.xges`
- **Purpose:** Multi-layer overlap test for A/V compositing and audio mixing.
- **Important symbols/config:** Four layers (`priority 0..3`), same 1s clip staggered at `0ms/250ms/500ms/750ms`, timeline `1.75s`; both audio and video tracks present.
- **Dependencies:** Single MKV asset reused multiple times; mixer/compositor behavior in GES/GStreamer.
- **Integration role:** Stress fixture for overlap resolution, layer priority ordering, and concurrent stream mixing.
- **Risks:** Potential ambiguity in expected audio summing/clipping and video stacking semantics; short offsets can expose timing precision issues.
- **Study notes:** Compare against `video_only` mixing to separate audio-mix artifacts from visual compositing issues.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/flac_jpeg_mkv/test_mixing.video_only.flac_jpeg_mkv.xges`
- **Purpose:** Multi-layer overlap test focused only on video compositing.
- **Important symbols/config:** Same four staggered layers/timings as A/V mixing case, but only one video track.
- **Dependencies:** Same single MKV asset; video compositor path only.
- **Integration role:** Isolates z-order/layer blending behavior from audio mixing side effects.
- **Risks:** Still uses `track-types='6'` on clips, so metadata implies A/V source while project is video-only; could hide metadata strictness bugs.
- **Study notes:** Direct structural twin of A/V mixing; ideal for differential debugging.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/flac_jpeg_mkv/test_title.audio_video.flac_jpeg_mkv.xges`
- **Purpose:** Tests `GESTitleClip` usage and sequencing with a URI media clip in an A/V timeline.
- **Important symbols/config:** Two layers: 1s title first, then 1s media clip; title properties include text `"This is a title test"`, `Serif 36`, alignment (`halignment=1`, `valignment=0`), white text/background (`4294967295`), centered positions.
- **Dependencies:** GES title source element support, font availability, one MKV URI asset.
- **Integration role:** Validates non-URI synthetic source clips, text property serialization, and timeline handoff to regular media.
- **Risks:** Font/render differences across environments; opaque color/background choices may alter expected visuals.
- **Study notes:** Reference for authoring title clips in raw `.xges` and property escaping conventions.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/flac_jpeg_mkv/test_transition.audio_video.flac_jpeg_mkv.xges`
- **Purpose:** Tests automatic transition creation from overlapping clips in one layer.
- **Important symbols/config:** Layer has `auto-transition=true`; first clip `0..1.5s`, second starts at `1.0s` (500ms overlap) to force transition; project also embeds container/audio/video encoding profile metadata (`ogg/theora/flac`) from Pitivi-style settings.
- **Dependencies:** Two MKV assets under `$HOME/Videos/ges-integration-projects/assets/`; GES transition auto-generation; encoder/muxer profile parsing.
- **Integration role:** Exercises overlap-to-transition logic plus preservation of richer project metadata during load/save.
- **Risks:** Asset metadata appears inconsistent with file extension/container comments (e.g., “Quicktime”, MP3/H.264 labels on `.mkv`), which may be stale or synthetic; absolute home paths reduce portability.
- **Study notes:** Key fixture for validating that transitions are inferred from timing/layer config, not explicit `<transition>` nodes.

