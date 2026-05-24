# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/streamsynchronizer.c

Source group: `group-024834-e20d17159b5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `playbin-complex.c`
- **Purpose:** Stress-tests `playbin` behavior on complex stream layouts using synthetic in-test elements (custom URI source, demuxer, sinks, fake decoders/sinks).
- **Important symbols/config:**
  - `NBUFFERS=100` controls deterministic EOS.
  - `GstCapsSrc` (`caps:` URI) emits buffers with caps parsed from URI.
  - `GstCodecDemuxer` maps container caps fields `stream0/stream1` to dynamic src pads (`none/raw/compressed` audio/video).
  - `GstAudioCodecSink`/`GstVideoCodecSink` classify incoming caps and count raw vs compressed buffers.
  - `faketheoradec1/2`, `fakevideosink1/2` validate decoder/sink autoplug combinations and caps-feature preference (`memory:FakeMem`).
- **Dependencies:** `playbin`, registry-based element registration/ranking, `gst-check`, audio/video base classes.
- **Integration role:** Regression net for playbin stream selection, sink assignment, demux routing, combiner property handling, and feature-aware autoplugging.
- **Risks:** Heavy reliance on element rank and plugin availability; many `gst_bus_poll(..., -1)` waits can hang if pipeline stalls; stream-switch tests are disabled (`#if 0`) due race/activation issues.
- **Study notes:** This file is effectively a miniature fake media ecosystem; useful for understanding playbin’s decision logic without external media complexity.

## `playbin.c`
- **Purpose:** Core playbin behavior tests (URI/current-URI semantics, sink usage, missing-plugin/error paths, refcount/signal behavior).
- **Important symbols/config:**
  - Custom URI sources: `redvideo://` (`GstRedVideoSrc`) and `codec://` (`GstCodecSrc`).
  - Tests validate message ordering/details for missing plugins (`urisource`, `decoder`), and expected warning/error domains/codes.
  - `test_source_setup` and `test_element_setup` verify signal contracts and observed internal elements.
- **Dependencies:** `playbin`, `uridecodebin` internals, bus messaging contracts, `gst-check`.
- **Integration role:** Protects API-level contracts apps depend on: URI lifecycle, sink activation rules, signal hooks, and diagnosable failures.
- **Risks:** Assertions on internal autoplugged element names are somewhat brittle to pipeline-internal changes; deprecated GLib API suppression (`GValueArray`) indicates technical debt.
- **Study notes:** Good reference for how playbin distinguishes fatal primary-media failures vs non-fatal suburi failures.

## `playsink.c`
- **Purpose:** Verifies `playsink` can operate with an application-supplied audio sink bin that already contains a `volume` element.
- **Important symbols/config:** `test_volume_in_sink` builds `audiotestsrc -> playsink(audio-sink=bin(volume->fakesink))`, expects EOS without errors.
- **Dependencies:** `playsink`, `volume`, `audiotestsrc`, ghost-pad wiring.
- **Integration role:** Guards custom sink-bin compatibility in real app embedding scenarios.
- **Risks:** Very narrow coverage (single happy path).
- **Study notes:** Minimal but useful to confirm `playsink` doesn’t break precomposed sink graphs.

## `rawaudioparse.c`
- **Purpose:** Validates `rawaudioparse` framing, timestamp/duration derivation, channel mapping, config switching, and caps-change handling.
- **Important symbols/config:**
  - Stereo S16 fixtures (`NUM_TEST_SAMPLES=512`, `TEST_SAMPLE_RATE=40000`).
  - `setup_rawaudioparse()` toggles property-driven vs sink-caps-driven configuration.
  - `push_data_and_check_output()` validates output count/size/PTS/duration and sample values.
  - Tests: unaligned input, swapped channels, `use-sink-caps` runtime switch, new caps event handling.
- **Dependencies:** `rawaudioparse`, `GstAdapter`, audio caps/info APIs, `gst-check`.
- **Integration role:** Ensures parser behavior is stable for byte-stream inputs and dynamic format/control changes.
- **Risks:** Sample-validation loop appears suspicious (`for (c = 0; i < NUM_TEST_CHANNELS; ++i)`), which could weaken correctness checking if present in real source.
- **Study notes:** Strong example of parser verification via deterministic synthetic PCM payloads.

## `rawvideoparse.c`
- **Purpose:** Tests `rawvideoparse` for frame extraction, stride/offset handling, timing behavior, config switching, and EOS behavior with partial trailing data.
- **Important symbols/config:**
  - 8x8 Y444 synthetic pattern with explicit per-plane layout contexts:
    - `properties_ctx` (custom stride/padding/frame-size),
    - `sinkcaps_ctx` (tight packing).
  - `check_test_pattern()` detects stride/offset mistakes via sentinel pixels.
  - Tests cover unaligned pushes, `use-sink-caps` switch, no-framerate mode, computed/custom plane strides, caps framerate changes, incomplete final buffer.
- **Dependencies:** `rawvideoparse`, `GstAdapter`, video caps/info/value-array APIs.
- **Integration role:** Protects parser correctness under nontrivial memory layouts and dynamic negotiation.
- **Risks:** High global-state complexity (`rawvideoparse`, global pads, shared `buffers`) can make failures harder to localize.
- **Study notes:** Excellent for understanding how parser output size can differ from declared input frame-size due to padding semantics.

