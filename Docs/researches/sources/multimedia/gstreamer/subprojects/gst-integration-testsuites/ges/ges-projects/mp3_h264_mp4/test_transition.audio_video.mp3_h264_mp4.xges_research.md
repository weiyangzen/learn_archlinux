# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/mp3_h264_mp4/test_transition.audio_video.mp3_h264_mp4.xges

Source group: `group-024097-fe9fed17ebbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/mp3_h264_mp4/test_basic.audio_only.mp3_h264_mp4.xges`
- **Purpose:** Minimal GES timeline exercising sequential concatenation of two MP3+H264 MP4 assets on an **audio-only** output track.
- **Important symbols/config:** One `audio/x-raw` track (`track-type='2'`), one layer, two `GESUriClip`s at `start=0` and `start=1s`, each `duration=1s`; timeline duration `2s`; project `auto-transition=false`.
- **Dependencies:** External media files at `$HOME/Videos/gst-qa-assets/media/mp3_h264.{0,1}.mp4`; GES XML loader and audio decode path.
- **Integration role:** Baseline fixture for validating that audio extraction and clip sequencing work without video track participation.
- **Risks:** Hardcoded `$HOME` asset paths can break in CI/containers; clips declare `track-types='6'` (A/V capable) while timeline only has audio track, so behavior depends on track filtering.
- **Study notes:** Useful control case to compare against `audio_video` and `video_only` variants for track-selection behavior.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/mp3_h264_mp4/test_basic.audio_video.mp3_h264_mp4.xges`
- **Purpose:** Basic two-clip sequential timeline with both audio and video enabled.
- **Important symbols/config:** Tracks: `audio/x-raw` (`2`) + `video/x-raw` (`4`) with restriction caps `320x240@25`; two 1s clips back-to-back; timeline duration `2s`.
- **Dependencies:** Same two MP4 test assets; both audio and video decode/conversion stacks.
- **Integration role:** Core “happy path” fixture for synchronized A/V composition.
- **Risks:** Fixed video restriction caps may hide issues at other resolutions/framerates; `track-id='0'` appears on both tracks in some files, so ID uniqueness assumptions should be verified in parser logic.
- **Study notes:** Good reference when checking regressions in muxed A/V timeline rendering.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/mp3_h264_mp4/test_basic.video_only.mp3_h264_mp4.xges`
- **Purpose:** Basic sequential playback of two MP4 sources through **video-only** timeline output.
- **Important symbols/config:** Single `video/x-raw` track (`4`) with `320x240@25` restriction caps; two clips at `0s` and `1s`; total timeline `2s`.
- **Dependencies:** Same MP4 assets; video decode path only.
- **Integration role:** Isolates video composition behavior from audio handling.
- **Risks:** Clips still advertise `track-types='6'`; tests rely on correct dropping/ignoring of audio stream by timeline track graph.
- **Study notes:** Pair with audio-only variant to detect asymmetric behavior between audio and video extraction.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/mp3_h264_mp4/test_effect.audio_video.mp3_h264_mp4.xges`
- **Purpose:** Validate effect insertion on video while retaining A/V clip content.
- **Important symbols/config:** Resources include `GESEffect` asset `id='agingtv'`; one 1s A/V clip; nested `<effect ... track-type='4'>` with `children-properties` (`pits`, `color-aging`, `dusts`, `scratch-lines=7`).
- **Dependencies:** GStreamer `agingtv` effect element availability; one MP4 source asset.
- **Integration role:** Fixture for clip-level effect graph construction and property propagation in GES.
- **Risks:** Test fails if plugin missing or renamed; effect priority/ordering (`priority=2`) may interact with other effects in broader scenarios.
- **Study notes:** Key file for understanding GESEffect serialization format and per-effect child property encoding.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/mp3_h264_mp4/test_mixing.audio_only.mp3_h264_mp4.xges`
- **Purpose:** Stress overlapping **audio-only** mixing with multiple layers from one source.
- **Important symbols/config:** One audio track; four layers (priorities `0..3`) with clips starting every `250ms` (`0, 250ms, 500ms, 750ms`), each `1s`; timeline duration `1.75s`.
- **Dependencies:** Single MP4 asset reused four times; audio mixer behavior in GES/GStreamer.
- **Integration role:** Verifies additive layer mixing and timing overlap resolution for audio.
- **Risks:** Potential clipping/level accumulation not explicitly normalized in fixture; layer priorities may affect deterministic ordering in edge cases.
- **Study notes:** Good for testing overlap math and mixed-output duration boundaries.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/mp3_h264_mp4/test_mixing.audio_video.mp3_h264_mp4.xges`
- **Purpose:** Multi-layer overlap test with both audio and video active.
- **Important symbols/config:** Video + audio tracks; four overlapping A/V clips on layer priorities `0..3` with 250ms offsets; total duration `1.75s`.
- **Dependencies:** Single MP4 source repeatedly instantiated; compositor + audio mixer pipelines.
- **Integration role:** Integration fixture for concurrent A/V compositing under heavy temporal overlap.
- **Risks:** Visual compositing policy (top layer dominance/blend) is implied by engine defaults, not explicit in file; can lead to backend/version-sensitive outputs.
- **Study notes:** Compare against audio-only/video-only mixing files to isolate track-specific bugs.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/mp3_h264_mp4/test_mixing.video_only.mp3_h264_mp4.xges`
- **Purpose:** Overlapping **video-only** layer mixing/compositing test.
- **Important symbols/config:** One restricted video track (`320x240@25`), four 1s clips offset by 250ms across four layers; timeline `1.75s`.
- **Dependencies:** Single MP4 asset; video compositor path.
- **Integration role:** Checks spatial/temporal composition behavior without audio interactions.
- **Risks:** No explicit per-layer alpha/transform; expected output depends on compositor defaults and layer priority interpretation.
- **Study notes:** Helpful for validating deterministic frame selection in overlap windows.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/mp3_h264_mp4/test_title.audio_video.mp3_h264_mp4.xges`
- **Purpose:** Title clip rendering followed by media clip playback in an A/V timeline.
- **Important symbols/config:** Adds `GESTitleClip` asset and clip (first 1s) with text `"This is a title test"`, `font-desc="Serif 36"`, centered positions (`xpos/ypos=0.5`), color/background both `4294967295`; second layer starts media clip at `1s`.
- **Dependencies:** GESTitleClip support, text rendering stack/fonts, one MP4 asset.
- **Integration role:** Verifies non-URI synthetic source integration with normal media clips.
- **Risks:** Font availability/rendering differences across environments; identical text/background color value may reduce visibility depending on interpretation.
- **Study notes:** Good sample of serialized title properties and multi-layer sequencing between generated and file-backed clips.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/mp3_h264_mp4/test_transition.audio_video.mp3_h264_mp4.xges`
- **Purpose:** Transition behavior test using overlapping clips with `auto-transition=true` and explicit encoding profile metadata.
- **Important symbols/config:** Project includes container `encoding-profile` (`application/ogg`, Theora/Vorbis stream profiles); one layer with first clip `0..1.5s`, second clip `1.0..2.0s` causing `0.5s` overlap; timeline `2s`; audio track has restriction caps `"NULL"`.
- **Dependencies:** Two MP4 assets from a different path (`$HOME/Videos/ges-integration-projects/assets/`); transition generation logic; optional render/profile handling.
- **Integration role:** Primary fixture for automatic crossfade/transition insertion in both tracks under overlap.
- **Risks:** Asset path differs from other files (can cause missing-file confusion); encoding profile may be stale or unused depending on test harness; overlap expectations depend on transition defaults.
- **Study notes:** Most feature-rich fixture here; use when tracing project metadata + timeline transition interactions.

