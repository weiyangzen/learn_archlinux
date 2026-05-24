# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/nle/nlecomposition.c

Source group: `group-023998-8bc9370a020a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/nle/common.c`
- **Purpose:** Shared test helpers for NLE check suites: pipeline/bus polling, segment verification, probe callbacks, test element constructors (`nlesource`, `nleoperation`), commit synchronization, and cleanup.
- **Important symbols/config:** `poll_the_bus`, `sinkpad_probe` (+ event/buffer subprobes), `compare_segments`, `segment_new`, `copy_segment_list`, `commit_and_wait`, `nle_composition_add/remove`; `CollectStructure.expected_segments/expected_base/gotsegment` drives segment assertions.
- **Dependencies:** GStreamer core/check API, GES/NLE element properties (`start`, `duration`, `inpoint`, `priority`, `expandable`), GLib `GList`, `GMutex`, `GCond`, signal `"commit"`/`"commited"`.
- **Integration role:** Central contract layer used by all NLE tests to create deterministic timelines and validate downstream segment behavior across state cycles and seeks.
- **Risks:** Static global mutex/cond shared across tests; assumes `"commited"` signal always arrives (possible hang); strict float equality on segment rate; memory ownership around expected segment lists must be consistent with `keep_expected_segments`.
- **Study notes:** Understand `expected_base` accumulation and how `gst_segment_to_running_time` is used; inspect why test logic rejects `SEGMENT_START/DONE` bus messages by design.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/nle/common.h`
- **Purpose:** Common test header defining assertion macros, expected data structures, and helper prototypes.
- **Important symbols/config:** Macros `fail_error_message`, `check_start_stop_duration`, `check_state_simple`; structs `Segment` and `CollectStructure`; function declarations for all shared helpers.
- **Dependencies:** `gst/check/gstcheck.h`, `ges/ges.h`; Check-style assertions (`fail_if`, `fail_unless`).
- **Integration role:** Shared ABI for all files in this test subtree; keeps test logic consistent and reduces duplication.
- **Risks:** Macro-heavy style can obscure control flow and evaluate arguments in-place; typo-coupled signal/property names are unchecked at compile time.
- **Study notes:** Track where `CollectStructure.keep_expected_segments` is toggled (notably seek tests) since it changes list lifecycle and assertion semantics.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/nle/complex.c`
- **Purpose:** End-to-end composition behavior tests for multi-source layouts, default/expandable sources, renegotiation, bin-wrapped sources, and overlap priority cases.
- **Important symbols/config:** Local `fill_pipeline_and_check` performs two playback passes (READY->PLAYING replay), optional expected error-domain handling; test cases define topology by explicit start/duration/priority and expected segment lists.
- **Dependencies:** `common.h` helpers, `nlecomposition`, fake sinks, bus polling, pad probes; conditional behavior via expected `GST_STREAM_ERROR` in some scenarios.
- **Integration role:** Validates complex timeline stacking and recomposition correctness after add/remove/commit operations.
- **Risks:** Repeated manual bus loops increase maintenance drift; expected error-domain matching is narrow (`comp == message src` + domain only); topology comments and assertions can diverge from engine behavior over time.
- **Study notes:** Compare `test_one_default_another` vs `test_one_expandable_another` to understand default-source expansion semantics.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/nle/nlecomposition.c`
- **Purpose:** Focused `nlecomposition` lifecycle and robustness tests: object mutation while paused, removal edge-cases, disposal during commit, nested compositions, and optional audiomixer path.
- **Important symbols/config:** `on_source1_pad_event_cb` counts upstream seeks; `create_nested_source` builds recursive composition-in-source chains; tests around seek position clamping after removing last object.
- **Dependencies:** `common.h`, GStreamer state/seek/query APIs, `gst_parse_bin_from_description`, optional registry feature `"audiomixer"`.
- **Integration role:** Guards timeline integrity when topology mutates dynamically and when nesting introduces translation/propagation complexity.
- **Risks:** Global `seek_events` is incremented but not asserted in shown code; nested construction relies on parse strings and naming conventions; state transitions depend on asynchronous bus timing.
- **Study notes:** `test_remove_last_object` is key for understanding how composition duration and current position are reconciled after clip removal.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/nle/nleoperation.c`
- **Purpose:** Tests operation-layer stacking (`nleoperation`) over sources, including priority pyramids, expandable operations, and compositor-based complex overlaps.
- **Important symbols/config:** Local `fill_pipeline_and_check` mirrors replay-validation pattern; `new_operation` helper used with `identity`/`compositor`; feature-gated tests for compositor availability.
- **Dependencies:** `common.h`, `nlecomposition`, `nleoperation`, compositor feature check (`>=0.11.0`).
- **Integration role:** Ensures operation objects alter composition boundaries/segment slicing as intended without breaking playback determinism.
- **Risks:** Segment expectations in complex tests are non-intuitive (e.g., repeated `start=0` windows) and brittle against implementation refinements; duplicated harness logic with other files.
- **Study notes:** Contrast `test_pyramid_operations2` and `_expandable` to see how expandable operation duration is rewritten at commit time.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/nle/nlesource.c`
- **Purpose:** Basic `nlesource`-level validation with direct and bin-wrapped videotest sources.
- **Important symbols/config:** Two tests, but `test_simple_videotestsrc` is disabled (`if (0)`), leaving `test_videotestsrc_in_bin` active; segment expectation verified via common sink probe.
- **Dependencies:** `common.h`, `fakevideosink`, optional `alpha` element path in `videotest_in_bin_nle_src`.
- **Integration role:** Smoke test for source encapsulation and segment emission ordering before broader composition tests.
- **Risks:** Disabled core test reduces coverage; one path early-returns if `alpha` missing, silently shrinking test signal in minimal environments.
- **Study notes:** Re-enable first test to restore baseline source-only coverage if environment stability permits.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/nle/seek.c`
- **Purpose:** Seek behavior validation across simple and operation-complex timelines, including expected seek failures at bounds.
- **Important symbols/config:** `SeekInfo` (`position/start/stop/expect_failure`), local `fill_pipeline_and_check` that drives iterative seeks on `ASYNC_DONE`; `keep_expected_segments=TRUE` because expectations are replaced per seek.
- **Dependencies:** `common.h`, `gst_element_seek_simple`, compositor/videomixer feature probing (`compositor_element`), late init pattern (`atexit(ges_deinit)`).
- **Integration role:** Verifies timeline-to-media mapping under seeks, including inpoint translation and non-linear operation windows.
- **Risks:** Ownership is subtle (`ltofree` frees container while elements are freed in-loop); test correctness depends on exact async sequencing; only simple flush seeks are covered.
- **Study notes:** `test_complex_operations(_bis)` is useful to study how operation layers remap requested timeline seek positions to source media ranges.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/nle/simple.c`
- **Purpose:** Core composition behavior tests (single clip, sequential clips, overlap, bin sources, duration recomputation).
- **Important symbols/config:** Reusable `*_full` functions invoked by wrapper tests with `ges_init/deinit`; uses `poll_the_bus` helper and two-pass READY replay checks.
- **Dependencies:** `common.h`, `nlecomposition`, pad probes for segment verification.
- **Integration role:** Baseline regression suite for commit/add/remove semantics and composition boundary calculations.
- **Risks:** Large duplicated control-flow across test bodies; many manual bus loops and explicit state transitions can hide race-sensitive failures; typo in comments (“Duartion”) suggests legacy carryover.
- **Study notes:** `test_time_duration_full` is a good entry point for understanding composition duration updates across add/remove/re-add.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/nle/tempochange.c`
- **Purpose:** High-detail event-tracing tests for tempo/rate-change operations, validating exact seek/segment propagation across many pads and elements.
- **Important symbols/config:** `PadEventData` expectation model; `_test_pad_events` checks segment equality and seek ordering/counts; `_setup_test` builds 3-source + pitch op + identity op composition; `_EXPECT_SEEK_SEGMENT` macro encodes expected event sequences.
- **Dependencies:** `common.h`, internal `"plugins/nle/nleobject.h"`, `pitch` element, fake audio sink, bidirectional pad probes (upstream + downstream), late `ges_init`.
- **Integration role:** Deep integration test of nleobject seek translation with tempo effects, including play and seek scenarios over multiple rates (`0.5/4.0/1.0` and `2.0/0.25/1.0`).
- **Risks:** Very brittle by design: strict event counts/order, exact transformed timestamps, many moving parts; potential copy-paste naming bug in `_setup_test` (`g_object_set (src, "name", ...)` used for prev/post labels).
- **Study notes:** This file is the best reference for understanding how NLE translates timeline seeks through `inpoint`, operations, and rate-induced stop-time expansion.

