# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/libs/vkcodecparams_h265.c

Source group: `group-024642-3d80ce7a4bc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/libs/vkcodecparams_h265.c`
- **Purpose:** Supplies static H.265 std-parameter structs and one compressed slice payload for Vulkan video decode tests (320x240 blue box).
- **Important symbols/config:** `h265_std_vps`, `h265_std_sps`, `h265_std_pps`, plus linked sub-structs (`h265_std_ptl`, `h265_std_pbm`, `h265_std_sps_vui`, `h265_std_hrd`) and `h265_slice[]`.
- **Dependencies:** Vulkan Video Std headers/types (`StdVideoH265*`) and decoder tests that include this `.c` directly.
- **Integration role:** Used by decode/encode test code to seed session parameters and decode-info chains without runtime bitstream parsing.
- **Risks:** Global mutable structs are edited by other tests (e.g., encode setup), so include-order/shared-state coupling can cause side effects.
- **Study notes:** The struct graph mirrors Vulkan `pNext`/pointer-style parameter wiring; this file is essentially test fixture data.

## `.../vkcodecparams_vp9.c`
- **Purpose:** Provides two VP9 OBU byte arrays representing test frames.
- **Important symbols/config:** `vp9_obu[]` (first frame), `vp9_obu_2[]` (follow-up frame referencing prior decode state).
- **Dependencies:** Consumed by VP9 Vulkan decode tests.
- **Integration role:** Minimal fixture source; enables deterministic decoder input without container/parsing layers.
- **Risks:** Raw offsets in consuming tests must match exact payload layout; any byte change invalidates hard-coded header/tile offsets.
- **Study notes:** No parser logic here, only binary fixtures.

## `.../vkcommandpool.c`
- **Purpose:** Validates Vulkan command-pool creation and command-buffer recycle behavior in GStreamer Vulkan.
- **Important symbols/config:** `setup/teardown`, `test_new`, `test_recycle`, `buffer_track_destroy()` using miniobject qdata destroy notify.
- **Dependencies:** `gst/check`, `gst/vulkan`; requires usable Vulkan instance/device/queue.
- **Integration role:** Library-level lifecycle regression test for command pools and buffer reuse semantics.
- **Risks:** Queue selection uses `(family=0,id=0)` with comment “may be wrong”; hardware variability may affect robustness.
- **Study notes:** Recycle test checks that unref returns buffer to pool (no finalize), a subtle ownership contract.

## `.../vkdevice.c`
- **Purpose:** Tests Vulkan device object construction and physical-device API-version checks.
- **Important symbols/config:** `test_device_new`, `test_physical_device_version`.
- **Dependencies:** GStreamer Vulkan instance/device/physical-device APIs.
- **Integration role:** Basic correctness guard around object properties and version comparison helpers.
- **Risks:** Assumes physical device index `0` exists; skips only if instance open fails.
- **Study notes:** Version test asserts monotonic behavior (`minor-1` true, `minor+1` false).

## `.../vkformat.c`
- **Purpose:** Verifies `gst_vulkan_format_from_video_info_2()` mapping across formats/tiling/multi-planar paths.
- **Important symbols/config:** `test_format_from_video_info_2`; checks NV12 split planes vs single multi-planar format; RGBA/GRAY8 cases; usage flags path.
- **Dependencies:** `gst/video`, Vulkan format enums, Vulkan device capabilities.
- **Integration role:** Protects format negotiation correctness used by Vulkan memory/image allocators.
- **Risks:** Expected VkFormat outcomes may differ on unsupported platforms/drivers if capability filtering changes.
- **Study notes:** Good reference for when GStreamer chooses per-plane images vs a single multi-planar image.

## `.../vkimage.c`
- **Purpose:** Tests Vulkan image memory allocation, image-view creation/caching, and concurrent view access.
- **Important symbols/config:** `create_image_mem()`, `test_image_new`, `test_image_view_new/get/stress`; stress params `N_THREADS=2`, `N_MEMORY=4`, `N_OPS=512`.
- **Dependencies:** Vulkan image memory APIs + `gstharness` stress-thread helpers.
- **Integration role:** Exercises both structural correctness (sizes/requirements) and thread-safety of image-view retrieval.
- **Risks:** Stress timing uses sleeps/atomics; potential flakiness under heavy CI load.
- **Study notes:** `gst_vulkan_get_or_create_image_view()` is expected to be idempotent and safe under contention.

