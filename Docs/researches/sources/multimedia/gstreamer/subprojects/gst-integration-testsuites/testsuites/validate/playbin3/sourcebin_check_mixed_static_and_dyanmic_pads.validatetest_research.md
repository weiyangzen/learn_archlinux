# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/playbin3/sourcebin_check_mixed_static_and_dyanmic_pads.validatetest

Source group: `group-024195-3d02300582db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `ignore_raw_audio_from_demuxer.validatetest`

**Purpose**
- Validates a `playbin3`-adjacent decode path where `uridecodebin3` is constrained to raw video (`caps=video/x-raw`) from an MP4 containing raw H264, ensuring non-target streams (e.g., audio) are effectively ignored in this setup.

**Important symbols / configuration**
- `set-globals media_dir=.../media/`
- `meta.handles-states=true` (scenario drives state transitions explicitly)
- `meta.args`:  
  `uridecodebin3 uri="file://.../raw_h264.0.mp4" caps=video/x-raw ! $(videosink)`
- Actions: `pause` -> `stop`

**Dependencies**
- Test media: `defaults/mp4/raw_h264.0.mp4`
- Harness substitutions: `$(test_dir)`, `$(videosink)`
- GStreamer elements: `uridecodebin3`, downstream video sink

**Integration role**
- Exercises low-level decode/caps-filter behavior used by `playbin3` pipelines, focused on stream-type filtering and clean pause/stop transitions.

**Risks**
- Media-path fragility (relative path assumptions).
- Sink behavior variability across environments (real sink vs fake/autovideosink).
- No explicit assertions beyond successful state flow, so subtle regressions may pass.

**Study notes**
- Compare with scenarios that explicitly include audio caps to verify stream-selection contrast.
- Useful reference for validating `caps`-based demux/decode filtering.

---

## `intensive_state_change_selecting_stream.validatetest`

**Purpose**
- Stress-tests repeated stream selection and aggressive state teardown (`play` -> `NULL`) on `playbin3`.

**Important symbols / configuration**
- Globals: `media_dir`, `file=file://.../flac_jpeg.1.mkv`
- `meta.handles-states=true`, `meta.ignore-eos=true`
- Pipeline args: `playbin3 uri=$(file) name=p video-sink="$(videosink)" audio-sink="$(audiosink)"`
- `foreach i=[0, 40]` actions:
  - `select-streams, indexes=0`
  - `play`
  - `set-state, state=null`
- Final `stop`

**Dependencies**
- Test media: Matroska file with FLAC + JPEG streams.
- Harness sink substitutions: `$(videosink)`, `$(audiosink)`
- Stream-index semantics in validate action `select-streams`.

**Integration role**
- Regression coverage for lifecycle robustness: stream-selection handling across rapid repeated startup/shutdown cycles.

**Risks**
- Index `0` meaning depends on discovered stream ordering; behavior can vary with demux/parser changes.
- `ignore-eos=true` can mask EOS-related regressions.
- High-iteration stress may be timing-sensitive/flaky on slow CI runners.

**Study notes**
- Good candidate to pair with log inspection for resource leaks/state-change races.
- If failures appear intermittent, inspect async state-change and bus-message ordering.

---

## `ogv_vp8.validatetest`

**Purpose**
- Basic playback validation of VP8-in-OGG content through `playbin3` for a fixed scenario duration.

**Important symbols / configuration**
- `set-globals media_dir=.../media/`
- `meta.args`: `playbin3 uri=file://.../wpt-test-ogg-vp8.ogv name=playbin ...`
- Explicit sink naming: `video-sink="$(videosink) name=videosink"`, `audio-sink="$(audiosink)"`
- `meta.scenario=play_5s`

**Dependencies**
- Test media: `defaults/ogg/wpt-test-ogg-vp8.ogv`
- Validate scenario library: `play_5s`
- Sink macros from harness.

**Integration role**
- Smoke/regression check that container+codec autodetection and short playback path work in `playbin3`.

**Risks**
- Limited depth: 5-second play may miss end-of-stream or long-run sync issues.
- Depends on available VP8 decode support in test environment.

**Study notes**
- Treat as a codec/container sanity test; combine with longer or EOS-focused scenarios for fuller coverage.

---

## `sourcebin_check_mixed_static_and_dyanmic_pads.validatetest`

**Purpose**
- Verifies `playbin3` source-bin behavior when stream types change at runtime, specifically mixed static/dynamic pad exposure.

**Important symbols / configuration**
- `meta.handles-states=true`
- Args: `playbin3 uri=testbin://video video-sink="fakesink sync=true" audio-sink="fakesink sync=true"`
- Sequence:
  - `pause`
  - `set-properties testsrcbin0::stream-types=video+audio`
  - `wait, message-type=async-done`
  - `check-properties urisourcebin0.src_1::name=src_1`
  - `stop`
- Inline note indicates expected new `async-done` after adding sink/pad.

**Dependencies**
- Special test URI/provider: `testbin://video`
- Test-specific elements/properties: `testsrcbin0::stream-types`, `urisourcebin0.src_1`
- Deterministic sinks: `fakesink sync=true`

**Integration role**
- Targeted structural test for dynamic pad management in `urisourcebin`/sourcebin integration under `playbin3`.

**Risks**
- Tight coupling to internal element names (`testsrcbin0`, `urisourcebin0`, `src_1`) may break with refactors.
- Async timing assumptions (`async-done`) can be race-prone.
- Spelling in filename (`dyanmic`) suggests historical artifact; avoid relying on name quality for intent.

**Study notes**
- High-value for debugging pad-exposure regressions.
- If failing, inspect bus messages and pad-add sequence around stream-type mutation.

