# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/pipelines/avfassetsrc-supplemental.c

Source group: `group-024644-7e8902684a37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/pipelines/avfassetsrc-partial.c`

- **Purpose**: Validates partial track support behavior of `avfassetsrc` on Apple platforms: unsupported track types must not block supported tracks, and unlinked pads must not prevent playback.
- **Key symbols/config**:
  - `TrackResult`, `PipelineResult`, `PipelineContext`, `SinkWatch` track per-stream buffers/EOS/errors.
  - `run_pipeline_for_uri()` builds dynamic pipelines with optional `src.audio` / `src.video` links.
  - `assert_supported_track()` vs `assert_unsupported_track()` encode expected behavior.
  - Tests: `test_avfassetsrc_vp8_aac_partial`, `test_avfassetsrc_h264_opus_partial`, `test_avfassetsrc_h264_aac_partial`.
  - Uses `gst_check_run_suite_nofork()` due to AVFoundation/CoreFoundation fork-safety constraints.
- **Dependencies**:
  - GStreamer check framework, `avfassetsrc`, `queue`, `fakesink`.
  - Apple wrapper path via `gst_macos_main_simple()` when `TARGET_OS_OSX`.
  - Test assets under `GST_TEST_FILES_PATH` (`vp8_aac.mp4`, `h264_opus.mp4`, `h264_aac.mp4`).
- **Integration role**: Regression coverage for AppleMedia source pad behavior under mixed codec support and partial pad connection topologies.
- **Risks**:
  - Error assertions depend on runtime codec support assumptions (e.g., VP8/Opus unsupported by AVAssetReader) that may vary across OS/runtime revisions.
  - 5-second timeout may be tight on slow CI hosts.
- **Study notes**:
  - Good reference for per-pad EOS verification via sink pad probes plus handoff counters.
  - Demonstrates skip-on-missing-elements and skip-on-missing-media-file strategy.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/pipelines/avfassetsrc-supplemental.c`

- **Purpose**: Probes behavior around supplemental VideoToolbox decoders (VP9/AV1) and ensures `avfassetsrc` behavior remains coherent whether hardware support exists pre/post registration.
- **Key symbols/config**:
  - `pipeline_error_is_cannot_decode()` classifies expected decode failures via message substring matching.
  - `register_supplemental_decoder()` conditionally calls `VTRegisterSupplementalVideoDecoderIfAvailable`:
    - Direct call when symbol available at build SDK level.
    - `dlsym` fallback when not available at compile time.
  - `run_supplemental_codec_test()` compares `VTIsHardwareDecodeSupported()` before/after pipeline run and optional manual registration.
  - Tests: `test_avfassetsrc_vp9_supplemental`, `test_avfassetsrc_av1_supplemental`.
- **Dependencies**:
  - GStreamer check, VideoToolbox APIs, optional `dlfcn`.
  - Apple target macros (`TARGET_OS_OSX/IOS/TV/VISION`) and SDK version macros.
- **Integration role**: Guards AppleMedia behavior against OS/SDK matrix differences and supplemental decoder registration semantics.
- **Risks**:
  - Heuristic error matching via localized/variant error strings can become brittle.
  - Hardware support detection may vary by device class and OS build, so assertions are intentionally conservative.
- **Study notes**:
  - Useful pattern for runtime symbol gating across mixed SDK/runtime availability.
  - Encodes “do not fail on expected decode absence” while still catching contradictory support states.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/pipelines/ipcpipeline.c`

- **Purpose**: Large multi-process integration/stress suite for `ipcpipelinesrc`/`ipcpipelinesink`, validating data/event/query/state/error behavior, dynamic reconfiguration, and crash recovery.
- **Key symbols/config**:
  - `TestFeatures` bitmask drives matrixed scenarios (source type, AV vs A-only, split sinks, live, recovery modes, caps filtering, induced errors).
  - Core harness: `test_base(...)` orchestrates process topology, pipes/socketpair setup, source/sink pipeline creation, callbacks, lifecycle, teardown, and leak checks.
  - Source builders: `create_test_source`, `create_wavparse_source_loc`, `create_mpegts_source_loc`.
  - Sink builder: `create_sink` with optional `identity error-after`, `capsfilter`, sync mode.
  - Extensive callback families for each behavior class:
    - play/pause, flushing seek/segment seek, seek stress
    - upstream queries, messages, EOS, reverse playback
    - tags, navigation, reconfigure
    - state changes and state-change stress
    - serialized query, non-serialized event, metadata transfer
    - source hot-swap and dynamic pipeline-change stress
    - slave/master crash and recovery paths
  - Global weak-ref tracking (`weak_refs`) validates ipcpipeline element destruction at end.
  - Suite timeout set to 180s; many tests selectively skipped for unsupported mode/source combinations.
