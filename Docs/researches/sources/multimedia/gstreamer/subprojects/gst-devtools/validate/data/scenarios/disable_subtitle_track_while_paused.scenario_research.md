# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/validate/data/scenarios/disable_subtitle_track_while_paused.scenario

Source group: `group-023757-9dc6aa153375`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `adaptive_video_framerate.scenario`
- **Purpose:** Validate adaptive playback under runtime framerate restrictions.
- **Key symbols/config:** `set-restriction` at 5s (`5/1`) and 10s (`30/1`), then `eos`/`stop` at 15s.
- **Dependencies:** Scenario action parser; caps negotiation support for `video/x-raw`.
- **Integration role:** Baseline adaptive-framerate test case for validate scenario suites.
- **Risks/study notes:** Requires pipeline elements that can renegotiate framerate; failure can indicate caps renegotiation or QoS issues.

### `adaptive_video_framerate_size.scenario`
- **Purpose:** Stress adaptive transitions across both framerate and resolution.
- **Key symbols/config:** Sequential caps restrictions: framerate-only, then `20x20@5fps`, `20x20@30fps`, then `1280x720@30fps`.
- **Dependencies:** Dynamic caps renegotiation, scaler/converter availability.
- **Integration role:** Compound adaptation scenario (size + framerate) to catch renegotiation edge cases.
- **Risks/study notes:** Extreme `20x20` step may expose element assumptions or allocation path bugs.

### `adaptive_video_size.scenario`
- **Purpose:** Validate resolution adaptation during playback.
- **Key symbols/config:** Restrict to `854x480` at 5s, then `1280x720` at 10s.
- **Dependencies:** `video/x-raw` caps negotiation and downstream resize handling.
- **Integration role:** Size-only adaptive coverage.
- **Risks/study notes:** Pipelines lacking flexible converters may fail negotiation.

### `alternate_fast_backward_forward.scenario`
- **Purpose:** Exercise aggressive alternation of trick-mode forward/backward seeks at increasing rates.
- **Key symbols/config:** `rate` switches ±1, ±2, ±4, ±8, ±16, ±32; uses `default_flags` include.
- **Dependencies:** `includes/default-seek-flags.scenario`; reverse playback support; long media (`min-media-duration=470`).
- **Integration role:** High-stress seek-state transition scenario.
- **Risks/study notes:** Dense seek timing around same playback windows can expose race/timestamp discontinuity handling.

### `camerabin_signal.scenario`
- **Purpose:** Verify signal emission path to camerabin pipeline.
- **Key symbols/config:** `emit-signal` to `camerabin0` with `start-capture` at 10s.
- **Dependencies:** Element named `camerabin0` must exist and expose signal.
- **Integration role:** Non-seek control-path validation (signal-driven behavior).
- **Risks/study notes:** Name mismatch or absent signal causes false-negative unrelated to media core.

### `change_state_intensive.scenario`
- **Purpose:** Repeatedly hammer state transitions `PLAYING <-> NULL`.
- **Key symbols/config:** `foreach i=[0,40]` with alternating `set-state`; `handles-states=true`, `ignore-eos=true`.
- **Dependencies:** Scenario `foreach`/`actions` support; robust state machine in pipeline.
- **Integration role:** Lifecycle stability and teardown/reinit stress test.
- **Risks/study notes:** `duration=0` implies purely action-driven flow; potential flakes on slow teardown paths.

### `disable_subtitle_track_while_paused.scenario`
- **Purpose:** Validate subtitle disable operation while paused.
- **Key symbols/config:** `pause`, `switch-track type=text disable=true`, short waits, then resume.
- **Dependencies:** At least 2 subtitle tracks (`min-subtitle-track=2`), preroll support.
- **Integration role:** Track-management behavior in paused state.
- **Risks/study notes:** Timing-sensitive around preroll and paused command processing.

### `fast_backward.scenario`
- **Purpose:** Validate reverse trick-mode at escalating negative rates.
- **Key symbols/config:** Seeks at `-2/-4/-8/-16/-32` with shrinking stop ranges; waits EOS then stops.
- **Dependencies:** `default-seek-flags` include; reverse playback and keyframe handling.
- **Integration role:** Reverse-trick benchmark scenario.
- **Risks/study notes:** Contains probable typo `minfo-media-duration`; parser may ignore unknown field, weakening guard intent.

