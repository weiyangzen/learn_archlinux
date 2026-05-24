# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/rtponviftimestamp.c

Source group: `group-024629-49b5344d3ba6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference.c`
- **Purpose:** Comprehensive unit coverage for `onnxinference` element behavior: input formats, normalization, tensor metadata/content, model validation, caps handling, and timestamp/flag propagation.
- **Important symbols/config:** `TEST_WIDTH/HEIGHT`, `harness_new_with_model()`, `assert_model_fails_to_start()`, tensor assert macros, `setup_model_with_ranges()` and helpers from `inference-utils.h`.
- **Dependencies:** `gst-check`/`gstharness`, `gst/video`, `gst/analytics` tensor meta APIs, ONNX test model files under `GST_ONNX_TEST_DATA_PATH`.
- **Integration role:** Acts as regression suite for model loading + preprocessing + output tensor contract (`data_type`, dims, ids, dims order) and basic state-machine robustness.
- **Risks:** A few test names (`*_rejected`) do not match assertion behavior (they assert state change does **not** fail), which can confuse intent; tests rely heavily on external ONNX fixtures.
- **Study notes:** Track multi-output id/dims-order checks and invalid-model checks as key contract tests; they codify how tensor IDs and unsupported model shapes are expected to behave.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/openjpeg.c`
- **Purpose:** Validates `openjpegenc` encode path and end-to-end `openjpegenc ! jpeg2000parse ! openjpegdec` pipeline operation across formats/threading/stripe configs.
- **Important symbols/config:** Static pad templates, `setup_openjpegenc()`, `run_openjpeg_pipeline()`, `bus_cb()` with `failing_pipeline` toggle, `MAX_THREADS/NUM_BUFFERS/FRAME_RATE`.
- **Dependencies:** `gst-check` harness/pad helpers, GLib main loop + bus watch, OpenJPEG encoder/decoder elements.
- **Integration role:** Regression guard for caps negotiation, frame emission count/timing, and thread/stripe permutations.
- **Risks:** Functional validation is mostly “pipeline reaches EOS/no unexpected ERROR”; decoded pixel correctness is not deeply checked.
- **Study notes:** The failing scenarios (`16x16`, thread settings) encode expected error boundaries and are useful when touching encoder validation logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/parser.c`
- **Purpose:** Shared parser-test framework used by element-specific parser tests (buffer generation, push patterns, output verification, metadata/caps checks).
- **Important symbols/config:** Global context knobs (`ctx_*`), `GstParserTest`, `gst_parser_test_run()`, helpers like `gst_parser_test_split()`, `gst_parser_test_skip_garbage()`.
- **Dependencies:** `gst-check` globals (`buffers`, check mutex/cond), `parser.h` types/callbacks.
- **Integration role:** Central reusable test engine for parser elements, reducing duplicated test mechanics across codec/parser tests.
- **Risks:** Extensive global mutable state makes tests non-reentrant and order-sensitive; temporary mutation of `sink_template->static_caps.string` is delicate.
- **Study notes:** Understand `series[3]` semantics (valid/garbage/valid) and `discard`/metadata verification paths before extending parser tests.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/parser.h`
- **Purpose:** Public interface for the parser test helper framework.
- **Important symbols/config:** `GstParserTest`, `buffer_verify_data_s`, `VerifyBuffer`, `ElementSetup`, global `ctx_*` externs, helper API declarations.
- **Dependencies:** `gst/check/gstcheck.h`.
- **Integration role:** Contract layer consumed by tests like `pcapparse.c` to configure parser behavior via shared helper logic.
- **Risks:** Global extern context is easy to misuse (leak state across suites).
- **Study notes:** `ctx_no_metadata`, `ctx_discard`, and `ctx_verify_buffer` are the most influential knobs for custom parser validation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/pcapparse.c`
- **Purpose:** Tests `pcapparse` handling of RTP extraction with Ethernet padding and zero-size frame behavior.
- **Important symbols/config:** `pcap_header`, `pcap_frame_with_eth_padding`, custom `verify_buffer()`, `setup_element()` injecting `caps=application/x-rtp`.
- **Dependencies:** Parser helper (`parser.h`/`parser.c`), `gstharness` for zero-size case.
- **Integration role:** Validates packet slicing offset logic and corner-case output buffer size.
- **Risks:** Verification logic is fixture-specific; broad PCAP format coverage is limited.
- **Study notes:** `ctx_*` setup in suite creation is the key bridge to generic parser test runtime.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/pnm.c`
- **Purpose:** Round-trip smoke test for `pnmenc ! pnmdec` across RGB/gray and endian variants, including ASCII mode.
- **Important symbols/config:** Single pipeline with `capsfilter` pre/post encoder, loop over `test_formats`, second pass with `enc.ascii=TRUE`.
- **Dependencies:** `gst_parse_launch`, `appsink`.
- **Integration role:** Confirms caps compatibility and successful decode output across supported formats.
- **Risks:** Does not validate pixel equality against input, only that a buffer is produced.
- **Study notes:** Useful as format-negotiation regression, not fidelity regression.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/proxysink.c`
- **Purpose:** Reproduces and guards sticky-event/flush/buffer ordering between `proxysink` and `proxysrc`.
- **Important symbols/config:** Dual harnesses (`h_in`/`h_out`), staged activation, flush start/stop + segment resend, EOS drain.
- **Dependencies:** `gstharness`, `proxysink`/`proxysrc`.
- **Integration role:** Ensures no critical warnings and proper serialization when output side activates late.
- **Risks:** Focuses on one ordering scenario; limited payload/caps variety.
- **Study notes:** Good reference for event ordering expectations across proxy pair boundaries.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/ristrtpext.c`
- **Purpose:** Extensive unit tests for `ristrtpext` and `ristrtpdeext` RTP extension logic (null TS packet dropping/restoring and seqnum extension handling).
- **Important symbols/config:** Fixed TS/null packet fixtures, `alloc_ts_buffer*()`, `validate_ext()`, numerous scenario tests including rollover and 204-byte TS packets.
- **Dependencies:** `gstharness`, RTP buffer API (`gst/rtp/rtp.h`).
- **Integration role:** Core regression suite for RIST extension bitfield semantics and reversible de-extension behavior.
- **Risks:** Bit-level tests are brittle to spec/layout changes; manual payload construction is error-prone.
- **Study notes:** `validate_ext()` documents encoded RI extension fields better than comments elsewhere; use it as behavioral spec.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/rtponvifparse.c`
- **Purpose:** Verifies `rtponvifparse` maps ONVIF RTP extension flags to buffer flags (`DELTA_UNIT`, `DISCONT`).
- **Important symbols/config:** `create_extension_buffer()`, `test_parse(clean_point, discont)`, static NTP offset/time constants.
- **Dependencies:** `gst-check`, RTP buffer API.
- **Integration role:** Ensures parser-side interpretation of ONVIF extension metadata is correct.
- **Risks:** Narrow scope; does not deeply validate timestamp conversion details.
- **Study notes:** `set_e_bit` parameter in `setup_rtponvifparse()` is unused in this file, likely legacy signature carryover.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/rtponviftimestamp.c`
- **Purpose:** Large suite for `rtponviftimestamp` extension generation, buffering/E-bit behavior, custom event handling, ntp-offset event effects, and reference timestamp mode.
- **Important symbols/config:** `create_rtp_buffer()`, `create_extension_buffer()`, event probe infrastructure, `do_ntp_time()` segment-based NTP derivation checks.
- **Dependencies:** `gst-check`, RTP APIs, pad probes/events.
- **Integration role:** Defines expected downstream event ordering and RTP extension contents under multiple runtime transitions.
- **Risks:** Many global lists/probes and stateful fixtures increase coupling; easy to break with subtle scheduling changes.
- **Study notes:** The serialized vs non-serialized event tests are key when modifying internal buffering/queueing logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/rtpsink.c`
- **Purpose:** Confirms `rtpsink` URI query parameters synchronize to element properties.
- **Important symbols/config:** `uri="rtp://...?...ttl=8&ttl-mc=9"` then `g_object_get("ttl","ttl_mc")`.
- **Dependencies:** `gst-check`.
- **Integration role:** Prevents URI parser/property mapping regressions.
- **Risks:** Very narrow coverage (only a couple of properties).
- **Study notes:** Quick smoke test; extend similarly if new URI properties are added.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/rtpsrc.c`
- **Purpose:** Confirms `rtpsrc` URI parameters (`latency`, `ttl`, `ttl-mc`, iface) map to properties.
- **Important symbols/config:** URI with query string, `g_object_get()` assertions for parsed values.
- **Dependencies:** `gst-check`.
- **Integration role:** Guards URI-to-property parsing path.
- **Risks:** Doesn’t test runtime transport behavior, only configuration parsing.
- **Study notes:** Companion to `rtpsink.c`; both encode expected URI grammar.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/sdpdemux.c`
- **Purpose:** White-box tests for SDP source-filter parsing in `GstSDPDemux`.
- **Important symbols/config:** Includes internal `gstsdpdemux.h` + `.c` directly, `test_source_filter()` asserts `stream->src_list` encoding (`+ip`, `-ip`).
- **Dependencies:** SDP parser (`gst_sdp_message_parse_buffer`), internal demux structures/functions.
- **Integration role:** Validates interpretation of `a=source-filter` variants, spacing, include/exclude combinations, missing list handling.
- **Risks:** Tight coupling to private internals and direct source inclusion can break with refactors.
- **Study notes:** `src_list` string format is effectively specified here.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/shm.c`
- **Purpose:** Tests shared-memory sink/source allocation, live behavior, shutdown cleanliness, and fill/ack resume path.
- **Important symbols/config:** `setup_shm()` fixture, allocation query tests (`shm-size`, allocator params), integration tests `test_shm_live`, `test_shm_stop_no_error`, `test_shm_fill_resume`.
- **Dependencies:** `shmsink`/`shmsrc`, `appsink`, `gst-check` buffer list synchronization.
- **Integration role:** Regression guard for allocator semantics and IPC lifecycle edge cases.
- **Risks:** Timing-sensitive live tests can be flaky in constrained CI environments.
- **Study notes:** `test_shm_no_fallback_alloc` captures important contract: exhausted shm allocator must return `NULL`, not system-memory fallback.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/srt.c`
- **Purpose:** Tests `srtsrc`/`srtsink` creation, URI property parsing, caller/listener interoperability, and stats exposure.
- **Important symbols/config:** `check_play()` harness pair, `application/x-srt-statistics` structure checks, looped tests over both elements.
- **Dependencies:** SRT plugin enums (`gstsrt-enums.h`), `gstharness`.
- **Integration role:** Ensures basic in-process SRT transport path works and statistics schema is populated.
- **Risks:** Network/socket timing can cause sporadic instability; uses deprecated `GValueArray` for listener callers stats.
- **Study notes:** Distinct stats reading path for listener mode (`callers` array) is easy to overlook.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/srtp.c`
- **Purpose:** Validates SRTP encode/decode pipelines, key mismatch drop accounting, ROC rollover behavior, and (if SRTP2) MKI handling.
- **Important symbols/config:** `check_play()`, `get_roc()`, `roc_check_probe()`, conditional tests under `HAVE_SRTP2`.
- **Dependencies:** SRTP elements (`srtpenc/srtpdec`), UDP pipelines, `gstharness` for multi-MKI packet vectors.
- **Integration role:** Security/transport correctness regression suite for SRTP stream handling and stats.
- **Risks:** Long-running/network-based tests (`num-buffers=65555`, sleeps) are heavy and potentially flaky.
- **Study notes:** ROC checks at packet `65536` encode a critical rollover invariant.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/svthevcenc.c`
- **Purpose:** Tests `svthevcenc` encode output, element reuse across state cycles, drain-without-input, and runtime reconfigure.
- **Important symbols/config:** Harness-based encode loops, explicit stream-start/caps/segment in reuse test, `MAX_PUSH_BUFFER` guard in reconfigure test.
- **Dependencies:** `svthevcenc`, optional `h265parse`, `gstharness`.
- **Integration role:** Ensures encoder lifecycle/state transitions and reconfiguration do not stall output.
- **Risks:** Some loops wait until output appears; could be sensitive to encoder latency changes.
- **Study notes:** Reconfigure test is primarily liveness/progress validation, not quality/bitstream conformance.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/switchbin.c`
- **Purpose:** Verifies `switchbin` path selection and switching based on negotiated caps.
- **Important symbols/config:** `num-paths=2`, `gst_child_proxy_set(pathN::element/caps)`, checks `current-path`.
- **Dependencies:** `switchbin`, identity elements, `gstharness`, bus error scan.
- **Integration role:** Regression guard for dynamic path routing logic.
- **Risks:** Minimal scenario coverage (2 paths, identity only).
- **Study notes:** Demonstrates child-proxy configuration contract for per-path elements/caps.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/templatematch.c`
- **Purpose:** Confirms `templatematch` uses BGR layout as expected and posts correct detection message.
- **Important symbols/config:** Synthetic 16x16 quadrant input, external `blue-square.png` template, checks `template_match` message fields `x/y/width/height`.
- **Dependencies:** `templatematch`, `GST_TEST_FILES_PATH` fixture asset, bus message inspection.
- **Integration role:** Regression for color-channel interpretation and detection metadata emission.
- **Risks:** Single template/image case; indexing math in test buffer construction is tightly assumption-based.
- **Study notes:** This file effectively codifies channel-order contract with OpenCV-style BGR.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/test_http_src.c`
- **Purpose:** Implements a mock HTTP `GstBaseSrc` plugin (`GstTestHTTPSrc`) for unit tests, with callback-driven response simulation.
- **Important symbols/config:** `GstTestHTTPSrc`, properties (`compress`, `extra-headers`, `keep-alive`, `method`, `user-agent`), URI handler interface, callback hooks (`src_start`, `src_create`), sticky `http-headers` event creation.
- **Dependencies:** GObject/GStreamer base source APIs, plugin static registration, external callbacks via `test_http_src.h`.
- **Integration role:** Test infrastructure component to replace real network HTTP sources in deterministic tests.
- **Risks:** Global callback registration (`gst_test_http_src_callbacks`) is process-wide mutable state; method parsing is strict string match; heavy manual lock/state management.
- **Study notes:** `start/create/do_seek` paths define emulated HTTP semantics (status codes, HEAD behavior, range handling, duration-changed message).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/test_http_src.h`
- **Purpose:** Public API for the mock HTTP source plugin used in tests.
- **Important symbols/config:** `GstTestHTTPSrcInput`, `GstTestHTTPSrcCallbacks`, header structure names (`request-headers`, `response-headers`), registration/callback/blocksize APIs.
- **Dependencies:** Core `gst/gst.h`.
- **Integration role:** Contract between test cases and `GstTestHTTPSrc` implementation for custom URI/data behavior injection.
- **Risks:** Callback contract requires careful ownership/flow semantics; misuse can create confusing test failures.
- **Study notes:** `src_start` decides URI success + metadata; `src_create` controls payload/EOS/error simulation per offset/length.