## `.../vkimagebufferpool.c`
- **Purpose:** Validates Vulkan image buffer-pool behavior, plane-memory offsets, and (optionally) Vulkan video decode profile integration.
- **Important symbols/config:** `create_buffer_pool()`, `assert_multi_memory_plane_offsets()`, `test_image`, `test_multi_memory_plane_offsets`, optional `test_vulkan_profiles` and `test_decoding_image`.
- **Dependencies:** Buffer-pool config APIs, Vulkan image memory caps features, optional `GST_VULKAN_HAVE_VIDEO_EXTENSIONS`.
- **Integration role:** Bridges generic buffer-pool mechanics with video decode-specific caps/profile setup.
- **Risks:** Queue selection ignores `expected_flags` parameter; decode test depends on real decode-capable queue/driver and may early-return.
- **Study notes:** Plane-offset assertions verify that per-plane `GstMemory` layout aligns with `GstVideoMeta.offset[]`.

## `.../vkinstance.c`
- **Purpose:** Covers instance lifecycle, version negotiation, requested API version behavior, and extension enable/disable flow.
- **Important symbols/config:** `test_instance_*` set; extension probe uses `VK_KHR_SURFACE_EXTENSION_NAME`.
- **Dependencies:** GStreamer Vulkan instance management APIs.
- **Integration role:** Foundational tests for instance feature/version plumbing used by all higher Vulkan tests.
- **Risks:** Property name typo risk: sets `"requested_api_minor"` while major uses `"requested-api-major"` style; depends on property aliases existing.
- **Study notes:** Tests purposely gate advanced checks behind successful `gst_vulkan_instance_open()`.

## `.../vkmemory.c`
- **Purpose:** Verifies Vulkan buffer-memory allocation wrapper (`GstVulkanBufferMemory`) and size/requirements invariants.
- **Important symbols/config:** `test_buffer_mem_allocate`, `check_size()`.
- **Dependencies:** Vulkan buffer allocation APIs in GStreamer.
- **Integration role:** Low-level allocator sanity check that upstream pools and copy operations rely on.
- **Risks:** Only tests host-visible transfer usage; limited coverage of other memory property/usage combinations.
- **Study notes:** Confirms both wrapper memory object and underlying `vk_mem` report sensible sizes.

## `.../vkvideodecode.c`
- **Purpose:** End-to-end Vulkan video decode tests for H.264/H.265/VP9/AV1 using handcrafted std structs and compressed slices/OBUs.
- **Important symbols/config:** queue discovery (`setup_queue`, `_choose_queue`), output buffer provisioning (`get_output_buffer`), GPU→CPU validation (`download_and_check_output_buffer`), codec tests `test_*_decoder`.
- **Dependencies:** Private Vulkan decoder utilities (`gstvkdecoder-private.h`, `gstvkvideoutils-private.h`), Vulkan video KHR decode structs, included fixture `.c` files.
- **Integration role:** Core functional coverage for decoder session setup, parameter updates, slice submission, DPB/reference handling, and decoded pixel verification.
- **Risks:** Strongly hardware/driver dependent; many early returns if decode queues/features absent. Hard-coded expected NV12 blue values and header offsets can break with fixture changes.
- **Study notes:** Useful map of Vulkan decode `pNext` chains and per-codec picture-info wiring in GStreamer.

## `.../vkvideoencodeav1.c`
- **Purpose:** AV1 Vulkan encoder tests covering key-only, inter, and bi-predictive scenarios with parser-based output validation.
- **Important symbols/config:** `GstVulkanAV1EncoderFrame`, `setup_av1_encoder()`, `encode_frame()`, `check_av1_obu*()`, tests `test_encoder_av1_key/inter/inter_bi`.
- **Dependencies:** `gstav1parser`, shared encode helpers from `vkvideoencodebase.c`, Vulkan AV1 encode KHR structs.
- **Integration role:** Validates AV1 session-parameter creation, rate-control chaining, reference slot signaling, and encoded bitstream structural correctness.
- **Risks:** Uses global parser/pools/queues from included base file; state coupling across tests. Driver capability gating (bi-directional support) causes conditional coverage.
- **Study notes:** Includes explicit workaround comment for NVIDIA crash if `referenceNameSlotIndices` not initialized to `-1`.

## `.../vkvideoencodebase.c`
- **Purpose:** Shared helper layer for Vulkan encode tests: queue selection, input pool/image pool creation, synthetic NV12 frame generation, and buffer-to-image upload.
- **Important symbols/config:** globals (`instance`, `video_queue`, `graphics_queue`, `device`, `img_pool`, `buffer_pool`, `exec`, `in_info`, `out_info`), `setup_queue()`, `generate_input_buffer()`, `upload_buffer_to_image()`.
- **Dependencies:** GStreamer Vulkan core + private encoder header `gstvkencoder-private.h`.
- **Integration role:** Central test infrastructure included directly by codec-specific encode tests to avoid duplication.
- **Risks:** File-scope statics become shared mutable state across includers; potential cross-test contamination. Upload path manually manages barriers/layouts and can fail subtly on API changes.
- **Study notes:** Establishes canonical synthetic “blue NV12” source used across encode/decode validation.

