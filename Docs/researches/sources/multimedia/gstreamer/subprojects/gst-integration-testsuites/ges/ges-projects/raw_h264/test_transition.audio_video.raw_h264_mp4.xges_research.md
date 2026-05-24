# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/raw_h264/test_transition.audio_video.raw_h264_mp4.xges

Source group: `group-024099-f5b399628cf4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/raw_h264/test_basic.audio_only.raw_h264_mp4.xges`
- **Purpose:** Baseline GES timeline fixture for sequential playback of two MP4 assets with only an audio track declared.
- **Key symbols/config:** `ges version='0.1'`; one `<track caps='audio/x-raw' track-type='2'>`; two `GESUriClip` assets (`raw_h264.0.mp4`, `raw_h264.1.mp4`); two 1s clips back-to-back in a 2s timeline.
- **Dependencies:** Local media under `$HOME/Videos/gst-qa-assets/media/`; GES URI clip extraction from MP4.
- **Integration role:** Validates project loading/timeline assembly when audio is targeted and video track is omitted.
- **Risks:** External `$HOME` asset dependency; clips use `track-types='6'` even though only audio track exists (relies on GES track selection behavior).
- **Study notes:** Good control sample against `video_only` and `audio_video` variants for track-routing behavior.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/raw_h264/test_basic.audio_video.raw_h264_mp4.xges`
- **Purpose:** Baseline dual-track fixture (audio + video) using two sequential source clips.
- **Key symbols/config:** Audio track (`audio/x-raw`, `track-type='2'`) plus video track (`video/x-raw`, `track-type='4'`) with restriction caps `320x240@25fps`; timeline duration 2s.
- **Dependencies:** Same two `$HOME/Videos/gst-qa-assets/media/raw_h264.*.mp4` assets; GES raw decode path.
- **Integration role:** Reference “both streams enabled” case for parser/timeline/playback checks.
- **Risks:** Strict video restriction caps can expose negotiation mismatches; local asset availability required.
- **Study notes:** Compare with audio-only/video-only to isolate failures by media domain.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/raw_h264/test_basic.video_only.raw_h264_mp4.xges`
- **Purpose:** Baseline fixture for video-only composition from two sequential MP4 clips.
- **Key symbols/config:** Single video track (`track-type='4'`) with `320x240@25fps` restriction caps; two 1s clips spanning 2s timeline.
- **Dependencies:** `$HOME/Videos/gst-qa-assets/media/raw_h264.0.mp4` and `.1.mp4`; video decode/conversion path.
- **Integration role:** Isolates video timeline behavior without audio-track participation.
- **Risks:** Uses `track-types='6'` on clips despite no audio track; environment-specific file paths.
- **Study notes:** Useful for distinguishing compositor/video decode issues from audio mixer/decoder issues.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/raw_h264/test_effect.audio_video.raw_h264_mp4.xges`
- **Purpose:** Exercises effect insertion on video while keeping audio track present.
- **Key symbols/config:** Adds `GESEffect` asset `id='agingtv'`; one 1s AV clip; nested `<effect ... track-type='4'>` with children properties (`pits`, `color-aging`, `dusts`, `scratch-lines=7`).
- **Dependencies:** Source MP4 from `$HOME/Videos/gst-qa-assets/media/`; GStreamer `agingtv` effect availability.
- **Integration role:** Verifies effect serialization/deserialization and effect application on video track in mixed AV timeline.
- **Risks:** Missing effect plugin causes runtime/setup failures; effect-specific properties may vary by plugin version.
- **Study notes:** Minimal effect case (single clip) makes it a focused regression target for GESEffect handling.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/raw_h264/test_mixing.audio_video.raw_h264_mp4.xges`
- **Purpose:** Multi-layer AV overlap fixture to stress compositing/mixing behavior.
- **Key symbols/config:** One source asset reused 4 times across layer priorities `0..3`; staggered starts at `0`, `250ms`, `500ms`, `750ms`; each 1s; timeline duration `1.75s`.
- **Dependencies:** Single local MP4 asset in `$HOME/Videos/gst-qa-assets/media/`; video compositor + audio mixing path.
- **Integration role:** Tests overlap resolution across multiple layers and simultaneous stream mixing.
- **Risks:** Layer-priority and overlap timing can produce backend-dependent output differences; local media dependency.
- **Study notes:** Temporal staggering is deliberate and deterministic, good for overlap-boundary regression checks.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/raw_h264/test_mixing.video_only.raw_h264_mp4.xges`
- **Purpose:** Video-only counterpart of the multi-layer mixing scenario.
- **Key symbols/config:** Same 4-layer staggered timing pattern as AV mixing file, but only video track and clip `track-types='4'`.
- **Dependencies:** One local MP4 source asset from `$HOME/Videos/gst-qa-assets/media/`; video compositor stack.
- **Integration role:** Isolates visual compositing/layer ordering without audio-mixing side effects.
- **Risks:** Behavior may still vary with compositor implementation; strict reliance on external asset path.
- **Study notes:** Pair with AV mixing case to attribute failures specifically to audio path vs video compositing path.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/raw_h264/test_title.audio_video.raw_h264_mp4.xges`
- **Purpose:** Validates title-clip usage plus subsequent URI media clip in one AV project.
- **Key symbols/config:** Declares `GESTitleClip` asset and clip with explicit text/font/alignment/color/background/x/y properties; title runs first 1s, media clip second 1s.
- **Dependencies:** `GESTitleClip` support in GES; local MP4 asset from `$HOME/Videos/gst-qa-assets/media/`.
- **Integration role:** Covers non-URI synthetic source handling and transition from generated title content to file-backed media.
- **Risks:** Font/render differences across systems; title styling values may produce different visual output depending on text renderer.
- **Study notes:** Important fixture for serialization of title-specific properties (not just clip timing).

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/raw_h264/test_transition.audio_video.raw_h264_mp4.xges`
- **Purpose:** Transition-focused AV fixture with overlapping clips and enabled auto-transition.
- **Key symbols/config:** Only file in this set with populated `<encoding-profiles>` (`pitivi-profile`, Ogg/Theora/Vorbis settings); layer has `auto-transition=true`; clip overlap from `1.0s` to `1.5s` creates transition window.
- **Dependencies:** Assets under `$HOME/Videos/ges-integration-projects/assets/` (different root from other files); required encoder/codec elements implied by profile metadata.
- **Integration role:** Tests transition generation and persistence of richer project/profile metadata beyond minimal timelines.
- **Risks:** Path root inconsistency can break fixture portability; codec/profile availability may vary; extra metadata introduces more parse surface.
- **Study notes:** Distinct from other fixtures by being likely exported from a real editor workflow (richer metadata + profile block).

