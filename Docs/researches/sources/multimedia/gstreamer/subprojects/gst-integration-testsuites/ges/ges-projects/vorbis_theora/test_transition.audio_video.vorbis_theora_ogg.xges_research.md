# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/vorbis_theora/test_transition.audio_video.vorbis_theora_ogg.xges

Source group: `group-024101-638a0b4466ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/vorbis_theora/test_basic.audio_only.vorbis_theora_ogg.xges`
- **Purpose:** Minimal GES timeline that validates audio-only rendering from A/V Ogg assets.
- **Important symbols/configuration:** One `audio/x-raw` track (`track-type='2'`), two `GESUriClip` clips placed back-to-back (`start=0` and `1_000_000_000`, each `duration=1_000_000_000` ns), timeline duration metadata `2_000_000_000` ns.
- **Dependencies:** Local media assets at `$HOME/Videos/gst-qa-assets/media//vorbis_theora.{0,1}.ogg`; GES XML parser; GStreamer decode path for Vorbis/Theora in Ogg.
- **Integration role:** Baseline fixture for “audio path only” behavior even when source assets advertise both track types (`track-types='6'`).
- **Risks:** Hardcoded `$HOME` asset URI pattern can fail in CI/user environments; `rate='0'` appears throughout and may be serializer-specific rather than semantic playback rate.
- **Study notes:** Useful to compare against audio+video and video-only variants to isolate track-selection logic.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/vorbis_theora/test_basic.audio_video.vorbis_theora_ogg.xges`
- **Purpose:** Baseline dual-track (audio+video) project using two consecutive clips.
- **Important symbols/configuration:** Two tracks (`audio/x-raw` type `2`, `video/x-raw` type `4`), video restriction caps fixed to `320x240@25fps`, same 1s+1s clip layout.
- **Dependencies:** Same two local Ogg files; decodebin + raw audio/video conversion paths.
- **Integration role:** Canonical “both streams enabled” control fixture for comparisons with audio-only/video-only cases.
- **Risks:** Video caps are strict; mismatches in decoder negotiation can break expected output path.
- **Study notes:** Good reference for default timeline wiring when no effects/transitions are applied.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/vorbis_theora/test_basic.video_only.vorbis_theora_ogg.xges`
- **Purpose:** Minimal video-only rendering case from the same A/V sources.
- **Important symbols/configuration:** Single `video/x-raw` track (`track-type='4'`) with explicit restriction caps; two sequential 1s clips; no audio track declared.
- **Dependencies:** Same local Ogg assets and Theora decode path.
- **Integration role:** Isolates visual pipeline behavior independent of audio track creation/mixing.
- **Risks:** Assets still include audio; behavior depends on engine correctly ignoring undeclared audio track output.
- **Study notes:** Pair with audio-only fixture to verify track filtering symmetry.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/vorbis_theora/test_effect.audio_video.vorbis_theora_ogg.xges`
- **Purpose:** Tests clip-level video effect application while preserving A/V timeline.
- **Important symbols/configuration:** Adds `GESEffect` asset `id='agingtv'`; effect attached inside clip with `track-type='4'`, `active=true`, children properties like `pits`, `color-aging`, `dusts`, `scratch-lines=7`.
- **Dependencies:** `agingtv` GStreamer effect element availability plus normal decode paths.
- **Integration role:** Validates effect insertion and property serialization in `.xges` round-trip/integration tests.
- **Risks:** Effect plugin may be missing on lean installs; test becomes environment-sensitive.
- **Study notes:** Distinguishes asset registry entry for effect vs in-clip instantiated effect node.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/vorbis_theora/test_mixing.audio_video.vorbis_theora_ogg.xges`
- **Purpose:** Exercises layer overlap/compositing and concurrent audio mixing.
- **Important symbols/configuration:** Four layers (priorities `0..3`) using same asset; staggered starts at `0`, `250ms`, `500ms`, `750ms`; each clip duration `1s`; timeline duration `1.75s`.
- **Dependencies:** One local Ogg asset; compositor/mixer behavior in GES track stacking.
- **Integration role:** Stresses overlap scheduling, layer priority handling, and mixed output timing.
- **Risks:** Determinism can vary with backend mixing/composition details; minor timing discrepancies may surface.
- **Study notes:** Good case for validating expected output duration (`last end = 1.75s`) under overlapping edits.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/vorbis_theora/test_title.audio_video.vorbis_theora_ogg.xges`
- **Purpose:** Verifies title-source clip serialization and rendering in an A/V timeline.
- **Important symbols/configuration:** `GESTitleClip` asset and two title clips with identical text/style (`"This is a title test"`, `Serif 36`, centered `xpos/ypos=0.5`), sequential 1s segments on separate layers.
- **Dependencies:** Title clip element support in GES/GStreamer text rendering stack.
- **Integration role:** Coverage for non-URI generated media sources (text overlays/cards) in project files.
- **Risks:** Both clips use `id='0'` across different layers; valid only if parser scopes IDs permissively; otherwise potential ambiguity.
- **Study notes:** Declares an unused URI media asset here, so fixture may also be checking mixed asset catalogs, not just usage.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/ges-projects/vorbis_theora/test_transition.audio_video.vorbis_theora_ogg.xges`
- **Purpose:** Tests automatic overlap transition behavior with explicit encoding profile metadata.
- **Important symbols/configuration:** `auto-transition=true` on layer; clip0 spans `0..1.5s`, clip2 spans `1.0..2.0s` creating `0.5s` overlap; encoding profile `pitivi-profile` defines Ogg container + Theora/Vorbis stream profiles.
- **Dependencies:** Local assets in `$HOME/Videos/ges-integration-projects/assets/`; encoder presets (`oggmux`, `theoraenc`, `vorbisenc`) for profile interpretation.
- **Integration role:** Bridges editing semantics (overlap transitions) with export/profile serialization in one fixture.
- **Risks:** Asset metadata appears inconsistent with filenames (mentions x264/Quicktime/MP3 despite `.ogg`/Theora-Vorbis naming), so metadata should be treated as non-authoritative test payload.
- **Study notes:** Most feature-complete sample in this set; good anchor for understanding how project-level profile data coexists with timeline edit data.