## `.../vkvideoencodeh264.c`
- **Purpose:** H.264 Vulkan encoder tests for I, I/P, and I/P/B sequences, with NAL-type validation and session-parameter retrieval checks.
- **Important symbols/config:** `GstVulkanH264EncodeFrame`, `setup_h264_encoder()`, `encode_frame()`, `check_h264_session_params()`, tests `test_encoder_h264_i/_i_p/_i_p_b`.
- **Dependencies:** `gsth264parser`, included `vkvideoencodebase.c` and `vkcodecparams_h264.c`.
- **Integration role:** Exercises codec-specific encode picture/slice structs and reference list wiring on top of shared encode infra.
- **Risks:** Comment notes possible deadlock behavior around `.is_reference`; indicates fragile driver interactions. Assumes SPS/PPS IDs and parser behavior for generated output.
- **Study notes:** Demonstrates mapping from frame-type/reference intent to `StdVideoEncodeH264*` and Vulkan encode `pNext` chains.

## `.../vkvideoencodeh265.c`
- **Purpose:** H.265 Vulkan encoder tests analogous to H.264 (I, I/P, I/P/B), including VPS/SPS/PPS parameter setup and NAL parsing checks.
- **Important symbols/config:** `GstVulkanH265EncodeFrame`, `setup_h265_encoder()`, `encode_frame()`, `check_h265_session_params()`, tests `test_encoder_h265_i/_i_p/_i_p_b`.
- **Dependencies:** `gsth265parser`, math/util helpers, included base helpers and `vkcodecparams_h265.c`.
- **Integration role:** Validates HEVC-specific syntax struct population (short-term ref pic set, ref lists, picture type mapping) and output NAL classes.
- **Risks:** Apparent type/flag mismatch in rate-control init (`VK_STRUCTURE_TYPE_VIDEO_ENCODE_H264_RATE_CONTROL_INFO_KHR` used in H.265 path) could hide bugs if not caught by compiler/runtime checks.
- **Study notes:** Dynamically adapts SPS/PPS fields to encoder capability bits (CTB/TB sizes), making this file a capability-driven config example.

## `.../vkwindow.c`
- **Purpose:** Basic test for Vulkan window creation bound to a display/instance.
- **Important symbols/config:** `test_window_new`; macOS-specific main path uses `gst_macos_main_simple`.
- **Dependencies:** Vulkan display/window APIs and platform conditional compilation.
- **Integration role:** Ensures window object property wiring and macOS test bootstrap behavior.
- **Risks:** Runtime depends on platform GUI setup; macOS path is special-cased to avoid NSApplication issues.
- **Study notes:** Good reference for cross-platform `GST_CHECK_MAIN` handling around UI-dependent tests.

## `.../vp8parser.c`
- **Purpose:** Parser regression tests for VP8 key/inter frame header extraction.
- **Important symbols/config:** large fixture arrays `vp8_frame_data_0/1`, tests `test_vp8_parse_key_frame`, `test_vp8_parse_inter_frame`.
- **Dependencies:** `gstvp8parser` codecparser library.
- **Integration role:** Validates parser stateful behavior across keyframe then interframe and specific decoded header fields/probabilities.
- **Risks:** Hard-coded expected parser internals may break on parser behavior changes even if output remains acceptable.
- **Study notes:** Inter-frame test intentionally parses keyframe first to seed parser state, reflecting VP8 dependency on prior context.

## `.../vp9bitwriter.c`
- **Purpose:** Tests VP9 superframe index writing and parser round-trip verification.
- **Important symbols/config:** `vp9_frames` fixtures + `vp9_frames_size[]`, `test_vp9_bitwriter_superframe`.
- **Dependencies:** `gstvp9bitwriter` and `gstvp9parser`.
- **Integration role:** Couples writer and parser validation: generated superframe index must parse and frame headers remain readable.
- **Risks:** Large static fixtures and fixed sizes make test brittle to fixture edits; stack buffer sizing (`data[4096]`) assumes bounded payload.
- **Study notes:** Confirms expected superframe metadata fields (`bytes_per_framesize`, frame count, index size).

## `.../vp9parser.c`
- **Purpose:** Parser test for VP9 superframe index extraction from a single superframe blob.
- **Important symbols/config:** `vp9_frame_data[]`, `test_vp9_parse_superframe`.
- **Dependencies:** `gstvp9parser`.
- **Integration role:** Lightweight parser sanity check complementary to the bitwriter test.
- **Risks:** Only tests superframe-info path (not full decode header semantics for each embedded frame).
- **Study notes:** Expected parsed sizes (1333, 214) and index properties are explicit regression anchors.

