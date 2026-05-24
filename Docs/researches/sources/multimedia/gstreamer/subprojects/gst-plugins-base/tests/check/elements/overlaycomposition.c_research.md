# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/overlaycomposition.c

Source group: `group-024833-2e039e899d81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/decodebin.c`
- **Purpose:** Regression/behavior tests for `decodebin` around autoplugging, parser negotiation, reuse after state reset, and buffering message aggregation.
- **Important symbols/config:**
  - `test_text_plain_streams`: verifies plain text input from `appsrc` causes `GST_MESSAGE_ERROR` and no `pad-added`.
  - `test_reuse_without_decoders`: checks decodebin reuse across `READY->PAUSED` cycles with dynamic sink relinking.
  - Fake parser type `TestMpegAudioParse` + `num_parse_instances`: guards against parser autoplug loops (`< 10`, expected final `== 1`).
  - Fake H264 parser/decoder (`fakeh264parse`, `fakeh264dec`) and `test_parser_negotiation`: validates caps negotiation path (`stream-format` handling).
  - `test_buffering_aggregation`: injects internal `multiqueue` buffering messages and verifies lowest-percent aggregation/100%-ignore behavior.
- **Dependencies:** `gstcheck`, `GstBaseParse`, plugin registry/rank APIs, test media path (`GST_TEST_FILES_PATH/test.mp3`).
- **Integration role:** Protects decodebin’s dynamic autoplug selection, state transitions, caps/event forwarding, and bus-level buffering semantics.
- **Risks:** Global registry rank mutation and static plugin registration can leak between tests if cleanup fails; bus waits with infinite timeout can hang on regressions; uses internal-bin manipulation (“hacky” multiqueue insertion).
- **Study notes:** Key for understanding decodebin’s decision logic under malformed input and plugin ranking side effects.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/encodebin.c`
- **Purpose:** Comprehensive encodebin contract tests: profile setting, pad creation (static/dynamic), state transitions, rendering paths, preset behavior, fallback/missing plugin behavior.
- **Important symbols/config:**
  - Profile builders: `create_ogg_profile`, `create_ogg_vorbis_profile`, `create_ogg_theora_vorbis_profile`, `create_vorbis_only_profile`, unsupported profile helpers.
  - `_caps_match`: verifies requested sink pad caps are subsets of expected caps.
  - State/pad tests: `test_encodebin_can_go_to_ready_without_profile`, `...with_profile`, `...sink_pads_*`.
  - Preset tests: `test_encodebin_preset` and `...nopreset_static`.
  - Functional render tests: audio-only/audio+video, static and dynamic pad request flows.
  - Failure paths: impossible mux/encoder combo (`h264 in ogg`), missing plugin message emission, fallback profile selection.
- **Dependencies:** `gst/pbutils/encoding-profile.h`, `missing-plugins.h`, `gstcheck`; runtime availability of encoders/muxers (`oggmux`, optional `x264enc`).
- **Integration role:** Validates encodebin as profile-driven graph builder and ensures request-pad/profile APIs remain stable.
- **Risks:** Plugin-dependent behavior may vary by environment; preset name is globally saved/deleted (`test_encodebin_preset`), so collisions are possible if tests crash.
- **Study notes:** This file is the best map of encodebin external API expectations (`profile`, `request-pad`, `request-profile-pad`, child proxy property propagation).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/glbin.c`
- **Purpose:** Lifetime/refcount safety tests for GL bin wrappers (`glsrcbin`, `glsinkbin`, `glfilterbin`) when setting child elements via property or `create-element` signal.
- **Important symbols/config:**
  - `ElementOperation` abstraction and helper ops: `_set_element_*` and `_create_element_*`.
  - Distinguishes floating refs vs `gst_object_ref_sink` (“full”) refs, including repeated replacement (`floating_full`, `full_floating`, etc.).
- **Dependencies:** GL element factories (`gltestsrc`, `glimagesink`, `glimagesinkelement`, `gleffects_identity`), `gstcheck`.
- **Integration role:** Guards against refcount leaks/double-unrefs when users inject custom elements into GL bin containers.
- **Risks:** Requires GL plugin stack present; tests primarily assert non-crash/state change, so subtle functional regressions may not be detected.
- **Study notes:** Useful for ownership semantics in property setters and create-element signal callback contracts.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/glfilter.c`
- **Purpose:** Tests GL filter components (`glupload`, `glcolorconvert`) for context replacement handling and metadata preservation.
- **Important symbols/config:**
  - `replace_display()`: swaps `GstGLDisplay` via `GST_GL_DISPLAY_CONTEXT_TYPE` and verifies element’s `context` updates to expected GL context/display.
  - `test_glcolorconvert_meta_copy`: custom meta registration + pipeline `glupload ! glcolorconvert ! gldownload` verifies meta survives conversion chain.
- **Dependencies:** `gst/gl/gl.h`, `gstharness`.
- **Integration role:** Ensures runtime GL context migration works and non-GL metadata is not dropped across GL transforms.
- **Risks:** Context creation/display replacement can be platform-sensitive; GPU/driver differences may affect reliability.
- **Study notes:** Good reference for testing `gst_element_set_context()` behavior in harness-based GL pipelines.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/glimagesink.c`
- **Purpose:** Verifies `glimagesink` returns held buffers on drain query and handles pool ownership correctly.
- **Important symbols/config:**
  - Fixture sets custom src pad/caps feeding `glimagesink`.
  - `test_query_drain`: manipulates downstream GL pool + upstream pool, pushes many buffers, sends `GST_QUERY_DRAIN`, confirms buffers are reclaimable.
  - macOS path uses dedicated main loop thread (`_start_thread/_stop_thread`) due display-thread constraints.
