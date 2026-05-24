# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/base/gsth26xgopmapper.c

Source group: `group-024350-02f828929f03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/base/gsth264encoder.c`

- **Purpose:** Implements the core stateless H.264 encoder base logic on top of `GstVideoEncoder`: GOP planning, frame reordering, reference picture management, SPS/PPS construction, caps filtering, DTS/PTS handling, draining/flush/reconfigure lifecycle.
- **Important symbols/configuration:**  
  `GstH264EncoderPrivate` (all runtime state), property set (`idr-period`, `b-frames`, `i-frames`, `num-ref-frames`, `b-pyramid`), static tables (`_h264_levels`, `_h264_nal_factors`, SAR table), and custom flow `GST_FLOW_OUTPUT_NOT_READY`.
- **Key algorithms:**  
  GOP shaping (`ensure_and_adjust_gop_parameters`, `configure_reference_counts`, `adjust_reference_distribution`, `gst_h264_encoder_generate_gop_structure`), reorder pipeline (`reorder_list`, `ref_list`, B-pyramid pop logic), ref list construction for slice headers (`list0`/`list1`), and explicit MMCO marking when replacing non-head DPB entries.
- **SPS/PPS generation role:**  
  `gst_h264_encoder_sps_init` and `gst_h264_encoder_pps_init` derive profile/level/chroma/depth/cropping/VUI and baseline PPS defaults, then subclass hook `new_parameters` can override and push downstream output caps/format.
- **Dependencies:**  
  GStreamer core/video encoder APIs, H.264 parser structs (`GstH264SPS/PPS/SliceHdr`), `GstH26XGOPMapper`, GLib containers (`GQueue`, `GArray`, `GstVecDeque`), and subclass virtual callbacks (`negotiate`, `new_sequence`, `encode_frame`, etc.).
- **Integration role:**  
  This file is the orchestration layer between generic codec scheduling and hardware/backend-specific encode implementations (subclasses). Subclasses provide accelerator specifics; base class enforces H.264 stream structure and timing correctness.
- **Risks/edge cases:**  
  Complex queue/refcount choreography (output/reorder/ref lists) is easy to break; forced keyframe mid-GOP path is subtle; profile/level negotiation can fail with restrictive caps; assumptions are progressive-only, no multi-slice, limited HRD/VUI, no scaling lists/MVC/SVC.
- **Study notes:**  
  Track state transitions through `handle_frame -> reorder -> encode -> finish`, then `configure/reset/drain/flush`; verify how subclass overrides mutate SPS/PPS and how `preferred_output_delay` interacts with latency and DTS queue priming.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/base/gsth264encoder.h`

- **Purpose:** Public/semipublic API contract for the H.264 base encoder and frame metadata type.
- **Important symbols/configuration:**  
  `GstH264Encoder`, `GstH264EncoderClass`, `GstH264EncoderFrame`, `GstH264LevelDescriptor`, and `GstH264EncoderProfileVariant` (none/constrained/progressive).
- **Subclass integration points:**  
  Virtuals define the full backend contract: `negotiate`, `new_sequence`, `new_parameters`, `new_output`, `encode_frame`, `prepare_output`, `reset`.
- **Utility API role:**  
  Exposes runtime controls/helpers (`set_max_num_references`, `set_preferred_output_delay`, `reconfigure`, getters for GOP properties, level descriptor lookup, coded-size estimation).
- **Dependencies:**  
  Depends on codecparser H.264 structs and `GstVideoEncoder`; imports GOP mapper type definitions.
- **Risks/contract notes:**  
  Subclasses must honor expected ownership/lifetime and flow-return semantics (especially `GST_FLOW_OUTPUT_NOT_READY`), and must keep SPS/PPS/profile coherence when overriding defaults.
- **Study notes:**  
  Treat this header as the authoritative ABI/API contract before reading any concrete backend (e.g., VA/Vulkan encoder implementation).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/base/gsth26xgopmapper.c`

- **Purpose:** Implements `GstH26XGOPMapper`, a reusable GOP pattern generator/iterator for H.26x-style frame type schedules.
- **Important symbols/configuration:**  
  `gst_h26x_gop_mapper_generate`, `gst_h26x_gop_mapper_set_params`, `get_next`, index controls, and internal validation (`gst_h26x_gop_mapper_validate_params`).
- **Core logic:**  
  Builds per-GOP `frame_map` array from parameters (IDR/I/P/B placement), supports optional B-pyramid via recursive level assignment (`gst_h26x_gop_mapper_set_b_pyramid_info`), and forces GOP tail to P(ref) for closure.
- **Dependencies:**  
  GLib/GObject/GStreamer object system, `GArray`, debug category logging.
- **Integration role:**  
  Used by `gsth264encoder.c` to assign GOP type metadata to incoming frames and to coordinate reorder/reference behavior consistently across backends.
- **Risks/edge cases:**  
  Strict parameter invariants (e.g., `num_bframes + 1 == ip_period` when B enabled); invalid params produce warnings and no useful map; hardcoded `num_bframes <= 31` due to fixed pyramid temp buffer.
- **Study notes:**  
  Validate assumptions around “closed GOP” behavior (`last forced P`) and how `cur_frame_index` wrap/reset semantics interact with forced keyframe insertion in the caller.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/base/gsth26xgopmapper.h`

- **Purpose:** Declares GOP mapper data model and API for H.26x frame-type mapping.
- **Important symbols/configuration:**  
  `GstH26XGOPType` (`P/B/I`), `GstH26XGOP` (type/ref/pyramid/ref-poc diffs), `GstH26XGOPParameters` (idr/ip/i periods, B config), and mapper object fields (`frame_map`, `cur_frame_index`).
- **Integration macros/helpers:**  
  `GST_H26X_GOP_IS(...)` and `_gst_h26x_gop_is_idr` simplify frame-type/ref checks throughout encoder logic.
- **Dependencies:**  
  Minimal dependency on `gst/gst.h`; no codec-specific parser types here.
- **Risks/contract notes:**  
  Header exposes struct layout directly, so callers can misuse fields if bypassing `set_params/generate`; expected invariant discipline is enforced mainly in `.c`.
- **Study notes:**  
  Read this before `gsth264encoder.c` to understand how GOP semantic tags (`is_ref`, pyramid levels, ref POC diffs) drive reorder/ref-list decisions.

