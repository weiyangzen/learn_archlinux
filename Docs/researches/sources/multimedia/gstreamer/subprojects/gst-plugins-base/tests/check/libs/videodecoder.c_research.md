# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/videodecoder.c

Source group: `group-024843-83f375bd7289`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/video.c`

- **Purpose:** Large conformance/regression suite for `libgstvideo` primitives: format descriptors, caps↔info conversion, packing/unpacking, colorimetry/HDR metadata, converter behavior, overlay composition, alignment/meta math, DMA-DRM handling, and geometry transform helpers.
- **Important symbols/configuration:**  
  - Legacy layout oracle: `paintinfo`, `fourcc_list`, `paint_setup_*()`, `fourcc_get_size()` validate modern `GstVideoInfo` against historical videotestsrc packing rules.  
  - Format/packing checks: `test_video_formats*`, `test_video_pack_unpack2`, `UNPACK_FRAME`/`PACK_FRAME`, `compare_frame()`.  
  - Conversion/scaling/chroma paths: `run_video_color_convert()`, `test_video_size_convert`, `test_video_convert*`, `test_video_chroma*`, multithreading via `GST_VIDEO_CONVERTER_OPT_THREADS`.  
  - Overlay/composition behavior: `test_overlay_composition*`, `test_overlay_blend*` (caching, premultiplied/global alpha, clipping).  
  - Metadata/interop: `test_hdr`, `test_info_dma_drm`, `test_video_meta_serialize`, `test_video_meta_transform_matrix_*`.  
  - Stability guard: `test_video_format_enum_stability` asserts `GST_VIDEO_FORMAT_Y210 == 82`.
- **Dependencies:** `gst/check/gstcheck.h`, `gst/video/video.h`, `gst/video/gstvideometa.h`, `gst/video/video-overlay-composition.h`, GLib containers/timers/main-loop, optional Valgrind guards.
- **Integration role:** Acts as API contract tests for `gst-plugins-base` video library internals and public behavior; catches ABI/API regressions across many formats and metadata pathways.
- **Risks/blind spots:**  
  - Very broad file with timing loops (`TIME` macros) can be slow/noisy under constrained CI.  
  - Hardcoded enum numeric stability test is intentionally brittle on format insertion changes.  
  - `is_equal_primaries_coord()` has `a->Ry == a->Ry` (self-compare), so Ry mismatches are not detected there.  
  - Many checks depend on exact rounding/alignment semantics; implementation changes may break tests even when behavior is arguably acceptable.
- **Study notes:** Start from `video_suite()` to map domains, then read helper structs/macros (`paintinfo`, `ConvertResult`, transform matrix helpers) before diving into individual tests.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/videoanc.c`

- **Purpose:** Focused tests for ancillary/VBI APIs: parse and encode ANC packets for 8-bit (`UYVY`) and 10-bit (`v210`) line formats.
- **Important symbols/configuration:**  
  - Core APIs: `gst_video_vbi_parser_new/add_line/get_ancillary/free`, `gst_video_vbi_encoder_new/add_ancillary/write_line/free`.  
  - Test vectors: manually crafted ADF/DID/SDID/DC/checksum payloads, validated via `GstVideoAncillary` and `GST_VIDEO_ANCILLARY_DID16`.
- **Dependencies:** `gst/gst.h`, `gst/check/gstcheck.h`, `gst/video/video.h`, endian write helper `GST_WRITE_UINT32_LE`.
- **Integration role:** Verifies parser/encoder interoperability and ordering behavior (luma/chroma packet extraction) for SDI-style ANC payload handling.
- **Risks/blind spots:**  
  - Uses hand-built byte/word layouts and fixed line buffer sizes tied to width/format; easy to break when refactoring packing assumptions.  
  - Mostly happy-path coverage (limited malformed-checksum/error-path assertions).
- **Study notes:** Compare `parse_*` and `encode_*` pairs to understand expected wire representation and round-trip guarantees.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/videodecoder.c`

- **Purpose:** Behavioral tests for `GstVideoDecoder` base class using a custom fake decoder (`GstVideoDecoderTester`) and pad/harness-driven event-buffer sequencing.
- **Important symbols/configuration:**  
  - Custom decoder hooks: `start/stop/flush/set_format/parse/handle_frame`; toggles `set_output_state`, `subframe_mode`, keyframe/delta logic.  
  - Test infra: `setup_videodecodertester()`, `create_test_buffer()`, `send_startup_events()`, globals `buffers`/`events` from gst-check harness behavior.  
  - Coverage areas: caps query negotiation (fixed/range/custom `getcaps`), forward/backward playback, segment limits/EOS, flush semantics, tag/event ordering, gap handling, packetized/subframe combinations, ROI meta propagation/copy safety.
- **Dependencies:** `gst/check/gstcheck.h`, `gst/check/gstharness.h`, `gst/video/video.h`, `gst/app/app.h`, `GstAdapter`, `GstVideoCodecFrame` lifecycle APIs.
- **Integration role:** Validates contract of `GstVideoDecoder` subclass interactions (frame caching/release, pending events, default caps on gaps, subframe assembly) used by real decoder plugins.
- **Risks/blind spots:**  
  - Global mutable test state (`events`, shared pad globals) makes ordering/lifetime correctness critical.  
  - Subframe/meta test has `if (mode &= MODE_META_ROI)` (assignment) at end; works as truthy check but is typo-prone and can hide intent.  
  - Many assertions depend on exact event ordering and timestamp math; small base-class policy changes can cascade failures.
- **Study notes:** Read `gst_video_decoder_tester_handle_frame()` first; most tests are validating edge cases of that behavior against base-class machinery.