- **Dependencies**:
  - POSIX process/IPC APIs (`fork`, `pipe/socketpair`, signals, `waitpid`, `flock`), GStreamer check, navigation API.
  - Sample media files: `../../tests/files/sine.wav`, `../../tests/files/test.ts`.
- **Integration role**: Acts as system-level contract test for IPC transport semantics and resilience under real scheduling/failure conditions.
- **Risks**:
  - High flakiness potential from timing/signal/process interactions (`g_timeout_add`, async state changes, deliberate crashes).
  - Heavy dependence on Unix process semantics; portability constraints.
  - Very broad monolithic test file increases maintenance complexity.
  - Notable code smell: `check_success_source_tags()` appears to index `tags_sent` inconsistently (`tags_sent[n]` on 2D array), suggesting weak/incorrect assertion coverage.
- **Study notes**:
  - This file is effectively a reusable IPC pipeline test framework plus many scenario modules.
  - `EXCLUSIVE_CALL` and `two_streams` logic are central to avoiding duplicate actions in dual-stream flows.
  - Recovery tests rely on pre-forked spare processes (not post-crash fork) due to GStreamer/fork subtleties.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/pipelines/mxf.c`

- **Purpose**: End-to-end mux/demux sanity tests for `mxfmux ! mxfdemux` across codec combinations and multi-stream layouts.
- **Key symbols/config**:
  - `get_mpeg2enc_element_name()` picks `mpeg2enc` or fallback `avenc_mpeg2video`.
  - `run_test()`:
    - Builds pipeline from string, enables `async-handling`.
    - Hooks `demux` `pad-added` to count output streams.
    - Runs to EOS, asserts no warnings/errors and exact expected pad count.
  - Tests cover:
    - MPEG-2 video
    - raw video + raw audio
    - raw video stride transformation edge case
    - JPEG2000 + A-law
    - DNxHD + MP3 (+ parser)
    - H.264 + raw audio
    - multiple A/V streams (expects 5 demux pads)
- **Dependencies**:
  - GStreamer check and whichever codec elements are present (`openjpegenc`, `alawenc`, `avenc_dnxhd`, `lamemp3enc`, `x264enc`, etc.).
- **Integration role**: Validates interop between muxer and demuxer, especially stream enumeration and mixed-codec track handling.
- **Risks**:
  - Behavior is availability-sensitive; many tests silently return when plugins missing.
  - Assumes strict pad-count determinism across plugin versions.
- **Study notes**:
  - Compact template for “pipeline string + dynamic pad count” validation.
  - Good smoke-level coverage; not a bitstream-level content validator.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/pipelines/streamheader.c`

- **Purpose**: Verifies GDP streamheader/tag propagation correctness through `multifdsink` clients (single emission semantics, correct Vorbis header handling).
- **Key symbols/config**:
  - `test_multifdsink_gdp_tag`: ensures TAG event appears once on depayloaded stream.
  - `test_multifdsink_gdp_vorbisenc` (guarded by `HAVE_VORBIS`):
    - Checks exactly three Vorbis header buffers (`GST_BUFFER_FLAG_HEADER`) are represented in caps `streamheader`.
    - Verifies each incoming header buffer matches one streamheader buffer byte-for-byte.
  - Uses OS-specific `pipe` compatibility handling (`_pipe` on Windows).
- **Dependencies**:
  - GStreamer check, GDP pay/depay elements, `multifdsink`, `fdsrc`, optional `vorbisenc`.
  - Compile guards: `!GST_DISABLE_PARSE`, optional `HAVE_VORBIS`.
