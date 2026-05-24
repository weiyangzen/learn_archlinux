# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/subtitles/sintel_switch_subtitles.validatetest.skip

Source group: `group-024202-0dc1f55e4d9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/subtitles/sintel_set_subtitles.validatetest.skip`

- **Purpose**
  - Scenario script for subtitle-track switching on `playbin3` using the large Sintel MKV sample.
  - It seeks directly to `107.5s` (“first subtitle”) before switching text tracks twice.

- **Important symbols/config**
  - `set-globals, media_dir="$(test_dir)/../../../medias/"` (note plural `medias`).
  - `meta`: `handles-states=true`, `ignore-eos=true`.
  - `args`: `playbin3 uri=file://.../Sintel.2010.720p.mkv video-sink="$(videosink)" audio-sink="$(audiosink)"`.
  - Actions: `play -> seek(accurate+flush) -> wait -> switch-track(type=text,index=(string)+1) x2 -> stop`.

- **Dependencies**
  - Validate scenario DSL/action runner.
  - `playbin3` + runtime-provided `videosink`/`audiosink`.
  - Media asset: `big/matroska/Sintel.2010.720p.mkv` with multiple subtitle streams.

- **Integration role**
  - Picked up via `GstValidateSimpleTestsGenerator(..., testsuites/validate)` in `validate.py` (directory-based discovery).
  - Intended as a targeted subtitle stream-switch stability check around a known subtitle timestamp.

- **Risks**
  - File is `.validatetest.skip`; likely excluded by loader convention (not proven in provided snippets).
  - Path uses `../../../medias/` while other tests often use `../../../media/`; path-layout coupling can break in some setups.
  - No explicit subtitle-content assertion; mainly catches crashes/state/action failures.

- **Study notes**
  - `index=(string)+1` appears to be DSL expression-style increment of current text track; exact parser semantics are external.
  - This file is byte-identical to `sintel_switch_subtitles.validatetest.skip`, creating duplication risk.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/subtitles/sintel_switch_subtitles.validatetest.skip`

- **Purpose**
  - Same practical goal as above: switch subtitle tracks twice on Sintel after seeking to subtitle-active time.

- **Important symbols/config**
  - Identical command sequence and metadata to `sintel_set_subtitles.validatetest.skip`.
  - Same media path (`.../medias/.../Sintel.2010.720p.mkv`) and same timing (`start=107.5`).

- **Dependencies**
  - Same as sibling Sintel file: validate DSL runner, `playbin3`, subtitle-capable Sintel asset.

- **Integration role**
  - Another subtitle switch testcase candidate in the validate suite tree, but currently marked `.skip`.

- **Risks**
  - Exact duplicate of sibling file (confirmed identical hash/content), so maintenance can diverge name vs behavior over time.
  - If both become active later, they can cause redundant CI time without additional coverage.

- **Study notes**
  - Name suggests “switch” while sibling says “set”; current content does not differentiate behavior.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/subtitles/test5_switch_subtitles.validatetest`

- **Purpose**
  - Active (non-skip) subtitle switching scenario using smaller default asset `test5.mkv`.
  - Validates basic text-track switching during normal playback.

- **Important symbols/config**
  - `set-globals, media_dir="$(test_dir)/../../../media/"` (singular `media`).
  - `meta`: `handles-states=true`, `ignore-eos=true`.
  - `args`: `playbin3 uri=file://.../defaults/matroska/test5.mkv ...`.
  - Actions: `play -> wait 1s -> switch text +1 -> wait 1s -> switch text +1 -> wait 4s -> stop` (no seek).

- **Dependencies**
  - Validate scenario DSL/action execution.
  - `playbin3` with configured sinks.
  - Asset `defaults/matroska/test5.mkv` containing multiple subtitle tracks.

- **Integration role**
  - Main subtitle-switch testcase currently runnable in this folder (only non-`.skip` subtitle switch script here).
  - Complements broader auto-generated playback/media-check suites with a hand-authored track-selection action path.

- **Risks**
  - Time-based waits (`1s`, `4s`) may be sensitive to slower environments if subtitle tracks are not ready quickly.
  - Like Sintel scripts, it checks control-flow/stability more than subtitle rendering correctness.

- **Study notes**
  - This is the only `switch-track, type=text` scenario currently active under `testsuites/validate/subtitles`, so subtitle track-switch coverage is narrow.