- **Dependencies:** `gst/video`, `gst/gl`, `gstcheck`, GL buffer-pool config (`gst_buffer_pool_config_set_gl_min_free_queue_size`).
- **Integration role:** Protects sink-side backpressure/memory-lifetime behavior critical for long-running GL pipelines.
- **Risks:** Complex manual pool rewiring and timing can be fragile; platform threading differences (especially macOS) are a known hazard.
- **Study notes:** Strong example of validating sink resource release semantics beyond simple buffer pass/fail.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/glmixer.c`
- **Purpose:** Tests `glvideomixer` negotiation, display replacement, and navigation event coordinate remapping to input pads.
- **Important symbols/config:**
  - `test_glvideomixer_negotiate`: harness-based EOS and pull with GLMemory caps.
  - Shared `replace_display()` (videoaggregator latency accounted by pushing 2 buffers before pull).
  - `test_glvideomixer_navigation_events`: 3 input branches with per-pad `xpos/ypos/width/height`; upstream probes validate transformed pointer coordinates.
- **Dependencies:** `gst/gl`, `gstharness`, navigation event parsing APIs.
- **Integration role:** Covers both rendering-context lifecycle and interactive event routing in composed GL scenes.
- **Risks:** Coordinate checks assume deterministic pad geometry handling; event propagation expectations can break with aggregator behavior changes.
- **Study notes:** Valuable for understanding mixer-side navigation event fan-out and coordinate transformation rules.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/glstereo.c`
- **Purpose:** Minimal negotiation test for stereo split/mix GL path.
- **Important symbols/config:**
  - Single parsed pipeline: `gltestsrc -> glviewconvert(output-mode=side-by-side) -> glstereosplit -> glstereomix`.
  - Uses harness system clock and GLMemory sink caps.
- **Dependencies:** `gst/gl`, `gstharness`.
- **Integration role:** Smoke test ensuring stereo GL elements interoperate and produce a frame.
- **Risks:** Narrow coverage (mostly “pipeline runs and outputs buffer”); won’t catch deeper stereo correctness issues.
- **Study notes:** Good starting point for extending stereo behavior tests (layout correctness, timestamps, events).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/inputselector.c`
- **Purpose:** Stress/race tests for `input-selector` under rapid switching, pad release/relink churn, and EOS behavior on inactive remaining pad.
- **Important symbols/config:**
  - Timing constants: `BUFFER_INTERVAL`, `SWITCH_INTERVAL`, `RELINK_INTERVAL`; scaled under Valgrind.
  - Thread loops: `push_buffers`, `switch_sinkpads`, `release_test_release_link_loop`, `release_test_switch_sinkpads_loop`.
  - `pad_probe_unlink_release`: block/unlink/release request pads safely during streaming.
  - `eos_on_remaining_inactive_pad`: validates EOS propagation when active pad removed and inactive remaining pad EOSes.
- **Dependencies:** `gst/app` (`appsrc/appsink`), `gstcheck`, GLib threads/mutex/cond.
- **Integration role:** Targets concurrency correctness where normal deterministic tests miss production race windows.
- **Risks:** Intentionally timing-sensitive and potentially flaky; uses sleeps/randomized behavior; relies on high iteration counts.
- **Study notes:** High-value file for diagnosing thread safety and request-pad lifecycle issues in selector-like elements.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/libvisual.c`
- **Purpose:** Repeated lifecycle stress test for all `libvisual_*` plugins (or one selected by env var) to catch shutdown-time crashes.
- **Important symbols/config:**
  - `filter_func` discovers matching factories from registry.
  - `test_shutdown_for_factory`: builds `audiotestsrc -> queue -> audioconvert -> libvisual_* -> capsfilter -> queue -> fakesink`; cycles PAUSED/PLAYING/NULL 50 times.
  - Env override: `LIBVISUAL_UNIT_TEST_FACTORY`.
