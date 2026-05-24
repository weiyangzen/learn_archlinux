# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_reverse_playback_full_gop.reverse_playback_full_gop.validatetest

Source group: `group-024169-ff8a705de900`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `av1_image_sequence.validatetest`
- **Purpose:** Validate `playbin` playback of an MP4 containing AV1 image-sequence content for a fixed scenario (`play_15s`), with deterministic buffer capture on demuxed video.
- **Important symbols/config:** `media_dir` global; `tool="gst-validate-$(gst_api_version)"`; pipeline uses `playbin` and named `videosink`; `validateflow` on `qtdemux0:video_0` with `record-buffers=true` and `buffers-checksum=sha1`.
- **Dependencies:** `gst-validate`, `playbin`, `qtdemux`, available AV1 test media file, and scenario infrastructure.
- **Integration role:** Regression coverage for AV1-in-MP4 path through high-level playback stack, not just low-level demux.
- **Risks:** Element naming (`qtdemux0`) and checksum sensitivity can make failures brittle across pipeline changes.
- **Study notes:** Good reference for checksum-based golden validation in `playbin`-driven tests.

### `dashdemux_tfdt_per_segment_not_per_fragment.validatetest`
- **Purpose:** Exercise DASH MPD playback where `tfdt` timing is per segment (not per fragment), via `dashdemux`.
- **Important symbols/config:** `seek=false`, `handles-states=false`; explicit chain `filesrc ! dashdemux ! queue ! qtdemux ! fakesink`; logs `segment` and `eos` events on `video-fakesink:sink`.
- **Dependencies:** DASH MPD asset, `dashdemux`, `qtdemux`, and queue behavior under unbounded buffer/byte size with 1s time limit.
- **Integration role:** Covers demux handoff from DASH layer into MP4 demux and timing/event correctness.
- **Risks:** Only validates sink-pad event stream, not decoded output; queue sizing choices could mask timing pressure.
- **Study notes:** Complements direct MP4 tfdt tests by including manifest-level demux.

### `mp3_h264.0.mp4.segment_seek_backward_loop.validatetest`
- **Purpose:** Validate repeated backward segment seeks on MP4 (`rate=-1.0`) and expected `segment-done`/`eos` transitions.
- **Important symbols/config:** `seek=true`, `handles-states=true`; staged seeks (`flush+segment` then `segment` then `none`); waits for `segment-done` twice then `eos`.
- **Dependencies:** `filesrc`, `qtdemux`, reverse-seek support in demuxer, scenario command handling (`pause/seek/play/wait/stop`).
- **Integration role:** Stress test for reverse segment-loop semantics and stateful seek flag interactions.
- **Risks:** Reverse playback support can vary by stream structure; assertions depend on exact bus message order.
- **Study notes:** Useful pattern for testing seek-flag progression across multiple loop iterations.

### `mp3_h264.0.mp4.segment_seek_forward_loop.validatetest`
- **Purpose:** Forward-seek counterpart of backward loop test; verifies segment seek loop behavior at `rate=1.0`.
- **Important symbols/config:** Same structure as backward variant but forward rate; waits for two `segment-done` events then final `eos`.
- **Dependencies:** Same media and demux path as backward test.
- **Integration role:** Baseline for segment-loop semantics in normal direction; helps isolate reverse-specific regressions.
- **Risks:** Similar message-order fragility; repeated `seek` without flush near end may expose timing edge cases.
- **Study notes:** Pair with backward test for directional comparison of seek behavior.

### `prores_s8.mov.reverse_playback.validatetest`
- **Purpose:** Validate reverse playback on MOV/ProRes with both audio and video pads active.
- **Important symbols/config:** `rate=-1.0`, `flags="flush"` seek after pause; separate named queues and fakesinks for `d.video_0` and `d.audio_0`; validateflow on both sink pads, logging `segment` and `eos`.
- **Dependencies:** `qtdemux` multi-pad handling, queueing for A/V branches, MOV test asset.
- **Integration role:** Checks synchronized reverse-seek behavior in dual-stream demux output.
- **Risks:** A/V branch asymmetry can cause intermittent EOS ordering differences; queue config may hide/live-lock edge conditions.
- **Study notes:** Good specimen for multi-pad validationflow usage in one test.

### `qtdemux_change_edit_list.default.validatetest`
- **Purpose:** Test `qtdemux` behavior when initialization metadata (moov/edit list) changes mid-sequence in appsrc-fed fragments.
- **Important symbols/config:** `appsrc ! qtdemux ! fakesink`; pushes init/media from one fragment set, checkpoints, then pushes init/media from another set with different edit list.
- **Dependencies:** `appsrc-push` action support, fragment files with differing edit lists, demux reconfiguration logic.
- **Integration role:** Regression coverage for dynamic timeline/edit-list updates in fragmented workflows.
- **Risks:** No buffer recording and minimal assertions can miss subtle timestamp/regap issues; relies on non-crash/flow continuity.
- **Study notes:** Checkpoint text explicitly marks expected transition point for log correlation.

### `qtdemux_ibpibp_non_frag_pull.default.validatetest`
- **Purpose:** Validate pull-mode demuxing of non-fragmented MP4 with IBP frame pattern and segment event behavior.
- **Important symbols/config:** `filesrc ... ibpibp-non-frag.mp4 ! qtdemux ! fakesink`; records buffers, logs `segment`; downgrades `event::eos-has-wrong-seqnum` to ignore.
- **Dependencies:** Edit-list sample media; `qtdemux` pull-mode path.
- **Integration role:** Known-issue-tolerant regression for legacy/edge EOS seqnum behavior while still checking main flow.
- **Risks:** Ignoring EOS seqnum may hide related regressions; narrow event logging scope.
- **Study notes:** Demonstrates intentional issue-severity customization in validate config.

