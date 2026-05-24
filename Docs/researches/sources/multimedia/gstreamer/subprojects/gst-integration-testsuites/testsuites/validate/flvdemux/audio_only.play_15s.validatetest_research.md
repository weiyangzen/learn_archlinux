# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/flvdemux/audio_only.play_15s.validatetest

Source group: `group-024155-0893b716a27c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [audio_only.play_15s.validatetest](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/flvdemux/audio_only.play_15s.validatetest)
- **Purpose:** Defines a validate test for FLV demuxing in an audio-only playback path, running the `play_15s` scenario against a fixed FLV sample.
- **Important symbols/config:**
  - `set-globals`: defines `media_dir` relative to `test_dir`.
  - `meta.args`: launches `uridecodebin` with FLV URI and explicit `caps=audio/x-raw`.
  - `expose-all-streams=FALSE`: limits stream exposure behavior in decodebin.
  - Pipeline chain: `uridecodebin ! queue ! audioconvert ! audioresample ! $(audiosink)`.
  - `scenario=play_15s`: scenario-driven validation for timed playback.
- **Dependencies:** GStreamer elements `uridecodebin`, `queue`, `audioconvert`, `audioresample`; harness-provided `$(audiosink)`; media asset `defaults/flv/819290236.flv`.
- **Integration role:** Acts as a focused regression check for FLV demux + decode in audio-only mode, separate from video path complexity.
- **Risks:** Relative media path fragility; environment-specific sink behavior; `expose-all-streams=FALSE` may hide multi-stream edge cases.
- **Study notes:** Useful minimal template for validating single-stream decode paths with explicit raw caps and deterministic short-run scenario coverage.

### [seek_with_stop.validatetest](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/flvdemux/seek_with_stop.validatetest)
- **Purpose:** Validates FLV playback behavior under a seek-and-stop scenario using `playbin`.
- **Important symbols/config:**
  - `set-globals`: same `media_dir` pattern.
  - `meta.configs`: `change-issue-severity` promotes `event::eos-has-wrong-seqnum` to `critical`.
  - `meta.args`: `playbin` with FLV URI plus explicit `audio-sink` and `video-sink`.
  - `scenario=seek_with_stop`: drives seek/stop event sequencing checks.
- **Dependencies:** `playbin`; harness sink substitutions `$(audiosink)` and `$(videosink)`; scenario definition `seek_with_stop`; same FLV media file.
- **Integration role:** Strengthens event/sequence correctness coverage for demux + playback control flow, not just decode success.
- **Risks:** Severity override can make timing/ordering quirks fail hard; sink/backend differences may affect EOS/event ordering; relies on single sample input.
- **Study notes:** Key file for understanding how validate configs tune failure policy and how scenario scripts test control-plane correctness (seek, EOS, stop).

