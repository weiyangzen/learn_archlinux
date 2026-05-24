# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/videoframe-audiolevel.c

Source group: `group-024630-de11bb228faf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/tfliteinference.c`

- **Purpose**: Comprehensive `gst-check` coverage for `tfliteinference` behavior across input formats, tensor metadata/caps, normalization, in-place paths, model failures, timestamp propagation, and caps negotiation edge cases.
- **Important symbols/config**: `harness_new_with_model()`, `pull_output_caps()`, `build_expected_output_caps()`, `RUN_WITHOUT_LOG`, `run_uint8_input_in_place_test()`, many `GST_START_TEST(...)` cases; relies on fixed 4x4 fixtures and helper macros like `TFLITE_TEST_ASSERT_TENSOR_VALUES_*`.
- **Dependencies**: `gstcheck/gstharness`, `gst/video`, `gst/analytics`, and local `inference-utils.h` helpers for model patching, buffer generation, expected tensor filling, and assertions.
- **Integration role**: Acts as a contract test for the element’s public behavior (`caps`, `accept-caps`, tensor meta IDs/orders/types, in-place allocation assumptions, error-state handling).
- **Risks**: Heavy dependency on synthetic model files and exact caps structure semantics may make tests brittle when metadata schema evolves; log-string matching in `RUN_WITHOUT_LOG` is fragile to message wording changes.
- **Study notes**: Good reference for expected `tensors` caps encoding (`tensorgroups`/`tensor/strided`) and for how dynamic model dims (`-1`) are represented in caps but materialized concretely in runtime tensor meta.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/unixfd.c`

- **Purpose**: Validates `unixfdsink`/`unixfdsrc` transport: reconnect behavior, metadata preservation, segment/time-base handling, raw copy integrity, and large custom-meta payload transfer.
- **Important symbols/config**: `wait_preroll()`, `buffer_pad_probe_cb()`, temporary socket directory setup, `appsrc/appsink` pipelines, `handle-segment-change=true`, `wait-for-connection=true`.
- **Dependencies**: Core GStreamer, `gst/app`, GLib filesystem helpers (`g_dir_make_tmp`, `g_file_test`).
- **Integration role**: End-to-end inter-process-like transport verification over Unix domain sockets, including custom meta serialization/deserialization.
- **Risks**: Timing/state assumptions (`PLAYING` success and pull blocking) can be flaky on slow CI; socket cleanup expectations may fail if teardown ordering regresses.
- **Study notes**: The segment test is key for validating PTS continuity under base-offset changes; big-payload test probes meta-buffer embedding limits.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/uvch264demux.c`

- **Purpose**: Unit-tests `uvch264mjpgdemux` demuxing of MJPEG auxiliary payloads into H264/JPEG/YUY2 paths and robust error handling for malformed markers/aux headers.
- **Important symbols/config**: `_setup_test()`, `_teardown_test()`, `_bus_sync_handler()`, generated pad chain/event handlers via macros, fixture file constants under `UVCH264DEMUX_DATADIR`.
- **Dependencies**: `gst-check` plus external binary fixture files (`.mjpg/.h264/.jpg/.yuy2`).
- **Integration role**: Verifies pad-level routing, negotiated caps, EOS propagation to all output pads, and parser error domain/codes/messages.
- **Risks**: Exact error-message string checks are brittle; uses global mutable state across tests (careful reset required); fixture mismatch can invalidate many cases at once.
- **Study notes**: Strong negative-test matrix around JPEG marker parsing; good place to infer expected demux policy for unknown/partial aux blocks (some silently ignored, some hard error).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/vacompositor.c`

- **Purpose**: Functional test that `vacompositor` places two NV12 inputs at configured coordinates and produces expected pixel values.
- **Important symbols/config**: `on_handoff()`, `message_received()`, requested sink pads (`sink_0`, `sink_1`) with `xpos/ypos/alpha`, hard-coded expected luma/chroma bytes.
- **Dependencies**: VA compositor element availability, `gst/video` frame mapping, bus-driven main loop.
- **Integration role**: Ensures compositor geometry and blending path are correct for a minimal two-layer setup.
- **Risks**: Hardware/driver dependency (`iHD` availability); exact byte expectations may vary if color conversion behavior changes.
- **Study notes**: This is a precise pixel contract test rather than a generic “pipeline runs” test.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/vapostproc.c`