- **Dependencies:** plugin registry APIs, `gstcheck`, libvisual plugin availability.
- **Integration role:** Ensures plugin implementations are robust during repeated rapid state changes.
- **Risks:** Throughput/timing based (`g_usleep(100)`) and plugin-availability dependent; broad but shallow functional validation.
- **Study notes:** Useful pattern for “shutdown while busy” regression testing across multiple factories.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/multifdsink.c`
- **Purpose:** Verifies `multifdsink` behavior with Unix FDs: client add/remove, streamheader handling, burst sync methods, keyframe policies, and slow-client kickout.
- **Important symbols/config:**
  - Setup with check src pad; pipe-based clients.
  - Streamheader builders (`gst_multifdsink_create_streamheader`) and tests for initial + changed headers.
  - Burst tests for sync-method values `3`/`4`/`5` and `next-keyframe` (`1`) using delta/keyframe flags.
  - `test_client_kick` uses huge buffers (`BIG_BUFFER_MULT`) to force backpressure and client eviction.
- **Dependencies:** POSIX `pipe/read/ioctl`, GStreamer sink properties (`bytes-min`, `burst-format/value`, `units-max`, `num-handles`, `bytes-served`).
- **Integration role:** Core contract coverage for multi-client streaming semantics and queue/history replay behavior.
- **Risks:** Busy-spin `wait_bytes_served`; some checks commented as racy; OS pipe buffering differences can affect determinism.
- **Study notes:** Canonical reference for how streamheaders and burst windows should be delivered to late-joining FD clients.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/multisocketsink.c`
- **Purpose:** Socket-based analogue of multifdsink tests, using `GSocket`.
- **Important symbols/config:**
  - `setup_handles()` via `socketpair`; read helpers handle partial reads (`read_handle_n_bytes_exactly`).
  - Repeats coverage: no/add client, streamheader/change, burst modes, keyframe modes.
  - Extra test: `test_sending_buffers_with_9_gstmemories` validates concatenated multi-memory buffer transmission.
- **Dependencies:** `gio/gio.h`, Unix sockets, `gstcheck`.
- **Integration role:** Confirms same multi-client backlog/burst semantics work for socket handle type and GLib socket APIs.
- **Risks:** Similar race/IO buffering sensitivity as multifdsink; socket scheduling can vary across platforms.
- **Study notes:** Compare side-by-side with `multifdsink.c` to understand shared behavior vs transport-specific details.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/opus.c`
- **Purpose:** Unit tests for `opusenc`/`opusdec`: basic EOS behavior, encoding output generation, runtime property churn, caps query behavior, and PLC/FEC timestamp correctness.
- **Important symbols/config:**
  - Setup/cleanup helpers create floating src/sink pads around encoder/decoder.
  - `test_opus_encode_samples` and `check_buffers()` assert encoded output exists and frame-count expectation (default 20ms/960 samples at 48kHz).
  - `test_opus_encode_properties`: repeated segment/push/eos + property changes + flush cycles.
  - `test_opusdec_getcaps`: downstream/filter interaction with expected supported rates/channels; strips non-essential fields with `remove_extra_caps_fields`.
  - `test_opus_decode_plc_timestamps_with_fec`: harness chain with gap/discont events verifies `PTS`/duration continuity in PLC + inband FEC mode.
- **Dependencies:** `gst/audio`, `gstharness`, `gstcheck`.
- **Integration role:** Protects codec element API behavior and temporal correctness under packet loss concealment scenarios.
- **Risks:** Relies on gst-check global `buffers` list discipline; timestamp tests are sensitive to encoder/decoder delay model changes.
- **Study notes:** Strong reference for loss-handling timestamp expectations in Opus pipelines.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/elements/overlaycomposition.c`
- **Purpose:** Validates `overlaycomposition` element behavior in software-render fallback mode and meta-forward mode.
- **Important symbols/config:**
  - Endianness-aware pixel read/write macros and video format selection (`BGRA` little-endian, `ARGB` big-endian).
  - `on_draw` returns provided `GstVideoOverlayComposition`; `on_caps_changed` validates negotiated geometry.
  - `render_fallback` / `render_fallback_2`: per-pixel assertions on composited output for one/two rectangles.
  - `render_meta`: when downstream proposes `GST_VIDEO_OVERLAY_COMPOSITION_META_API_TYPE`, pixels stay unchanged and overlay composition is attached as meta.
- **Dependencies:** `gst/video`, `gstharness`, overlay composition APIs.
- **Integration role:** Confirms policy switch between “blend into pixels” and “attach composition meta” based on allocation negotiation.
- **Risks:** Pixel-by-pixel full-frame assertions are strict and may fail with format/blend rule changes; endian assumptions are explicit and must stay aligned.
- **Study notes:** Clear example of testing dual-path overlay handling (render vs metadata passthrough).

