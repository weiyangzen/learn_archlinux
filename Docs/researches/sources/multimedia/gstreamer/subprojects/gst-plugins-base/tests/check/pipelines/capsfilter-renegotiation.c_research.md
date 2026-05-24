# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/pipelines/capsfilter-renegotiation.c

Source group: `group-024845-0cd8fe7e3c12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/pipelines/basetime.c`
- **Purpose:** Regression test for base-time/clock behavior when a sub-bin (`audiotestsrc ! fakesink`) is unlocked and activated after the main pipeline has already been running.
- **Important symbols/config:** `old_ts` global timestamp tracker; `buffer_probe_cb()` asserts consecutive output timestamps are not identical; `gst_element_set_locked_state(bin, TRUE/FALSE)` simulates delayed activation; manual `GST_MESSAGE_CLOCK_PROVIDE` posting from `asrc`.
- **Dependencies:** GStreamer check harness, parser API (`gst_parse_launch`), GLib main loop/timers; optional Valgrind timeout scaling (`RUNNING_ON_VALGRIND`).
- **Integration role:** Validates pipeline clock reselection and timestamp progression across READY/PLAYING/PAUSED transitions in dynamic-bin scenarios.
- **Risks:** `old_ts` is file-global and not reset inside the test body (safe for single-test binary, fragile if reused differently); timing-based waits (`2s`) can be environment-sensitive.
- **Study notes:** Good reference for testing late-activated bins and clock-provider behavior without building custom elements.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/pipelines/capsfilter-renegotiation.c`
- **Purpose:** Verifies runtime caps renegotiation through `capsfilter` under fixed, unfixed, and multi-structure caps updates.
- **Important symbols/config:** `FIRST_CAPS`..`FOURTH_CAPS`; globals `buffer_count`, `current_caps`, `caps_change`; `buffer_probe()` changes caps at buffers 50/100/150 and counts effective sink pad caps transitions.
- **Dependencies:** `videotestsrc`, `capsfilter`, optional `videoconvert/videoscale` path, bus EOS/error wait via `gst_bus_timed_pop_filtered`.
- **Integration role:** Ensures downstream caps actually change as expected when `caps` property is updated repeatedly during streaming.
- **Risks:** `gst_caps_unref(pad_caps)` is called unconditionally even though `gst_pad_get_current_caps()` may return `NULL`; global mutable state makes the helper non-reentrant/thread-unsafe.
- **Study notes:** The expected `caps_change == 4` includes initial caps establishment plus three explicit renegotiations.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/pipelines/gio.c`
- **Purpose:** End-to-end test of `giostreamsrc`/`giostreamsink` using in-memory GIO streams, including replay behavior after state cycling.
- **Important symbols/config:** `message_handler()` handles EOS/error; `got_eos` gate; byte pattern generation (512 bytes), duration query in `GST_FORMAT_BYTES`.
- **Dependencies:** GStreamer check + `gstbufferstraw` include (not used directly), GIO `GMemoryInputStream`/`GMemoryOutputStream`, GLib main loop.
- **Integration role:** Confirms byte-accurate transfer and correct duration reporting for stream-backed source/sink elements.
- **Risks:** Uses blocking state/get-state and main loop waits, which can expose timing flakiness on stressed systems.
- **Study notes:** Useful minimal pattern for validating non-file stream IO elements and verifying deterministic round-trip payload.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/pipelines/gl-launch-lines.c`
- **Purpose:** Smoke suite for many OpenGL pipeline launch lines to catch plugin/link/state regressions.
- **Important symbols/config:** Shared `setup_pipeline()` + `run_pipeline()`; tests for `glimagesink`, `glfiltercube`, `gleffects` (18 effects), `gltestsrc` (13 patterns), and optional GL-only filters.
- **Dependencies:** GStreamer GL stack, parser API, registry feature checks (`gloverlay`, `gldifferencematte`), compile-time `GST_GL_HAVE_OPENGL`.
- **Integration role:** Broad compatibility check that common GL elements instantiate, preroll, run briefly, and avoid warnings/errors.
- **Risks:** Terminal event is `GST_MESSAGE_UNKNOWN` (timeout) in these calls, so this is mostly a “no bad messages in short window” check rather than strict EOS completion validation.
- **Study notes:** Good catalog of canonical GL launch strings and conditional test registration based on runtime registry availability.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/pipelines/oggmux.c`
- **Purpose:** Deep correctness tests for `oggmux` page sequencing, granule monotonicity, BOS/EOS semantics, codec ordering, and caps headers.
- **Important symbols/config:** `ChainState` per stream serial; libogg parser path (`ogg_sync_*`, `ogg_stream_*`); `validate_ogg_page()` invariants; probe `eos_buffer_probe()` with DELTA_UNIT checks in mixed audio/video.
- **Dependencies:** GStreamer check framework, libogg (`<ogg/ogg.h>`), availability of `vorbisenc`/`theoraenc`.
- **Integration role:** Exercises single-stream and multiplexed pipelines, unlinked-pad error behavior, and request-pad lifecycle cleanup.
- **Risks:** Complex shared global test state (`oggsync`, hash table, probe id) raises maintenance cost; some pointer-lifetime usage (unref then reuse raw pad pointer) relies on element-owned lifetime assumptions.
- **Study notes:** Strong reference for validating container-level mux invariants directly from emitted pages, not just high-level EOS success.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/pipelines/simple-launch-lines.c`
- **Purpose:** General parser/pipeline negotiation regressions for base transform elements (audio/video convert/scale/resample) and fixed-caps negotiation paths.
- **Important symbols/config:** Shared `run_pipeline()` waits for successful PLAYING then polls bus; `test_element_negotiation()` and `test_basetransform_based()` contain targeted launch lines.
- **Dependencies:** Parser API and core elements like `videotestsrc`, `audiotestsrc`, `videoconvert`, `videoscale`, `audioconvert`, `audioresample`, `fakesink`.
- **Integration role:** Validates caps selection behavior where passthrough is not possible and partial caps constraints must be resolved.
- **Risks:** Like GL suite, success condition often ends via poll timeout (`GST_MESSAGE_UNKNOWN`) rather than explicit EOS, so it is a short-run smoke check.
- **Study notes:** Contains useful historical negotiation edge cases (e.g., 4-tap videoscale format constraints) tied to past bug regressions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/pipelines/streamsynchronizer.c`
- **Purpose:** Tests `streamsynchronizer` behavior across play/pause/play with normal, short, and zero-buffer audio tracks.
- **Important symbols/config:** `event_probe()` intercepts `STREAM_START` and enforces shared `group-id`; globals `have_group_id`, `group_id_pre`; mutex-protected rewrite via `gst_event_replace`.
- **Dependencies:** Parser API, named source elements (`videosrc`, `audiosrc`), bus waits for `ASYNC_DONE`/`ERROR`.
- **Integration role:** Ensures synchronization logic stays robust when one track has less/no data and during rapid state transitions.
- **Risks:** Global `have_group_id/group_id_pre` are not reset per test, potentially coupling tests; behavior is more transition-focused than EOS-assertion-focused despite function naming.
- **Study notes:** Demonstrates practical event-probe mutation pattern for harmonizing stream-start metadata in tests.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/pipelines/tcp.c`
- **Purpose:** Integration tests for socket/TCP elements, including symmetry (payload round-trip), reconnect handling, and control-message metadata preservation.
- **Important symbols/config:** `SymmetryTest` harness (`appsrc -> sinkElem` and `srcElem -> appsink`); custom `g_socketpair()`; connection wait loop via `num-handles`; `on_connection_closed()` dynamic socket replacement.
- **Dependencies:** GIO sockets, GStreamer app library (`appsrc/appsink`), net control message meta, optional Unix FD passing (`GUnixFDMessage` with `HAVE_GIO_UNIX_2_0`).
- **Integration role:** Confirms transport-layer elements preserve payload and, on Unix, ancillary control messages (`SCM_RIGHTS`) across source/sink element pairs.
- **Risks:** Server-accept timing loop may be flaky on slow systems; in reconnect test `gst_buffer_memcmp()` results are not asserted; meta test has a suspicious inode assertion call pattern worth review.
- **Study notes:** Strong reusable pattern for symmetry tests of source/sink element pairs with shared harness setup/teardown.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/pipelines/theoraenc.c`
- **Purpose:** Validates `theoraenc` timestamp, duration, header flagging, and granulepos continuity, including timestamp-offset scenarios.
- **Important symbols/config:** `TIMESTAMP_OFFSET`, `FRAMERATE`, `GRANULEPOS_SHIFT`; helper checks for timestamp/duration/header/granule; `old_libtheora` compatibility branch from `theora_version_number()`.
- **Dependencies:** GStreamer check + buffer straw helpers, libtheora API.
- **Integration role:** Guards against regressions in encoded packet timing metadata and granule mapping semantics.
- **Risks:** Hardcoded granule shift assumption (`6`) may age poorly if codec/library behavior changes; compatibility path complexity can hide subtle off-by-one issues.
- **Study notes:** Good example of tolerant granule-time validation when integer scaling precision prevents exact reverse mapping.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/pipelines/vorbisdec.c`
- **Purpose:** Checks decoded timestamp quality by ensuring no “imperfect timestamp” element messages are emitted through `identity check-imperfect-timestamp=TRUE`.
- **Important symbols/config:** Global `messages` counter incremented in `element_message_cb`; EOS-driven loop exit via `eos_message_cb`; decoder `tolerance=10000000`.
- **Dependencies:** `audiotestsrc`, `vorbisenc`, `vorbisdec`, `identity`, bus signal watch callbacks.
- **Integration role:** Regression test for decoder timestamp reconstruction quality versus upstream timestamps.
- **Risks:** Global `messages` not reset inside test body (single-test suite masks this); asynchronous signal-watch behavior can be sensitive if reused in larger shared contexts.
- **Study notes:** Clean minimal pattern for asserting absence of warning-like element messages during full encode/decode playback.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/pipelines/vorbisenc.c`
- **Purpose:** Tests `vorbisenc` timing/granule correctness (with and without timestamp offset) plus discontinuity handling after intentional input buffer drop.
- **Important symbols/config:** `TIMESTAMP_OFFSET`; helpers for timestamp/duration/granule checks; `drop_second_data_buffer()` drops buffer at input offset `4096`; encoder `tolerance=10000000` in discontinuity test.
- **Dependencies:** Parser API, `gstbufferstraw` test utility, audio chain (`audiotestsrc/audioconvert/vorbisenc/fakesink`).
- **Integration role:** Verifies encoder output continuity and correct `DISCONT` behavior when upstream data has gaps.
- **Risks:** Assumes specific upstream buffer sizing/offset behavior (`samplesperbuffer=1024` -> offset 4096) that may change with format/path changes; long sequential assertions are brittle but precise.
- **Study notes:** Useful template for inducing controlled discontinuities with pad probes and validating encoder recovery semantics.