- **Purpose**: Verifies `vapostproc` output buffers can be deep-copied for raw and DMABuf paths.
- **Important symbols/config**: `raw_copy`, `dmabuf_copy`, `get_drmdma_format()` extraction of fixed DMABuf caps (`drm-format`), deep copy via `gst_buffer_copy_into(...COPY_DEEP...)`.
- **Dependencies**: `gstharness`, VA postproc element, DMABuf-capable caps from element pad template.
- **Integration role**: Guards allocator/memory semantics for downstream consumers that duplicate buffers.
- **Risks**: DMABuf copy assertion is conditional (`n_memory == 1`), so coverage depends on driver/modifier behavior.
- **Study notes**: Useful pattern for deriving negotiable DMABuf caps from pad templates and normalizing them.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/videoframe-audiolevel.c`

- **Purpose**: Stress-tests `videoframe-audiolevel` synchronization and RMS reporting across channel counts and timing irregularities.
- **Important symbols/config**: Global scenario toggles (`audiodelay`, `video_gaps`, `audio_drift`, etc.), threaded pushers `push_abuffers/push_vbuffers`, bus sync handler `on_message()` parsing `videoframe-audiolevel` element messages.
- **Dependencies**: `gst/audio`, deprecated `GValueArray` API (warnings suppressed), custom pads/events/segments.
- **Integration role**: Behavioral spec for timestamp mapping (stream/running time), message cadence, and per-channel RMS semantics.
- **Risks**: Thread scheduling and sleep-based timing can be flaky; exact float equality checks may be sensitive to implementation changes.
- **Study notes**: The queue comparison between expected video running-times and message running-times documents intended alignment policy.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/viewfinderbin.c`

- **Purpose**: Smoke test that `viewfinderbin` links and runs to EOS in a simple `videotestsrc -> viewfinderbin(video-sink=fakesink)` pipeline.
- **Important symbols/config**: `GstViewFinderBinTestContext`, context init/unset helpers, EOS wait via `gst_bus_timed_pop_filtered`.
- **Dependencies**: Core `gst-check`; no special hardware.
- **Integration role**: Basic lifecycle regression guard for element creation, property wiring, linking, and playback termination.
- **Risks**: Minimal assertions; won’t catch subtle data-path/caps issues.
- **Study notes**: Good baseline harness pattern for bin-level smoke tests.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/vkcolorconvert.c`

- **Purpose**: Validates `vulkancolorconvert` correctness for channel reorder permutations and AV12 alpha-preserving conversions.
- **Important symbols/config**: `TestFrame` fixtures for RGBA-family byte ordering, `create_black_av12_buffer()`, `create_black_rgb_family_buffer()`, `convert_buffer()` pipeline (`vulkanupload ! vulkancolorconvert ! vulkandownload`).
- **Dependencies**: Vulkan instance availability, `gst/vulkan`, `gst/video`.
- **Integration role**: Pixel-level conversion contract including passthrough behavior (`AV12 -> AV12`) and alpha semantics.
- **Risks**: Strict byte checks may vary with conversion precision except where test already tolerates near-black RGB.
- **Study notes**: Highlights distinction between true alpha formats and `x` padding formats (`RGBx` expected alpha becomes `0xff` after conversion).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/vkdeviceprovider.c`

- **Purpose**: Tests Vulkan device provider enumeration and that device-created sink elements bind to the expected physical device.
- **Important symbols/config**: `vulkan_sink_device_provider()` with filter `video/x-raw(memory:VulkanImage)`, property inspection for `"physical-device"`, pipeline `videotestsrc ! vulkanupload ! <device sink>`.
- **Dependencies**: Vulkan runtime/devices, GStreamer device monitor/provider infrastructure.
- **Integration role**: Verifies device provider metadata and device-to-element wiring consistency.
- **Risks**: Environment dependent (no devices -> warning only); test passes without strict failure in device-less CI.
- **Study notes**: Useful reference for property-type gating before assuming Vulkan-specific device capabilities.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/vkdownload.c`

- **Purpose**: Regression and roundtrip tests for `vulkandownload`, especially stride/layout correctness and multiplane handling.
- **Important symbols/config**: `cmp_buffers()`, `create_stride_test_vulkan_image_buffer()` (searches odd resolutions with padded rowPitch), `create_multiplane_vulkan_image_buffer()`, roundtrip helper over `I420/A420/NV12/AV12`.
- **Dependencies**: Vulkan device APIs (`vkGetImageSubresourceLayout`), `gstharness`, video meta/memory invariants.
- **Integration role**: Catches bugs where source Vulkan image layout was incorrectly reused for destination raw layout; validates one-memory-per-plane assumptions and data fidelity.
- **Risks**: Hardware-specific layout behavior means stride-regression test may skip if no suitable padded layout is found.
- **Study notes**: High-value reference for constructing Vulkan image-backed `GstBuffer` with explicit `GstVideoMeta` offsets/strides.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/vkh264enc.c`