### `qtdemux_ibpibp_non_frag_push.default.validatetest`
- **Purpose:** Push-mode variant of IBP non-fragment test, specifically ensuring EOS originates from `qtdemux` path.
- **Important symbols/config:** `appsrc ! qtdemux ! fakesink`; logs `segment` and `eos`; same EOS seqnum issue downgraded; single `appsrc-push` of whole file.
- **Dependencies:** `appsrc` push semantics and demux EOS generation behavior.
- **Integration role:** Complements pull-mode test to compare EOS/event behavior across input modes.
- **Risks:** Comment indicates deliberate no-EOS from appsrc; if source behavior changes, test intent may break.
- **Study notes:** Clear example where transport mode is part of the functional assertion.

### `qtdemux_reverse_playback_full_gop.reverse_playback_full_gop.validatetest`
- **Purpose:** Validate reverse seek over a bounded time window in H.264 stream, with parser output monitored.
- **Important symbols/config:** `reverse-playback=true`, `seek=true`; pipeline `... ! qtdemux ! h264parse name=parse ! fakesink`; include `default-seek-flags.scenario`; reverse seek from `start=5.0` to `stop=10.0`.
- **Dependencies:** `h264parse`, included scenario file for seek flags, demux reverse GOP handling.
- **Integration role:** Targets full-GOP reverse traversal and parser-facing buffer flow correctness.
- **Risks:** External include can change behavior indirectly; no explicit `wait`/terminal assertion shown in snippet.
- **Study notes:** Important for understanding shared seek-flag policy via scenario includes.

### `qtdemux_seek_past_end.default.validatetest`
- **Purpose:** Probe seek behavior when seeking to a start time likely past media end (`start=30.0`).
- **Important symbols/config:** `seek=true`, `rate=1.0`, `flags="flush"`; pipeline constrains pad caps to `audio/x-raw` after `qtdemux` then `fakesink`.
- **Dependencies:** Raw H264 MP4 sample, caps negotiation behavior, demux seek handling.
- **Integration role:** Edge-case robustness check for out-of-range seek requests.
- **Risks:** Metadata includes `reverse-playback=true` but actual seek rate is forward; this mismatch may confuse intent/readers.
- **Study notes:** Worth verifying whether capsfilter (`audio/x-raw`) is intentional for negative-path behavior or a fixture quirk.

### `qtdemux_tfdt_per_segment_not_per_fragment_pull.validatetest`
- **Purpose:** Validate pull-mode MP4 demux on a DASH-init style file with tfdt-per-segment timing.
- **Important symbols/config:** `filesrc ... dashinit.mp4 ! qtdemux name=d d.video_0 ! queue ! fakesink`; validateflow string macro form `"$(validateflow), ..."` logs `segment,eos`.
- **Dependencies:** MP4 test asset, `qtdemux` video pad exposure, queue and fakesink.
- **Integration role:** MP4-only counterpart to DASH-manifest test, isolating qtdemux timing interpretation.
- **Risks:** String-based config macro style is less explicit and can be typo-prone; single-pad validation only.
- **Study notes:** Compare against push variant to detect input scheduling sensitivity.

### `qtdemux_tfdt_per_segment_not_per_fragment_push.validatetest`
- **Purpose:** Push-mode equivalent of tfdt-per-segment test using `pushfilesrc`.
- **Important symbols/config:** Same downstream chain as pull test, source switched to `pushfilesrc`; logs `segment,eos` on video sink pad.
- **Dependencies:** `pushfilesrc` plugin availability and push scheduling behavior.
- **Integration role:** Ensures qtdemux correctness is consistent across pull vs push source modes for this timing edge case.
- **Risks:** Source-mode differences may produce timing/order variance not deeply asserted beyond events.
- **Study notes:** Useful A/B with pull test for bisecting mode-specific regressions.

### `qtdemux_vtt_subtitles.play.validatetest`
- **Purpose:** Verify extraction/flow of VTT subtitle track from MP4 container.
- **Important symbols/config:** `filesrc ... counting-vtt.mp4 ! qtdemux ! application/x-subtitle-vtt ! fakesink`; validateflow on `sink:sink` with `buffers-checksum=raw-text`.
- **Dependencies:** Subtitle-capable `qtdemux`, correct capsfiltering to VTT, subtitle sample asset.
- **Integration role:** Subtitle-path regression coverage, including text payload checksum strategy.
- **Risks:** Raw-text checksums can be sensitive to formatting changes (line endings/normalization).
- **Study notes:** Good reference for non-binary checksum mode in validateflow.

### `redirect.play_15s.validatetest`
- **Purpose:** Validate handling of MP4 redirection behavior through `playbin` over `pushfile://` URI, during 15s playback scenario.
- **Important symbols/config:** `playbin` with explicit video/audio sinks; two validateflow probes on `qtdemux0:sink` and `qtdemux1:sink`; `scenario=play_15s`.
- **Dependencies:** URI handler for `pushfile://`, redirect-capable media sample, demux instantiation behavior under redirect.
- **Integration role:** Checks that redirect leads to expected demux topology transitions (multiple demux sink pads/elements observed).
- **Risks:** Hardcoded demux instance names (`qtdemux0/1`) can break with pipeline construction changes.
- **Study notes:** Distinct from direct file tests because it validates redirect-induced pipeline evolution.

