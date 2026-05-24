# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstvp9statefulparser.h

Source group: `group-024381-c689d5d4150a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstvp8picture.c`
- **Purpose:** Implements VP8 picture mini-object allocation/type registration (`GstVp8Picture`) for decoder pipelines.
- **Important symbols/configuration:** `GST_DEFINE_MINI_OBJECT_TYPE(GstVp8Picture, gst_vp8_picture)`; `gst_vp8_picture_new()` allocates with `g_new0` and initializes via `gst_mini_object_init(..., gst_codec_picture_free)`.
- **Dependencies:** `gstvp8picture.h`, internal `gstcodecpicture-private.h`, GStreamer mini-object runtime.
- **Integration role:** Provides the concrete constructor used by VP8 decoder code to create per-frame picture metadata holders.
- **Risks:** Lifecycle correctness depends on mini-object ref/unref discipline in callers; free path is delegated to `gst_codec_picture_free`.
- **Study notes:** File is intentionally minimal; ownership/model behavior is mostly defined in shared `GstCodecPicture` internals and header inline helpers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstvp8picture.h`
- **Purpose:** Public VP8 picture API and struct layout for stateless/stateful decode helpers.
- **Important symbols/configuration:** `GstVp8Picture` embeds `GstCodecPicture`; carries `GstVp8FrameHdr frame_hdr`; raw bitstream pointer fields `data`/`size` are explicitly non-owning; inline ref/unref/replace/clear helpers; user-data/discont-state wrappers.
- **Dependencies:** `gstcodecpicture.h`, VP8 parser header (`gstvp8parser.h`), `gst/video/video.h`.
- **Integration role:** Contract between parser/decoder subclasses and output logic; enables per-picture metadata and state handoff.
- **Risks:** `data` pointer lifetime is external; misuse after input buffer unmap can cause invalid access. ABI-sensitive struct used across codec components.
- **Study notes:** API mirrors VP9 picture API closely, suggesting shared design patterns across codec families.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstvp9decoder.c`
- **Purpose:** Abstract base `GstVideoDecoder` implementation for VP9 decode orchestration (parsing, DPB management, sequencing, output ordering).
- **Important symbols/configuration:** `G_DEFINE_ABSTRACT_TYPE_WITH_CODE(GstVp9Decoder,...)`; virtual hooks (`new_sequence`, `new_picture`, `duplicate_picture`, `start_picture`, `decode_picture`, `end_picture`, `output_picture`, `get_preferred_output_delay`); private state includes parser, DPB, format tracking, `wait_keyframe`, output queue (`GstVecDeque`), live-latency awareness.
- **Dependencies:** `gstvp9decoder.h`, `gstvp9picture.h`/DPB API, `gstvp9statefulparser`, `GstVideoDecoder` base APIs, `GstVecDeque`.
- **Integration role:** Central VP9 control plane. Subclasses supply hardware/software decode specifics through vfuncs; base class enforces stream semantics (keyframe gating, format change handling, show_existing_frame behavior, delayed output).
- **Risks:** 
  - Picture `data` points to mapped input buffer and must not be used after unmap unless subclass copied needed bytes.
  - Non-keyframe format change path differs by `support_non_kf_change`; incorrect subclass capability declaration can cause drops or renegotiation failures.
  - Error/unmap/release paths are complex; regressions here can leak frames or break refcounts.
