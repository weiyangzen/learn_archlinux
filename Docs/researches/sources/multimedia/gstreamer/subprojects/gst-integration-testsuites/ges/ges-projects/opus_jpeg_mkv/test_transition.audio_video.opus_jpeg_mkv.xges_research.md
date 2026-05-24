# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/opus_jpeg_mkv/test_transition.audio_video.opus_jpeg_mkv.xges

Source group: `group-024098-0c07698ab0bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/opus_jpeg_mkv/test_basic.audio_only.opus_jpeg_mkv.xges`
- **Purpose:** Minimal sequential-edit case for audio timeline playback using two MKV URI clips.
- **Important symbols/config:** One `audio/x-raw` track (`track-type='2'`), timeline duration `2,000,000,000` ns, two 1s clips back-to-back at `start=0` and `start=1,000,000,000`.
- **Dependencies:** `GESUriClip`; external assets `file://$HOME/Videos/gst-qa-assets/media//opus_jpeg.{0,1}.mkv`.
- **Integration role:** Baseline fixture for “audio-only project still sourced from A/V assets”.
- **Risks:** Clip `track-types='6'` (A+V) while only audio track exists; behavior depends on GES track filtering. Hardcoded `$HOME` asset path is environment-fragile.
- **Study notes:** Asset durations are ~10.031s but only first 1s of each is used.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/opus_jpeg_mkv/test_basic.audio_video.opus_jpeg_mkv.xges`
- **Purpose:** Baseline A/V sequential concat of two clips.
- **Important symbols/config:** Two tracks (`audio/x-raw`, `video/x-raw`), video restriction caps `320x240@25/1`, two 1s clips in one layer.
- **Dependencies:** Same two MKV assets; `GESUriClip`.
- **Integration role:** Reference fixture for basic dual-track decode, sync, and timeline assembly.
- **Risks:** Both tracks use `track-id='0'`; if code assumes unique IDs, parser/lookup edge cases may appear. `$HOME` path dependency remains.
- **Study notes:** `auto-transition=false` ensures hard cut behavior.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/opus_jpeg_mkv/test_basic.video_only.opus_jpeg_mkv.xges`
- **Purpose:** Minimal sequential-edit case for video-only playback.
- **Important symbols/config:** Single `video/x-raw` track with restriction caps `320x240@25/1`; two 1s clips back-to-back.
- **Dependencies:** Same MKV asset pair; `GESUriClip`.
- **Integration role:** Baseline for compositor/video path without audio track materialization.
- **Risks:** Clips still marked `track-types='6'`; audio stream presence may still influence decodebin behavior depending on implementation.
- **Study notes:** Good control fixture against audio-only and A/V variants for regression triage.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/opus_jpeg_mkv/test_effect.audio_video.opus_jpeg_mkv.xges`
- **Purpose:** Validate clip-level video effect application while preserving A/V timeline.
- **Important symbols/config:** `GESEffect` asset `id='agingtv'`; effect attached to clip `0`, `track-type='4'` with children properties (`pits`, `dusts`, `scratch-lines=7`, etc.).
- **Dependencies:** One MKV URI asset plus effect element availability (`agingtv` plugin).
- **Integration role:** Exercises effect insertion, effect property serialization, and track-specific effect routing.
- **Risks:** Fails on installations lacking `agingtv`. Effect asset metadata says `track-type=(int)1` while applied as video (`4`), which may expose compatibility quirks.
- **Study notes:** Timeline is 1s, making frame-accurate visual diff feasible.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/opus_jpeg_mkv/test_mixing.audio_video.opus_jpeg_mkv.xges`
- **Purpose:** Multi-layer overlap stress case for simultaneous A/V mixing/compositing.
- **Important symbols/config:** Four layers (priorities `0..3`), same source clip repeated with starts at `0`, `250ms`, `500ms`, `750ms`; timeline duration `1.75s`.
- **Dependencies:** Single MKV asset reused four times; audio and video tracks enabled.
- **Integration role:** Tests layer-priority composition and concurrent stream mixing across overlaps.
- **Risks:** Audio sum can clip/distort depending on mixer gain handling; performance load from parallel decodes/compositing.
- **Study notes:** Deterministic staggered offsets are useful for verifying z-order and overlap windows.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/opus_jpeg_mkv/test_mixing.video_only.opus_jpeg_mkv.xges`
- **Purpose:** Video-only counterpart of multi-layer mixing.
- **Important symbols/config:** Same 4-layer staggered overlap pattern as A/V mixing file, but only `video/x-raw` track present.
- **Dependencies:** Single MKV asset reused; `GESUriClip`.
- **Integration role:** Isolates compositor/layer blending behavior from audio-mix side effects.
- **Risks:** `track-types='6'` despite no audio track can mask bugs or create non-obvious decode behavior.
- **Study notes:** Useful for differential debugging versus `test_mixing.audio_video...` when regressions are video-specific.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/opus_jpeg_mkv/test_title.audio_video.opus_jpeg_mkv.xges`
- **Purpose:** Test generated title clip usage plus subsequent URI clip playback.
- **Important symbols/config:** `GESTitleClip` asset with text `"This is a title test"`, `font-desc="Serif 36"`, positioned at `(0.5,0.5)`, first 1s; media clip starts at 1s on higher-priority layer.
- **Dependencies:** Built-in `GESTitleClip` element and one external MKV asset.
- **Integration role:** Covers non-URI source creation, text rendering config serialization, and timeline handoff to media.
- **Risks:** Font/rendering differences across environments; `color` and `background` both `4294967295` may reduce visibility depending on compositor interpretation.
- **Study notes:** Audio track exists though title source is visual; likely validates silence/track continuity behavior.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/opus_jpeg_mkv/test_transition.audio_video.opus_jpeg_mkv.xges`
- **Purpose:** Validate automatic transition generation from overlap in a single auto-transition layer.
- **Important symbols/config:** Layer `auto-transition=true`; clip0 `0..1.5s` and clip2 `1.0..2.0s` create `0.5s` overlap; non-empty encoding profile (`oggmux` container, Theora video + Opus audio).
- **Dependencies:** Assets under `file://$HOME/Videos/ges-integration-projects/assets/opus_jpeg.{0,1}.mkv`; potential encoder/muxer availability for render-path tests.
- **Integration role:** Only fixture here with explicit project-level encoding profiles and transition-triggering overlap semantics.
- **Risks:** Asset base path differs from other files (`ges-integration-projects` vs `gst-qa-assets`), increasing setup mismatch risk. Embedded asset metadata (e.g., Quicktime/H.264/MP3 strings) appears inconsistent with `.mkv` naming and may be stale.
- **Study notes:** Good candidate to inspect how GES derives implicit transition clips versus explicit transition objects.