### `fast_forward.scenario`
- **Purpose:** Validate forward trick-mode seeks with increasing rates.
- **Key symbols/config:** Rates `2..32`; expression-based `playback-time` and stop time; `on-message="eos"`.
- **Dependencies:** Expression evaluator (`min`, variable interpolation), seek flags include.
- **Integration role:** Primary fast-forward behavior coverage.
- **Risks/study notes:** Expression correctness and quoting affect scheduling; short media may collapse timings.

### `force_key_unit.scenario`
- **Purpose:** Test explicit key-unit request event path.
- **Key symbols/config:** `video-request-key-unit` upstream at 1s, `all-header=true`, `count=1`.
- **Dependencies:** Upstream elements must honor force-key-unit request.
- **Integration role:** Encoder/muxer control-event validation.
- **Risks/study notes:** No explicit verification action besides run completion; may need log/assert checks externally.

### `force_rtsp2.scenario`
- **Purpose:** Force RTSP source default protocol version to RTSP 2.0.
- **Key symbols/config:** `set-property` on factory `rtspsrc`, `default-rtsp-version="2-0"`.
- **Dependencies:** `rtspsrc` element and matching property name.
- **Integration role:** Environment override scenario for RTSP-specific runs.
- **Risks/study notes:** Global behavior change in scenario context; property compatibility varies by GStreamer version.

### `full_live_rewind.scenario`
- **Purpose:** Validate full rewind behavior on live-source cache and EOS handling.
- **Key symbols/config:** `live_content_required=true`; wait 5s then seek `rate=-16` to live-cache beginning (`stop_type=end`).
- **Dependencies:** Live pipeline with timeshift/cache support.
- **Integration role:** Live rewind regression coverage.
- **Risks/study notes:** EOS action commented out; pass/fail likely relies on harness timeout/behavioral checks.

### `meson.build`
- **Purpose:** Register/install scenario data and setup dev environment path.
- **Key symbols/config:** `_scenarios` list, `install_data`, `install_subdir` for `includes` and `rtsp_overrides`, `GST_VALIDATE_SCENARIOS_PATH` prepend.
- **Dependencies:** Meson build system; `api_version`; data dir option.
- **Integration role:** Controls which scenario files are packaged and discoverable.
- **Risks/study notes:** Files not listed in `_scenarios` are not installed as top-level scenarios.

### `pause_resume.scenario`
- **Purpose:** Validate pause/resume handling with multiple pause durations.
- **Key symbols/config:** Pauses at 1s/3s/5s, then EOS+stop at 7s.
- **Dependencies:** Reliable clock sync and state transitions.
- **Integration role:** Basic interactive playback state coverage.
- **Risks/study notes:** Overlapping logical playback-time after long pause can reveal timeline accounting issues.

### `play_15s.scenario`
- **Purpose:** Simple fixed-duration playback sanity test.
- **Key symbols/config:** EOS and stop at 15s.
- **Dependencies:** None beyond normal pipeline playback.
- **Integration role:** Smoke test / baseline scenario.
- **Risks/study notes:** Minimal assertions; mainly detects gross playback failure.

### `play_15s_live.scenario`
- **Purpose:** Simple live-content run for 15s.
- **Key symbols/config:** `live_content_required=True`, `wait duration=15`, then `stop`.
- **Dependencies:** Live source input.
- **Integration role:** Live-mode smoke scenario.
- **Risks/study notes:** Not present in shown `meson.build` list, so may not be installed by default.

### `play_5s.scenario`
- **Purpose:** Very short playback baseline.
- **Key symbols/config:** EOS/stop at 5s.
- **Dependencies:** Standard playback path.
- **Integration role:** Quick sanity check.
- **Risks/study notes:** Limited diagnostic depth.

