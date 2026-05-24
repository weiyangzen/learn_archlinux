# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/check_video_track_restriction_scale_with_keyframes.scenario

Source group: `group-024000-a97f13650d7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/check-clip-positioning.validatetest`
- **Purpose:** Regression check that a CLI-created clip (`+test-clip` with `time-overlay`) keeps default geometry fields unset (`width=0`, `height=0`).
- **Key symbols/config:** `meta.tool=ges-launch`, `handles-states=true`, fixed video caps `640x360@10 I420`, named clip `clip`.
- **Dependencies:** GES validate scenario engine, `ges-launch-$(gst_api_version)`, compositor/video test infrastructure, environment-provided `$(videosink)`.
- **Integration role:** Verifies CLI argument parsing to clip/source properties before explicit sizing logic applies.
- **Risks:** Default-property behavior can change if source auto-sizing semantics change; caps/sink negotiation differences may hide regressions.
- **Study notes:** `check-child-properties` here is about raw child property state, not rendered output correctness.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/check-zorder.validatetest`
- **Purpose:** Tests static and animated `zorder` behavior for overlapping clips in compositor.
- **Key symbols/config:** Two `GESTestClip`s (`c0`, `c1`), manual `zorder` set/check, control bindings on `zorder`, keyframes at `0.0` and `1.0`, compositor pad property checks.
- **Dependencies:** GES control-source/keyframe system, `gessmartmixer0-compositor`, deterministic timing via `crank-clock`.
- **Integration role:** Ensures clip-level `zorder` maps to compositor sink pad `::zorder`, including during control interpolation.
- **Risks:** Pad index assumptions (`sink_0`, `sink_1`) and integer interpolation/rounding can make this brittle across compositor/internal changes.
- **Study notes:** The post-keyframe checks focus on effective compositor values, not just clip metadata.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/check_edit_in_frames.scenario`
- **Purpose:** Validates frame-based edit operations (`fN`, `source-frame`) and frame/time conversion correctness.
- **Key symbols/config:** `add-clip` with `start=f0`, `inpoint=f30`, `duration=f60`; `edit` with `position` and `edit_trim`; later `set-track-restriction-caps ... framerate=60/1`.
- **Dependencies:** Scenario parser support for frame literals, timeline framerate handling, edit-mode edge semantics.
- **Integration role:** Guards against regressions when timeline framerate changes after initial clip setup.
- **Risks:** Off-by-one/rounding issues at frame boundaries; semantics differ between timeline frames (`position=fN`) and media frames (`source-frame`).
- **Study notes:** Comments document intended math and are part of the test oracle.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/check_edit_in_frames_with_framerate_mismatch.scenario`
- **Purpose:** Checks editing by `source-frame` when source framerate (120 fps) differs from timeline/output behavior.
- **Key symbols/config:** `GESSourceClip` asset `"time-overlay,framerate=120/1"`, `inpoint=f100`, `time-mode=time-code`, `check-last-sample ... timecode-frame-number=...`.
- **Dependencies:** Timecode-aware source, frame-to-time conversion in edit logic, fake sink path with mixing disabled.
- **Integration role:** Confirms source-frame trims update visible timecode/sample and clip start consistently under mismatch.
- **Risks:** High sensitivity to conversion rules and whether edits are interpreted in source vs timeline domain.
- **Study notes:** `check-last-sample` validates observable decoded frame metadata, not only GES object properties.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/check_keyframes_in_compositor_two_sources.validatetest`
- **Purpose:** End-to-end validation of animated `posx/posy` on two clips, including inpoint-offset keyframes, seek, and post-edit behavior.
- **Key symbols/config:** Control sources for both clips, c0 inpoint-aware keyframes (`2.0/3.0/4.0`), compositor sink property checks at multiple clock steps, expected nondeterministic checksum mismatches.
- **Dependencies:** GES keyframe/control engine, compositor pad property projection, gst-validate flow checker.
- **Integration role:** High-value integration test for animation timeline mapping + playback/seek consistency.
- **Risks:** Known blending non-determinism (`expected-issues`), sink pad renumbering after seek (`sink_3`, `sink_4`), timing fragility.
- **Study notes:** Explicitly documents accepted flaky checksum patterns while still asserting positional correctness.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/check_layer_activness_gaps.scenario`
- **Purpose:** Verifies per-track layer activation toggles produce gap sources (black/silence) on deactivated tracks.
- **Key symbols/config:** `set-layer-active` scoped by `tracks={gesvideotrack0}` / `tracks={gesaudiotrack0}`, property checks on `videotestsrc.pattern` and `audiotestsrc.wave`.
- **Dependencies:** Layer activation API, gap source substitution, disabled mixing with fake sinks.
- **Integration role:** Ensures selective muting of layer contribution per track type works without removing clips.
- **Risks:** Factory/property-name assumptions (`videotestsrc`, `audiotestsrc`) may break if internals change.
- **Study notes:** Useful for understanding GES gap materialization behavior, not just mute state flags.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/check_video_track_restriction_scale.scenario`
- **Purpose:** Tests clip geometry scaling when video track restriction caps change, including aspect-ratio preservation and precision retention.
- **Key symbols/config:** Repeated `set-track-restriction-caps`, `set-child-properties` for width/height/posx/posy, checks across up/down scaling and negative positions.
- **Dependencies:** Video source natural-size logic, track restriction scaler, property transform persistence.
- **Integration role:** Regression coverage for timeline-wide caps changes interacting with per-clip transforms.
- **Risks:** Rounding/truncation artifacts (small sizes/negative coords), zero-dimension edge cases, precision drift across multiple rescale cycles.
- **Study notes:** Final “go back to previous size” assertion is specifically a precision-regression guard.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/check_video_track_restriction_scale_with_keyframes.scenario`
- **Purpose:** Ensures keyframed size animation is correctly remapped after track caps scaling.
- **Key symbols/config:** Control bindings on `videotestsource0.width/height`, keyframes at `0.0/0.5/1.0`, then caps switch from `1280x720` to `1920x1080` with proportional expectations.
- **Dependencies:** Control interpolation, child property evaluation at time (`at-time=`), restriction-cap scaling engine.
- **Integration role:** Bridges two systems: animated property values and global caps transform.
- **Risks:** Mixed binding modes (`direct-absolute` vs `direct`) and unusual numeric encoding for height keyframes can be subtle and brittle.
- **Study notes:** Good reference for expected proportional scaling of animated geometry under resolution changes.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/complex_effect_bin_desc.validatetest`
- **Purpose:** Validates that a clip can host a complex effect bin description that requests compositor pads internally.
- **Key symbols/config:** `container-add-child` with `GESEffect` asset string: `videotestsrc ... ! compositor sink_0::xpos=320 ... zorder=500`.
- **Dependencies:** GES effect-container API, gst-launch-style bin parsing, dynamic/requested pad handling.
- **Integration role:** Integration test for effect graph embedding with internal source + compositor in clip context.
- **Risks:** Pipeline-string fragility; request-pad naming/order changes can break behavior.
- **Study notes:** Uses checksum flow validation rather than explicit property checks, emphasizing rendered output stability.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/edit_while_seeked_with_stop.validatetest`
- **Purpose:** Regression test for editing clip bounds while playback is under bounded seek (`start/stop`) segments.
- **Key symbols/config:** Sequential clips (`c0`, `c1`), repeated `seek ... stop=...`, `edit ... edge=end edit-mode=trim`, clock cranks with expected elapsed time, EOS position checks.
- **Dependencies:** Segment seek handling, live timeline edit commit behavior, clock-driven test harness.
- **Integration role:** Confirms timeline edits do not corrupt stop-boundary EOS semantics.
- **Risks:** Timing-sensitive/flaky; relies on special 1ns clip behavior (`expected-position=1500000001`) that may change with internals.
- **Study notes:** Demonstrates interaction between edit commits and currently active segment playback constraints.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/seek_with_stop.check_clock_sync.validatetest`
- **Purpose:** Focused clock-sync test for a single bounded seek to `0.5s`.
- **Key symbols/config:** Play, seek with `accurate+flush`, controlled `crank-clock` steps, EOS position assertion.
- **Dependencies:** Clock stepping harness, segment playback termination, time-overlay clips.
- **Integration role:** Minimal sanity check for expected buffer cadence and EOS at stop time.
- **Risks:** Buffer-count assumptions (`4 remaining buffers + eos`) can vary with pipeline scheduling changes.
- **Study notes:** Useful baseline when debugging more complex stop-seek/edit tests.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/seek_with_stop.validatetest`
- **Purpose:** End-to-end multi-seek-with-stop behavior for both video and audio with EOS-triggered chaining.
- **Key symbols/config:** Sync-disabled sinks, validateflow on both pads, initial pause, `seek` commands gated by `on-message=eos`.
- **Dependencies:** EOS event sequencing, asynchronous control flow in scenario runner, dual-stream handling.
- **Integration role:** Ensures repeated segment seeks can be chained reliably in real playback graph.
- **Risks:** Event-order races (EOS timing) and potential nondeterminism across systems.
- **Study notes:** `ignore-eos=true` plus explicit EOS-driven actions is central to this scenario’s control model.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/scenarios/set-layer-on-command-line.validatetest`
- **Purpose:** Verifies command-line clip creation with `layer=` assigns correct `layer::priority`.
- **Key symbols/config:** Two `+test-clip` entries (`blue`, `green`) with `layer=0/1`; `check-ges-properties` on layer priority.
- **Dependencies:** ges-launch CLI parsing and layer creation/assignment path.
- **Integration role:** Quick regression guard for CLI-to-GES layer mapping.
- **Risks:** Low complexity; mainly sensitive to argument parser/regression in property naming.
- **Study notes:** Small but important smoke test for scripted pipeline authoring workflows.

