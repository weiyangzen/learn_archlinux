# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/assets/audio_video.ogg

Source group: `group-023993-073bc3017c76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/assets/audio_only.ogg`

- **Purpose:** Tiny audio-only fixture for URI clip/asset tests that need a source with no video stream.
- **Important symbols/configuration:**
- Ogg container (`OggS`) with Vorbis stream (`vorbis`).
- Mono, 44.1 kHz Vorbis audio (`file`/`ffprobe`).
- Vorbis comment includes `DESCRIPTION=audiotest wave`.
- **Dependencies:** GStreamer Ogg + Vorbis demux/decoder support during discovery and clip extraction.
- **Integration role:**
- Exposed via `ges_test_get_audio_only_uri()` in `tests/check/ges/test-utils.c`.
- Used in `tests/check/ges/asset.c` (`test_uri_clip_change_asset`) to validate changing from AV asset to audio-only asset (child track element count drops from 2 to 1).
- **Risks:**
- Replacing this file with an AV file would break track-count expectations.
- Missing Ogg/Vorbis plugins in CI/runtime will fail asset discovery paths.
- **Study notes:** `ges_generate_test_file_audio_video(...)` in `test-utils.c` shows how synthetic media fixtures are typically produced from `audiotestsrc`/encoders.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/assets/audio_video.ogg`

- **Purpose:** Core mixed-media fixture (audio + video) for most URI clip asset/discovery/timeline tests.
- **Important symbols/configuration:**
- Ogg container with Theora video + Vorbis audio streams.
- Theora stream observed as 320x240; Vorbis stream mono 44.1 kHz.
- Vorbis comment also includes `DESCRIPTION=audiotest wave`.
- **Dependencies:** GStreamer Ogg/Theora/Vorbis discovery/decoding stack.
- **Integration role:**
- Exposed via `ges_test_get_audio_video_uri()` in `test-utils.c`.
- Used across C tests (`asset.c`, `project.c`, `timelineedition.c`, `uriclip.c`) and Python tests (`python/test_assets.py`, `python/test_clip.py`).
- In `uriclip.c` basic tests, this asset is expected to produce both video and audio track elements.
- **Risks:**
- Any stream layout change (dropping audio or video) causes broad regressions in clip format and child-element assertions.
- Codec/plugin availability is a hard prerequisite for these tests.
- **Study notes:** This fixture acts as the “default known-good media asset” in both sync and async asset request flows.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/assets/image.png`

- **Purpose:** Still-image fixture used to validate image URI clip behavior (video-only semantics).
- **Important symbols/configuration:**
- PNG signature (`89 50 4E 47`), `IHDR` width/height `1920x1080`, 8-bit RGB, non-interlaced.
- Ancillary chunks include `sBIT` and `tEXt Software=gnome-screenshot`.
- **Dependencies:** GStreamer image discovery/PNG decoding support.
- **Integration role:**
- Exposed via `ges_test_get_image_uri()` in `test-utils.c`.
- Used in `tests/check/ges/uriclip.c` (`test_filesource_images`) where expectations are:
- `ges_uri_clip_asset_is_image(...) == TRUE`
- supported formats are `GES_TRACK_TYPE_VIDEO` only
- clip creates one `GESVideoUriSource` and no audio track element.
- **Risks:**
- If replaced by non-image media, `is_image` and video-only assertions fail immediately.
- If PNG decode/discovery plugins are missing, the image clip test path fails.
- **Study notes:** This asset is specifically tied to format-discrimination behavior, not timeline AV sync behavior.