### `reverse_playback.scenario`
- **Purpose:** Single reverse seek from near end-of-media.
- **Key symbols/config:** `rate=-1`, `start=max($(duration)-15,0)`, `stop=$(duration)`.
- **Dependencies:** Reverse playback and seek flags include.
- **Integration role:** Core reverse-playback functional check.
- **Risks/study notes:** Requires valid `duration` variable from harness/media probing.

### `scrub_backward_seeking.scenario`
- **Purpose:** Simulate backward scrubbing while paused, then resume.
- **Key symbols/config:** Pause at start; initial seek near end; repeated `start=position-0.1` up to `min(10, ...)`.
- **Dependencies:** Preroll handling, dynamic `position` references, include flags.
- **Integration role:** UI-like scrub interaction coverage (bounded repeats).
- **Risks/study notes:** Sensitive to precise position updates in paused state.

### `scrub_backward_seeking_full.scenario`
- **Purpose:** Full backward scrub sweep across media (unbounded by `min(10,...)` cap).
- **Key symbols/config:** Same as bounded variant but repeat formula `($(duration)-0.6)/0.1`.
- **Dependencies:** Same as above, with heavier seek count.
- **Integration role:** Stress version of backward scrubbing.
- **Risks/study notes:** Large repeat counts can increase flakiness/timeouts on long media.

### `scrub_forward_seeking.scenario`
- **Purpose:** Simulate forward scrubbing with capped number of steps.
- **Key symbols/config:** Repeated seek `start=position+0.1`, repeat `min(10, ...)`.
- **Dependencies:** Pause/preroll behavior and seek flag include.
- **Integration role:** Forward scrub interaction coverage.
- **Risks/study notes:** Position tracking precision affects determinism.

### `scrub_forward_seeking_full.scenario`
- **Purpose:** Full forward scrub sweep without the repeat cap.
- **Key symbols/config:** Repeat `($(duration)-0.5)/0.1`.
- **Dependencies:** Same as scrub-forward, but higher load.
- **Integration role:** Stress scrub-forward scenario.
- **Risks/study notes:** Runtime scales with media length; possible long execution.

### `seek_backward.scenario`
- **Purpose:** Stepwise seeks intended to move playback start points backward progression-wise.
- **Key symbols/config:** Three seeks with computed playback-time/start expressions; stop at last computed point.
- **Dependencies:** Include flags and expression parser.
- **Integration role:** Deterministic multi-seek progression test.
- **Risks/study notes:** `rate=1.0` despite “backward” name; behavior validates seek target ordering more than reverse rate.

### `seek_end_live.scenario`
- **Purpose:** Exercise end-relative seeks on live streams (back, return to live, reverse from end, simple end seek).
- **Key symbols/config:** `start_type=end`, `stop_type=end/none`, both positive and negative rate cases, repeated waits.
- **Dependencies:** Live source with end-relative seek support.
- **Integration role:** Comprehensive live end-seek behavior regression.
- **Risks/study notes:** File header notes FIXME rename; not in shown install list, so may be non-default/manual.

### `seek_forward.scenario`
- **Purpose:** Multi-step forward seeks with expression-based scheduling.
- **Key symbols/config:** Three named forward seeks; final stop on EOS or computed time.
- **Dependencies:** `default-seek-flags` include; variable math.
- **Integration role:** Standard forward seek scenario.
- **Risks/study notes:** Some formulas use large constants; on short media expressions clamp behavior becomes critical.

### `seek_forward_backward.scenario`
- **Purpose:** Alternate forward/backward seek targets to test timeline discontinuity handling.
- **Key symbols/config:** Eight seeks, mixed playback-time ordering and one explicit `stop=10.0` terminal seek.
- **Dependencies:** Include flags and robust seek event handling.
- **Integration role:** Complex mixed-direction seek regression.
- **Risks/study notes:** Non-monotonic playback-time scheduling can expose ordering semantics in scenario engine.

### `seek_with_stop.scenario`
- **Purpose:** Verify seek operation with explicit stop position.
- **Key symbols/config:** Seek at 1s with `stop=min(5.0, duration-1.0)`.
- **Dependencies:** Seek-flag include and duration variable.
- **Integration role:** Stop-bound seek coverage.
- **Risks/study notes:** Uses `need_clock_sync` (underscore) vs common `need-clock-sync`; may be ignored if key is strict.