## `streamsynchronizer.c`
- **Purpose:** Validates `streamsynchronizer` event/buffer forwarding and segment-base adjustment across stream restarts.
- **Important symbols/config:**
  - Custom sink/event handlers compare pushed objects against an expected GList.
  - `test_basic` sends stream-start + segment + 10 buffers, then new stream-start + segment + 10 buffers; expects second segment `base=10s`.
  - Uses request pad `sink_%u` and internal-link discovery for matching src pad.
- **Dependencies:** `streamsynchronizer`, pad request/linking, segment semantics, GLib threading primitives.
- **Integration role:** Regression test for timeline continuity logic when stream epochs change.
- **Risks:** Thread/cond synchronization can be flaky under stress; only a constrained scenario is covered.
- **Study notes:** Clear demonstration of how segment base should carry accumulated playback time.

## `subparse.c`
- **Purpose:** Broad format-compatibility suite for `subparse` (SRT, WebVTT, TMPlayer variants, MicroDVD, MPL2, SubViewer(1/2), DKS, SAMI, LRC).
- **Important symbols/config:**
  - Large `SubParseInputChunk` fixtures encode expected output text and timing.
  - Helper paths: `test_srt_do_test`, `test_vtt_do_test`, `do_test`.
  - Validates markup sanitization/repair, entity handling, timestamp parsing tolerance, caps format (`utf8` vs `pango-markup`), and raw subtitle conversion via `GstHarness`.
- **Dependencies:** `subparse`, `gst-check`, `gstharness`, subtitle parser internals.
- **Integration role:** Critical compatibility net for real-world subtitle messiness.
- **Risks:** Inputs are mostly line/chunk-aligned; TODO notes missing randomized chunk-boundary fuzzing.
- **Study notes:** Rich corpus of edge cases; high-value file for parser behavior reference.

## `textoverlay.c`
- **Purpose:** Tests textoverlay rendering and synchronization behavior with manual pad-level control.
- **Important symbols/config:**
  - Custom setup for `video_sink`/`text_sink` pad injection.
  - `buffer_is_all_black()` used as proxy for “no rendered text”.
  - Allocation-query path (`sink_query_handler`) to negotiate `GST_VIDEO_OVERLAY_COMPOSITION_META`.
  - Feature/caps variants test passthrough vs in-place rendering/meta attachment.
  - Concurrency tests cover waiting for text, segment updates unblocking, continuity over timed text buffers, shutdown during wait.
- **Dependencies:** `textoverlay`, video overlay composition meta, pad/query APIs, GLib threads.
- **Integration role:** Ensures robust AV/text synchronization and rendering strategy across caps-feature negotiation modes.
- **Risks:** Sleep-based thread timing (`g_usleep`) may be timing-sensitive; black-pixel check only inspects luma plane.
- **Study notes:** Best source here for understanding textoverlay’s “wait vs render vs pass-through” decision boundaries.

## `theoradec.c`
- **Purpose:** Regression test for `theoradec` allocation negotiation robustness.
- **Important symbols/config:**
  - Downstream query probe injects an already-active named video pool (`theora-test-pool`) plus video/crop metas.
  - Pipeline: `filesrc -> oggdemux -> theoradec -> fakesink`; dynamic demux pad linking.
- **Dependencies:** `theoradec`, `oggdemux`, test media (`theora.ogg`), video buffer pool APIs.
- **Integration role:** Catches failures in `decide_allocation` path when downstream pool config cannot be reconfigured.
- **Risks:** Depends on fixture media and plugin availability; single-path test.
- **Study notes:** Focused test for a subtle allocator contract edge case.

## `urisourcebin.c`
- **Purpose:** Property-level smoke tests for `urisourcebin` stats and watermark controls.
- **Important symbols/config:**
  - `statistics` structure expected as `application/x-urisourcebin-stats` with six zeroed fields at init.
  - `low-watermark` / `high-watermark` set-get verification.
- **Dependencies:** `urisourcebin` factory and property interface.
- **Integration role:** Guards initial telemetry contract and basic buffering-threshold configurability.
- **Risks:** No runtime streaming behavior validation.
- **Study notes:** Lightweight API-contract checks rather than pipeline behavior tests.

## `videoconvert.c`
- **Purpose:** Validates videoconvert format exposure completeness and interlaced-alternate negotiation rules.
- **Important symbols/config:**
  - `check_pad_template()` ensures advertised raw formats cover all `GstVideoFormat` values (except explicitly skipped `DMA_DRM`).
  - `test_negotiate_alternate` uses `GstHarness` to verify `interlace-mode=alternate` requires matching `format:Interlaced` caps feature on both sides.
- **Dependencies:** `videoconvert`, video format enums/caps, `gstharness`.
- **Integration role:** Prevents silent format support regressions and malformed interlaced negotiation acceptance.
- **Risks:** Template test intentionally brittle to upstream enum/template changes (must be updated when formats evolve); uses `g_error` hard-fail semantics.
- **Study notes:** Good guardrail tests for capability surface and strict caps-feature negotiation behavior.

