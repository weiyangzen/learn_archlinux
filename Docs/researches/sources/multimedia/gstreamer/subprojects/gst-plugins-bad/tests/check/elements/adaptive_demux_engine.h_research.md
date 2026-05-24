# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/adaptive_demux_engine.h

Source group: `group-024621-79a37338b999`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/adaptive_demux_common.c`
- **Purpose:** Shared test helpers for adaptive demux element tests (seek behavior, data validation, EOS handling, setup/teardown).
- **Important symbols/configuration:** `GstAdaptiveDemuxTestCase` lifecycle (`_init/_clear/_dispose/_finalize`), `gst_adaptive_demux_test_check_received_data`, seek task flow (`testSeekAdaptiveDemuxSendsData`, `testSeekTaskDoSeek`), bus state watcher (`testSeekOnStateChanged`), `gst_adaptive_demux_test_seek`.
- **Dependencies:** GObject + GLib threading (`GMutex`, `GCond`, `GstTask`), gst-check assertions, callbacks from `adaptive_demux_engine`.
- **Integration role:** Provides reusable callbacks and state container consumed by per-element adaptive demux tests; orchestrates seek timing and validates segment/data correctness across output pads.
- **Risks:** Concurrency sensitivity around task-state signaling; callbacks can fail hard via `fail_unless`; `gst_adaptive_demux_test_download_error_size_of_received_data` checks completion count but does not increment it, which can block loop quit logic.
- **Study notes:** Focus on the seek path state machine (`TEST_TASK_STATE_*`), seqnum-based segment verification, and how expected output mapping uses pad names.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/adaptive_demux_common.h`
- **Purpose:** Public test API/types for adaptive demux common helpers.
- **Important symbols/configuration:** `TestTaskState`, `GstAdaptiveDemuxTestExpectedOutput`, `GstAdaptiveDemuxTestCase`, function contracts for setup/teardown, seek test, data/EOS validators.
- **Dependencies:** `gst/gst.h`, local `adaptive_demux_engine.h`, GObject type macros.
- **Integration role:** Defines the contract used by individual adaptive demux testcase files to configure expected streams and plug callbacks into the engine.
- **Risks:** Caller-owned expected data/lists must stay valid during test run; thread fields in `GstAdaptiveDemuxTestCase` require strict lifecycle discipline.
- **Study notes:** Read with `adaptive_demux_common.c` to map each field to actual mutation points and callback timing.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/adaptive_demux_engine.c`
- **Purpose:** Generic runtime harness that builds a pipeline, attaches dynamic appsinks to demux output pads, and dispatches callbacks during test execution.
- **Important symbols/configuration:** `GstAdaptiveDemuxTestEnginePrivate`, output stream lookup helpers (`getTestOutputDataBy*`), pad/appsink probes, dynamic pad handlers (`on_demuxNewPad`, `on_demuxPadRemoved`), `gst_adaptive_demux_test_run`.
- **Dependencies:** gst-check, GstHarness-like primitives via direct element wiring, GstAppSink API, bus/watch APIs, optional `GstTestClock`.
- **Integration role:** Core execution substrate used by adaptive demux tests to observe data/events per stream and synchronize assertions with pipeline state.
- **Risks:** Heavy callback + probe concurrency; lock held during some callback paths can increase deadlock/reentrancy risk; private-struct layout assumption via lock macros is brittle if struct layout changes.
- **Study notes:** Trace data accounting fields (`segment_start`, `segment_received_size`, `total_received_size`) across `on_demuxReceivesEvent`, sample callback, and EOS callback.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/adaptive_demux_engine.h`
- **Purpose:** Interface definition for adaptive demux test engine, callback surface, and per-stream state.
- **Important symbols/configuration:** `GstAdaptiveDemuxTestOutputStream`, `GstAdaptiveDemuxTestCallbacks`, `GstAdaptiveDemuxTestEngine`, `gst_adaptive_demux_test_run`.
- **Dependencies:** `gst/gst.h`, `gst/app/gstappsink.h`, local `test_http_src.h`.
- **Integration role:** Shared ABI between engine implementation and test logic in `adaptive_demux_common` / specific demux test files.
- **Risks:** Callback signatures expose mutable internal stream state; misuse can corrupt accounting assumptions.
- **Study notes:** Callback ordering semantics (pre/post test, demux/appsink/bus callbacks) are central for designing deterministic tests.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/aesdec.c`
- **Purpose:** Unit tests for `aesdec` decryption output correctness under padding and IV-serialization modes.
- **Important symbols/configuration:** Static known-answer vectors (`plain16/17`, `enc16/17`, serialized variants); `run()` sets `key`, `iv`, `per-buffer-padding`, `serialize-iv`.
- **Dependencies:** `gst/check/gstharness.h`, `aesdec` element properties, buffer compare APIs.
- **Integration role:** Guards regression in block handling, IV prefix interpretation, and EOS-time tail output behavior.
- **Risks:** Coverage is narrow to fixed key/IV and small payloads; only successful-path behavior is asserted.
- **Study notes:** The non-`per-buffer-padding` path explicitly checks final partial plaintext emitted only after EOS.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/aesenc.c`
- **Purpose:** Unit tests for `aesenc` encryption correctness across padding and IV serialization combinations.
- **Important symbols/configuration:** Mirrors `aesdec` vectors plus expected no-padding serialized outputs; `run()` property setup matches decoder tests.
- **Dependencies:** GstHarness, `aesenc` plugin properties, deterministic known-answer ciphertexts.
- **Integration role:** Complements `aesdec` tests to validate forward transform and output framing choices.
- **Risks:** Does not test malformed keys/IVs, streaming across multiple buffers, or renegotiation.
- **Study notes:** Compare with `aesdec.c` for symmetry; differences highlight expected output truncation when per-buffer padding is disabled.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/aiffparse.c`
- **Purpose:** End-to-end parser test for `aiffparse` in pull and push-style topologies.
- **Important symbols/configuration:** Fixture globals (`have_eos`, `have_tags`, `data_read`, offsets), constants for expected file structure (`SSND_DATA_OFFSET/SIZE`), sink chain/event checks.
- **Dependencies:** `filesrc`, `queue`/`identity`, `aiffparse`, local test file via `GST_TEST_FILES_PATH`, GLib main loop.
- **Integration role:** Verifies caps, payload byte-identity against source file content, EOS delivery, and tag extraction behavior.
- **Risks:** Depends on external fixture file exact size/content; tag check is only expected in one mode (`push_mode || have_tags` condition).
- **Study notes:** The sink compares parser output directly against source bytes at `SSND_DATA_OFFSET`, confirming parser strips container framing.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/alphacombine.c`
- **Purpose:** Broad behavioral suite for `alphacombine` and related alpha decode bins, including format negotiation, memory features, metadata, and gap handling.
- **Important symbols/configuration:** `AlphaCombineFixture`, caps builders (`make_caps*`, GL/Vulkan helpers), output assertions (`assert_output_buffer`, `assert_output_caps_features`), rejection tests, smoke tests for `vp8alphadecodebin`/`vp9alphadecodebin`.
- **Dependencies:** gst-check pad harness utilities, `gst/video`, caps features (`memory:GLMemory`, `memory:VulkanImage`), optional codec elements (`vp8enc/vp9enc/vp9parse`).
- **Integration role:** High-value compatibility net across planar YUV/GBR bit depths, alpha-plane layout assumptions, downstream caps propagation, and backend memory interop.
- **Risks:** Large matrix can be brittle under caps evolution; some tests depend on optional plugins and environment (`GST_REQUIRE_TEST_ELEMENTS`); global `buffers` usage requires strict isolation.
- **Study notes:** Key areas are late negotiation failures, feature propagation in caps queries, and parent-buffer/meta invariants when composing output buffers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/asfmux.c`
- **Purpose:** Sanity tests for `asfmux` accepting audio/video inputs and producing ASF output via requested pads.
- **Important symbols/configuration:** Explicit source pad templates for WMA/WMV caps, helper lifecycle (`setup_src_pad`, `teardown_src_pad`, `check_asfmux_pad`), refcount assertions.
- **Dependencies:** gst-check pad setup utilities, `asfmux` request pad behavior, global captured `buffers`.
- **Integration role:** Confirms minimal muxing path for each stream type and checks pad request/linking mechanics don’t regress.
- **Risks:** Minimal payload coverage (1-byte buffer) and no container content validation; relies on internal refcount expectations that may be implementation-sensitive.
- **Study notes:** Useful for understanding request-pad naming (`video_%u`, `audio_%u`) and collectpads reference patterns.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/assrender.c`
- **Purpose:** Pipeline-level test for subtitle overlay rendering by `assrender` in `xRGB` and `I420`.
- **Important symbols/configuration:** Macro-generated tests `CREATE_BASIC_TEST(format)`, SSA header/event buffers (`buf0`, `buf1`), sink handoff pixel checks for “all red” vs text-present frames.
- **Dependencies:** `appsrc`, `videotestsrc`, `capsfilter`, `assrender`, `fakesink`, GLib main loop and bus watch.
- **Integration role:** Verifies text timing/overlay effect on video frames and basic stability of subtitle + video dual-input synchronization.
- **Risks:** Pixel heuristics are coarse (all-red check) and assume fixed test pattern/color conversion behavior; timing-sensitive pad blocking/probe logic can be flaky.
- **Study notes:** Probe removal at `buf1.ts` coordinates subtitle injection timing with video flow; this is the core determinism mechanism.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/audiovisualizer.c`
- **Purpose:** Smoke tests ensuring audiovisualizer elements can run simple pipelines to EOS without errors.
- **Important symbols/configuration:** `test_element()` launch string, bus callbacks (`eos_cb`, `error_cb`), tested elements: `wavescope`, `spacescope`, `spectrascope`, `synaescope`.
- **Dependencies:** `gst_parse_launch`, `audiotestsrc`, `fakesink`, audio caps with native-endian S16.
- **Integration role:** Fast regression detector for catastrophic runtime breakage across multiple visualizer plugins.
- **Risks:** No output correctness assertions; mainly “does not crash/error”.
- **Study notes:** Comment links intent to historical regression protection (MR 6800 class issues).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/autoconvert.c`
- **Purpose:** Tests `autoconvert` factory-selection and dynamic caps switching using custom in-test element factories.
- **Important symbols/configuration:** Custom bin elements `testelement1/2`, `set_autoconvert_factories`, caps sequence `type=1` then `type=2`, expectation of 20 output buffers.
- **Dependencies:** runtime element registration, `capsfilter`+`identity` in custom bins, gst-check src/sink pad harness.
- **Integration role:** Validates that `autoconvert` can switch converter choice when upstream caps change mid-stream.
- **Risks:** Uses custom factories only; does not represent real plugin ranking/conflict conditions from production registry.
- **Study notes:** The test elements are minimal pass-through bins constrained by caps, ideal for isolating autoconvert policy behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/autovideoconvert.c`
- **Purpose:** Pipeline tests for `autovideoconvert` handling two negotiation scenarios.
- **Important symbols/configuration:** `run_test()` generic pipeline runner with bus message loop; cases: ARGB→Bayer (`video/x-bayer`) and RGB→BGR (`video/x-raw`).
- **Dependencies:** `gst_parse_launch`, `videotestsrc`, `autovideoconvert`, `fakesink`, GLib main loop.
- **Integration role:** Ensures autoplug conversion path selection works for both specialized and standard video conversions.
- **Risks:** Only checks EOS/no error; no validation of actual converted pixels or selected internal element.
- **Study notes:** Good entry point for extending with stronger assertions (caps on sink pad or sample-level checks).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/av1parse.c`
- **Purpose:** Detailed parser conversion tests for `av1parse` across byte/annexb/obu-stream inputs and frame/TU/OBU output alignments.
- **Important symbols/configuration:** Harness-driven feed of fixture bitstreams (`stream_no_annexb_av1`, `stream_annexb_av1` etc. from `av1parse.h`), `check_caps_event`, codec-data presence tests tied to alignment + stream-format.
- **Dependencies:** GstHarness, parser caps negotiation, static AV1 sample arrays in companion header.
- **Integration role:** Confirms parser chunking semantics, output unit sizing, EOS-flush behavior for final TU, and caps metadata consistency (profile/depth/dimensions/codec_data).
- **Risks:** Fixed sample corpus; assertions assume known frame/TU/OBU sizes and may need updates if fixtures change.
- **Study notes:** The codec-data tests are especially useful for downstream muxers/decoders that rely on `codec_data` only for specific alignment modes.