- **Integration role**: Regression coverage for metadata/header duplication issues in multi-client GDP transport paths.
- **Risks**:
  - Uses global counters (`n_tags`, `n_in_caps`) without explicit reset inside each test body.
  - Relies on pipe-based local transport timing; generally stable but environment-dependent.
- **Study notes**:
  - Useful reference for validating caps `streamheader` content against observed header buffers.
  - Demonstrates event + buffer probe composition on depayloader output pad.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/pipelines/vp9parse-vpcc.c`

- **Purpose**: Confirms `vp9parse` sets/preserves VP9 `level` in caps correctly for vpcC-related negotiation paths.
- **Key symbols/config**:
  - `require_elements_or_skip()` with optional strict mode via `GST_REQUIRE_TEST_ELEMENTS`.
  - `run_parse_and_get_caps_with_level(level_str)` builds `videotestsrc ! vp9enc ! vp9parse` pipelines (optionally forcing upstream level) and returns parser src caps.
  - `test_vp9parse_vpcc_level_estimated_from_caps`:
    - Removes `level` from observed caps.
    - Recomputes expected via `gst_codec_utils_vp9_estimate_level_idc_from_caps` + `gst_codec_utils_vp9_get_level`.
    - Asserts parser-advertised level matches estimation.
  - `test_vp9parse_vpcc_level_passthrough`: forced level must pass through unchanged.
- **Dependencies**:
  - GStreamer check, `gstbaseparse`, `gstpbutils` codec utils, elements `vp9enc` and `vp9parse`.
- **Integration role**: Guards parser caps semantics important for downstream container/muxing and decoder capability matching.
- **Risks**:
  - Depends on encoder/parser caps behavior remaining aligned with codec-utils estimation logic.
- **Study notes**:
  - Clean pattern for validating derived caps fields by stripping field and re-estimating from remaining caps.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/pipelines/vtdec-output-paths.c`

- **Purpose**: Validates `vtdec` output correctness across memory paths (system memory, GLMemory, VulkanImage), including byte-level frame equivalence after download.
- **Key symbols/config**:
  - `PipelineResult` stores buffer/eos/error plus collected sample buffers and caps.
  - `run_pipeline()` generic executor:
    - optional appsink sample collection (`new-sample`)
    - timeout/bus/error handling
    - in-process state transitions (`PAUSED` then `PLAYING`).
  - `run_vtdec_pipeline_test()` checks successful decode and sink activity for a pipeline tail.
  - `run_vtdec_sample_collection_pipeline()` captures `VTDEC_COMPARE_FRAMES` frames for comparison.
  - `compare_video_buffers()` maps planes and compares row bytes with stride-aware iteration.
  - `compare_pipeline_results()` enforces caps intersection and frame-by-frame equality.
  - Tests:
    - system memory output
    - GL memory output path
    - Vulkan image output path
    - GL download equivalence vs system memory
    - Vulkan download equivalence vs system memory
  - `EnvOverride` helper conditionally sets `MVK_CONFIG_USE_METAL_ARGUMENT_BUFFERS=0` (workaround for MoltenVK issue noted in comments) without overriding user-provided value.
  - Uses `gst_check_run_suite_nofork()`; macOS entry via `gst_macos_main_simple()`.
- **Dependencies**:
  - Apple VideoToolbox decoder (`vtdec`), optional GL/Vulkan plugin stack (`glcolorconvert`, `gldownload`, `vulkancolorconvert`, `vulkandownload`), `appsink`.
  - Input file `GST_TEST_FILES_PATH/test.ts`.
- **Integration role**: Strong regression net for cross-memory decode/render paths and GPU interop consistency.
- **Risks**:
  - Byte-exact frame comparison may be sensitive to implementation changes if formats/conversion paths differ subtly.
  - GPU/Vulkan availability and driver/runtime differences can affect reproducibility; test mitigates via element-availability checks and workaround env control.
- **Study notes**:
  - Solid example of deterministic cross-path validation by comparing downloaded frames against a software-visible baseline.
  - Timeout increased to 10s and sample-limited collection helps keep tests bounded.