- **Purpose**: Tests `vulkanh264enc` encode flow for supported H.264 profiles (`main`, `constrained-baseline`, `constrained-high`).
- **Important symbols/config**: `check_enc_available()` introspects src pad template `profile` field; `harness_new()` pipeline includes `h264parse`; per-profile sink caps via `set_sink_caps()`.
- **Dependencies**: Vulkan encoder availability and profile exposure in caps.
- **Integration role**: Capability-aware encode smoke/regression test ensuring buffers are produced under advertised profiles.
- **Risks**: Only checks buffer presence/mappability, not bitstream conformance; conditional skips may hide regressions in partially supported environments.
- **Study notes**: Good pattern for dynamically gating tests based on advertised caps lists/string values.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/vkupload.c`

- **Purpose**: Validates `vulkanupload` roundtrip fidelity for multiple formats/resolutions and padded-stride RGBA inputs.
- **Important symbols/config**: format matrix (`NV12/AV12/RGBA/I420/Y42B/Y444/GRAY8`), `run_test()`, `cmp_buffers()`, custom stride fixture (`STRIDE_TEST_INPUT_STRIDE` with `GstVideoMeta`).
- **Dependencies**: Vulkan instance availability, `vulkanupload` plus `vulkandownload` for image path validation.
- **Integration role**: Ensures upload preserves raw content when moving to VulkanBuffer/VulkanImage memory and back.
- **Risks**: Bytewise comparisons can fail if future format handling introduces normalization; broad matrix may be expensive/flaky on constrained GPUs.
- **Study notes**: The padded-stride case specifically guards against ignoring `GstVideoMeta` stride during upload.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/vmaf.c`

- **Purpose**: Verifies `vmaf` element emits per-frame VMAF element messages with expected metadata fields and valid score extraction.
- **Important symbols/config**: `TestData`, bus handlers `on_message_cb()/on_element_message()`, `run_vmaf_test()`, pipeline with `v.ref_sink` and `v.dist_sink`, `frame-message=true`.
- **Dependencies**: VMAF plugin path and ability to run dual synchronized test sources in I420.
- **Integration role**: Message-contract test for analytics reporting rather than score-quality thresholding.
- **Risks**: `GST_MESSAGE_WARNING/ERROR` hard-fail via `g_assert_not_reached()` can make unrelated environment warnings fatal.
- **Study notes**: `check_additional_metrics` argument exists but is unused in current implementation (potential future expansion hook).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/voaacenc.c`

- **Purpose**: Tests `voaacenc` output framing and caps for both `adts` and `raw` AAC stream formats.
- **Important symbols/config**: manual pad harness (`setup_voaacenc()`), audio input caps fixed to 48kHz stereo S16, parsing ADTS header bits and `codec_data` for raw mode, global `buffers` list from `gst-check`.
- **Dependencies**: `voaacenc` element and gst-check pad test utilities.
- **Integration role**: Validates encoded output count, basic header correctness, and non-empty payload data for batch push + EOS flush.
- **Risks**: Tight bit-level assumptions can break with encoder behavior changes; uses globals (`mysrcpad/mysinkpad`, `buffers`) requiring strict cleanup discipline.
- **Study notes**: Demonstrates direct ADTS header validation and AAC AudioSpecificConfig sanity checks from negotiated caps.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/voamrwbenc.c`

- **Purpose**: Tests `voamrwbenc` framing/timestamping for aligned and near-boundary sample counts.
- **Important symbols/config**: fixed `band-mode=0`, mono 16kHz S16 input caps, expected frame size `18` bytes per output packet, expected `20ms` timestamp/duration cadence.
- **Dependencies**: `voamrwbenc` element and gst-check pad harness.
- **Integration role**: Ensures packetization and timing remain consistent across exact/misaligned input sizes (`3200`, `3199`, `3201` samples).
- **Risks**: Mode-specific constants (size/TOC checks) are tightly coupled to current encoder mode configuration.
- **Study notes**: `nbuffers = (sample_count + 319) / 320` reflects 20ms frame granularity at 16kHz.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/vp9parse.c`

- **Purpose**: Ensures `vp9parse` splits superframes into frame-aligned outputs when downstream requests `alignment=frame`, regardless of upstream alignment declaration.
- **Important symbols/config**: `run_split_superframe_with_caps()`, fixture arrays from `vp9parse.h`, checks for `DECODE_ONLY`/`DELTA_UNIT` flags and parsed caps (`width/height/profile`).
- **Dependencies**: `gstharness`, embedded VP9 fixture bitstreams (`profile_0_frame*` symbols).
- **Integration role**: Defines parser output behavior under alignment negotiation and validates first-frame caps derivation.
- **Risks**: Fixture-coupled expected lengths/flags can break if parser policy or sample data changes.
- **Study notes**: Good reference for expected semantics of intermediate superframe parts (first split marked decode-only).