- **Study notes:** Key logic hotspots are `gst_vp9_decoder_handle_frame()`, `gst_vp9_decoder_check_codec_change()`, and output queue draining semantics preserving first error while flushing queue.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstvp9decoder.h`
- **Purpose:** Public/derivable API for VP9 decoder subclasses.
- **Important symbols/configuration:** `GstVp9Decoder` protected fields (`input_state`, `parse_compressed_headers`); class vfunc contract with transfer annotations; `gst_vp9_decoder_set_non_keyframe_format_change_support()`.
- **Dependencies:** `gst/video/video.h`, `gstvp9picture.h`.
- **Integration role:** Defines subclass responsibilities and sequencing guarantees used by `gstvp9decoder.c`.
- **Risks:** Implementers must obey ownership rules in vfuncs (`output_picture` takes full ownership of frame/picture). Missing required hooks (`new_sequence`, `decode_picture`, `output_picture`) causes runtime assertions/failures.
- **Study notes:** Header docs encode expected behavior for tricky VP9 cases (e.g., `show_existing_frame` via `duplicate_picture`).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstvp9picture.c`
- **Purpose:** Implements VP9 picture mini-object creation and decoded picture buffer (DPB) primitives.
- **Important symbols/configuration:** `gst_vp9_picture_new()`, `gst_vp9_dpb_new/free/clear/add`; `gst_vp9_dpb_add()` applies `refresh_frame_flags`, with keyframe forcing all reference slots update.
- **Dependencies:** `gstvp9picture.h`, `gstcodecpicture-private.h`.
- **Integration role:** Supports `gstvp9decoder` reference-frame lifecycle; DPB stores `GstVp9Picture*` per VP9 reference slot.
- **Risks:** `gst_vp9_dpb_add()` consumes one picture ref (`transfer full`) then unrefs; caller must pass owned ref as documented. Incorrect refresh flag handling in callers would corrupt reference mapping.
- **Study notes:** DPB logic is compact and spec-aligned; easy place to verify reference refresh behavior during debugging.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstvp9picture.h`
- **Purpose:** Public VP9 picture + DPB data structures and helpers.
- **Important symbols/configuration:** `GstVp9Picture` carries parsed `GstVp9FrameHeader`, non-owning raw `data`/`size`; inline refcount/user-data/discont helpers; `GstVp9Dpb` with `pic_list[GST_VP9_REF_FRAMES]`; DPB API declarations.
- **Dependencies:** `gstcodecpicture.h`, `gstvp9statefulparser.h`, `gst/video/video.h`.
- **Integration role:** Shared data model between parser output, decoder core, and backend subclass implementations.
- **Risks:** Public struct layout means ABI/API compatibility constraints. Non-owning raw bitstream pointer has lifetime hazards if retained.
- **Study notes:** Header couples decode metadata strongly to parser-defined `GstVp9FrameHeader`, making parser changes directly impactful.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstvp9statefulparser.c`
- **Purpose:** Stateful VP9 bitstream parser implementing uncompressed/compressed header parsing plus quantization helper utilities.
- **Important symbols/configuration:** 
  - Bit-read macros with early error returns (`VP9_READ_*`).
  - Internal boolean decoder (`Vp9BoolDecoder`) and probability update parsing (`decode_term_subexp`, `parse_*_probs`).
  - Main APIs: `gst_vp9_stateful_parser_parse_uncompressed_frame_header()` and `...parse_compressed_frame_header()`.
  - Stateful carry-over: color config, loop-filter params, segmentation params, reference frame dimensions.
  - Quantizer helpers: `gst_vp9_get_qindex`, `gst_vp9_get_dc_quant`, `gst_vp9_get_ac_quant` with lookup tables for 8/10/12-bit.
- **Dependencies:** `gstbitreader` (`gst/base`), parser public header, VP9 constants/types from codecparsers.
- **Integration role:** Feeds `GstVp9FrameHeader` to decoder base class; enforces many VP9 syntax/semantic constraints before subclass decode execution.
- **Risks:** 
  - Parser is highly stateful; reuse across discontinuities without reset strategy can propagate stale state.
  - Bit-level parsing complexity means malformed-stream edge cases can trigger subtle behavior differences.
  - Uses fixed lookup tables and many bounds-sensitive operations; correctness depends on strict spec alignment.
- **Study notes:** Entry points are near file end; best reading flow is uncompressed parse path first, then compressed-header probability parsing path, then utility quantization functions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstvp9statefulparser.h`
- **Purpose:** Public VP9 stateful parser API, constants, enums, and frame-header/parameter structs.
- **Important symbols/configuration:** Defines segmentation feature indices, context sizes, transform/reference enums, `GstVp9LoopFilterParams`, `GstVp9QuantizationParams`, `GstVp9SegmentationParams`, `GstVp9DeltaProbabilities`, `GstVp9FrameHeader`, opaque-ish `GstVp9StatefulParser` struct, parse/utility function declarations.
- **Dependencies:** `gst/codecparsers/gstvp9parser.h`, codecs prelude export macros.
- **Integration role:** Shared contract used by VP9 decoder core and any consumer needing parsed VP9 headers/derived quantization values.
- **Risks:** Large public structs increase compatibility burden; consumers may rely on exact field semantics and update persistence behavior.
- **Study notes:** Documentation comments are substantial and map fields to VP9 spec sections; useful reference when validating decoder behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/meson.build`
- **Purpose:** Build definition for `gstcodecs` library in `gst-plugins-bad` codec helpers.
- **Important symbols/configuration:** 
  - `codecs_sources` includes VP8/VP9 decoder/picture/parser files.
  - Compile args: `-DGST_USE_UNSTABLE_API`, `-DBUILDING_GST_CODECS`, custom log domain.
  - Library target `gstcodecs-<api_version>` with deps `[gstvideo_dep, gstcodecparsers_dep]`.
  - GIR generation under `build_gir`, package name `gstreamer-codecs-1.0`, dependency override via `meson.override_dependency`.
- **Dependencies:** Meson build system, GStreamer video and codecparsers deps, optional GI tooling.
- **Integration role:** Ensures VP9/VP8 codec support files are compiled, installed, introspected, and exposed as a consumable dependency.
- **Risks:** `GST_USE_UNSTABLE_API` indicates API volatility; consumers must track version compatibility. Missing source/header updates here can silently exclude new codec units.
- **Study notes:** This file is the authoritative inclusion point for codec library composition; check here first when symbol/link visibility issues occur.