### `simple_seeks.scenario`
- **Purpose:** Minimal three-seek scenario (forward, back to zero, bounded segment seek).
- **Key symbols/config:** Seeks at 1s, 3s, then 1s with `stop=3.0`.
- **Dependencies:** Include flags and basic seek support.
- **Integration role:** Foundational seek behavior sanity test.
- **Risks/study notes:** No explicit stop/eos action; completion behavior depends on harness defaults.

### `switch_audio_track.scenario`
- **Purpose:** Switch to next audio track during playback.
- **Key symbols/config:** Requires `min-audio-track=2`; switch at 5s with `index=(string)+1`.
- **Dependencies:** Multiple audio tracks and track-switch support.
- **Integration role:** Runtime audio track-selection coverage.
- **Risks/study notes:** Index expression depends on current-track semantics in harness.

### `switch_audio_track_while_paused.scenario`
- **Purpose:** Validate audio track switch while paused.
- **Key symbols/config:** Pause at 1s, visible waits, switch track, resume, stop at 5s.
- **Dependencies:** Preroll + clock sync, at least 2 audio tracks.
- **Integration role:** Paused-state track control coverage.
- **Risks/study notes:** Human-observation waits imply timing slack; still sensitive to pause completion timing.

### `switch_set_external_subtitle.scenario`
- **Purpose:** Declare requirement for external subtitle file during subtitle-switch-oriented testing.
- **Key symbols/config:** `needs-ext-file="subtitles/%s.1.srt:subtitles/%s.1.srt"`.
- **Dependencies:** External subtitle assets at expected path/pattern.
- **Integration role:** Input precondition scenario fragment.
- **Risks/study notes:** No actions besides description; likely a helper/placeholder and not in shown install list.

### `switch_subtitle_track.scenario`
- **Purpose:** Switch subtitle track during active playback.
- **Key symbols/config:** `min-subtitle-track=2`; switch text track at 1s; stop at 5s.
- **Dependencies:** Multi-subtitle media and text track switching.
- **Integration role:** Runtime subtitle-selection check.
- **Risks/study notes:** Clock sync required; short duration can hide delayed subtitle pipeline updates.

### `switch_subtitle_track_while_paused.scenario`
- **Purpose:** Switch subtitle track while paused, then resume.
- **Key symbols/config:** `pause` then `switch-track type=text index=(string)+1`; waits around switch.
- **Dependencies:** `handles-states=true`, preroll, min subtitle tracks.
- **Integration role:** Paused subtitle-control regression case.
- **Risks/study notes:** Similar timing sensitivity as paused audio switch.

### `trick_mode_seeks.scenario`
- **Purpose:** Run trickmode-key-unit fast-forward seeks and return to normal playback.
- **Key symbols/config:** Rates `2..32` with `flags=flush+trickmode-key-units`; final rate `1.0` seek.
- **Dependencies:** Video track presence (`min-video-track=1`) and trickmode support.
- **Integration role:** Explicit trickmode flag behavior coverage.
- **Risks/study notes:** Not listed in shown `meson.build`, so may not be installed by default.

### `update_start.scenario`
- **Purpose:** Validate seek with explicit `start_type=set` update semantics.
- **Key symbols/config:** At 2s, set start to 5s; `stop_type=none`.
- **Dependencies:** Include flags and seek type semantics in parser/core.
- **Integration role:** API-semantics check for partial seek parameter updates.
- **Risks/study notes:** No stop/eos action; relies on harness lifecycle defaults.

### `update_stop.scenario`
- **Purpose:** Validate seek with explicit `stop_type=set`.
- **Key symbols/config:** Duplicate `description` lines, one with `duration=15`; seek at 5s with stop=10.
- **Dependencies:** Include flags; parser behavior for repeated `description`.
- **Integration role:** Complementary test to `update_start` for stop updates.
- **Risks/study notes:** Duplicate `description` may override/merge depending on parser rules; worth verifying intended metadata resolution.

