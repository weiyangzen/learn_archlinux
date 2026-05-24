# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvacodecalphadecodebin.h

Source group: `group-024606-81369606e456`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvabasedec.c`
- **Purpose:** Core VA-API decode base implementation for `GstVideoDecoder` subclasses: device/display setup, caps/query handling, allocation strategy, negotiation, and output post-processing.
- **Important symbols/config:** `gst_va_base_dec_open/close/stop`, `gst_va_base_dec_decide_allocation`, `_decide_allocation_for_video_crop`, `gst_va_base_dec_set_output_state`, `gst_va_base_dec_process_output`; state flags `copy_frames`, `apply_video_crop`, `need_negotiation`, `need_valign`, `valign`.
- **Dependencies:** `GstVaDecoder`, VA allocators/pools (`gst_va_pool_new`, `gst_va_allocator_new`, `gst_va_dmabuf_allocator_new`), caps helpers (`gstvacaps`), context helpers (`gstvapluginutils`), `GstVideoConverter`.
- **Integration role:** Shared decode backbone used by codec-specific VA decoders (H264/H265/VP9/etc.) to centralize negotiation/memory-feature behavior across VAMemory/DMABuf/SystemMemory.
- **Risks:** Allocation logic is complex and branch-heavy; wrong pool/allocator-display pairing or missing `VideoMeta` support can force costly copies. Crop/top-left alignment path explicitly warns about low performance. DMA caps without `VideoMeta` are hard-failed.
- **Study notes:** Trace the two allocation paths (normal vs video-crop fallback) first; then follow `need_negotiation` transitions (`process_output` -> `negotiate` -> `set_output_state`) to understand renegotiation timing.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvabasedec.h`
- **Purpose:** Public/internal base-decoder type contract and shared state layout.
- **Important symbols/config:** `GstVaBaseDec` stores codec-agnostic decode state (`display`, `decoder`, profile/rt-format/size, pool/copy/crop/negotiation fields); class carries `codec`, `render_device_path`, parent decoder class ptr.
- **Dependencies:** GStreamer codec base classes (`GstH264Decoder`, `GstAV1Decoder`, etc.), VA helper headers.
- **Integration role:** Lets each concrete decoder reuse a unified struct ABI and helper APIs (`prepare_output_frame`, `process_output`, `set_output_state`, etc.).
- **Risks:** Union-based parent embedding means strict type/layout discipline is required across subclasses.
- **Study notes:** Map each struct field to where it is mutated in `gstvabasedec.c`; especially `other_pool`, `convert`, and `need_negotiation`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvabaseenc.c`
- **Purpose:** Base VA-API encoder pipeline: open/close/start/stop, input import, frame reorder/output queues, draining, allocation proposal, and common VA misc parameter helpers.
- **Important symbols/config:** `gst_va_base_enc_handle_frame`, `gst_va_base_enc_drain`, `gst_va_base_enc_set_format`, `_push_out_one_buffer`, `_try_to_push_out_one_buffer`, `reorder_list/output_list/ref_list`, `dts_queue`, `reconf`.
- **Dependencies:** `GstVaEncoder`, VA buffer mapping/sync APIs, `gst_va_buffer_importer_import`, VA pool/allocator helpers, `GstVideoEncoder`.
- **Integration role:** Abstract class that codec encoders override via virtuals (`reconfig`, `new_frame`, `reorder_frame`, `encode_frame`, `prepare_output`) while inheriting lifecycle/memory/timestamp plumbing.
- **Risks:** Queue/frame lifetime correctness is fragile; `_push_out_one_buffer` accesses `frame_out` after unref (potential use-after-unref pattern). Encoding drain/reset paths are error-sensitive and can leak behaviorally if subclass virtuals mis-handle ownership.
- **Study notes:** Review ownership rules around `GstVideoCodecFrame` in reorder/output transitions before touching subclasses.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvabaseenc.h`
- **Purpose:** Type declarations, class virtual interface, and helper API for VA encoders.
- **Important symbols/config:** `GstVaBaseEncClass` virtuals (`reset_state`, `reconfig`, `reorder_frame`, `encode_frame`, `prepare_output`), encoder state fields (`min_buffers`, `preferred_output_delay`, `dts_queue`, input union info).
- **Dependencies:** `gstvaencoder`, `gstvadevice`, `gstvaprofile`, `GstVideoEncoder`.
- **Integration role:** Defines subclass extension points and shared helpers (`add_rate_control_parameter`, `create_output_buffer`, DTS helpers).
- **Risks:** Subclass contract is strict; mis-implementing virtuals breaks frame ordering/latency behavior.
- **Study notes:** Read virtual function call sites in `gstvabaseenc.c` to understand required invariants before subclass work.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvabasetransform.c`
- **Purpose:** Base VA video-processing transform (`GstBaseTransform`) with context/caps negotiation, allocation mediation, buffer import, optional copy-back, and metadata propagation.
- **Important symbols/config:** `gst_va_base_transform_set_caps`, `propose_allocation`, `decide_allocation`, `generate_output`, `gst_va_base_transform_import_buffer`, cached `filter_caps`, `sinkpad_pool`, `other_pool`, uncropped size tracking.
- **Dependencies:** `GstVaFilter`, VA allocators/pools/importer, `gstvacaps`, metadata APIs (`VideoMeta`, `VideoCropMeta`).
- **Integration role:** Shared parent for VA VPP-style filters; consolidates memory-feature negotiation and import/copy fallback behavior.
- **Risks:** Copy fallback when downstream lacks `VideoMeta` can add CPU/memory cost. Crop-meta handling depends on consistent `VideoMeta`; warnings indicate potentially incorrect cropped results when metadata is malformed.
- **Study notes:** Follow `_check_uncropped_size` + `_get_sinkpad_pool` to see how crop metadata forces sink pool re-creation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvabasetransform.h`
- **Purpose:** Base transform type/class declarations and shared helper API.
- **Important symbols/config:** `GstVaBaseTransform` state (`display`, `filter`, caps/info unions, `negotiated`, `extra_min_buffers`), class hooks `set_info` and `update_properties`.
- **Dependencies:** `gstbasetransform`, `gstvafilter`, VA display/types.
- **Integration role:** Standard superclass contract for VA filter elements.
- **Risks:** Subclasses must keep `set_info`/negotiation consistent with allocator/caps feature expectations.
- **Study notes:** Pair this with `.c` allocation paths to understand when subclass logic is invoked vs base defaults.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvacaps.c`
- **Purpose:** Caps synthesis/conversion utilities bridging VA profiles/config attributes and GStreamer caps (coded/raw/DMABuf/VAMemory).
- **Important symbols/config:** `gst_va_caps_from_profiles`, `gst_va_create_coded_caps`, `gst_va_create_raw_caps_from_config`, `gst_va_create_dma_caps`, `gst_va_video_info_from_caps`, `fix_raw_formats` (driver quirk workaround).
- **Dependencies:** libva config/surface attribute APIs, VA video-format conversion helpers, profile mapping (`gstvaprofile`).
- **Integration role:** Central capability discovery layer used by decoder/encoder/filter components for robust negotiation.
- **Risks:** Driver-reported attributes can be inconsistent; file contains explicit workaround logic, implying portability fragility. Width/height range intersection across profiles can over-constrain caps.
- **Study notes:** For negotiation bugs, inspect per-profile raw/coded caps generation and `_regroup_raw_caps` feature ordering.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvacaps.h`
- **Purpose:** Public declarations for VA caps and video-info conversion helpers.
- **Important symbols/config:** APIs for profile-based caps generation, config-based raw caps, DMABuf caps conversion, and caps feature classification (`gst_caps_is_vamemory`, `gst_caps_is_raw`).
- **Dependencies:** `gst/va/gstva.h`, libva headers.
- **Integration role:** Shared utility interface used throughout `sys/va`.
- **Risks:** Callers must pass valid/fixed caps where required; helper behavior differs for DMA vs non-DMA caps.
- **Study notes:** Use this as API map; implementation details live in `gstvacaps.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvacodecalphadecodebin.c`
- **Purpose:** Abstract bin that wires a two-stream alpha decode pipeline (`codecalphademux` + two decoders + `alphacombine`).
- **Important symbols/config:** `gst_va_codec_alpha_decode_bin_constructed`, `gst_va_codec_alpha_decode_bin_open`, `gst_va_codec_alpha_decode_bin_register`, class field `decoder_name`.
- **Dependencies:** Core GStreamer bin/ghostpad APIs, `pbutils` missing-element messaging, `codecalphademux`, `multiqueue`, `alphacombine`.
- **Integration role:** Reusable wrapper for codecs with separate alpha streams (notably VP8/VP9 alpha variants).
- **Risks:** Construction depends on runtime element availability; missing component posts element-missing message and fails NULL->READY. Pad linking return values are not checked explicitly.
- **Study notes:** Registration helper dynamically names per-device feature; useful pattern for VA device-specific wrappers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvacodecalphadecodebin.h`
- **Purpose:** Declares derivable alpha decode bin type and registration helper.
- **Important symbols/config:** `GstVaCodecAlphaDecodeBinClass.decoder_name`, rank offset macro `GST_VA_CODEC_ALPHA_DECODE_BIN_RANK_OFFSET`.
- **Dependencies:** GStreamer core, `gstvadevice`.
- **Integration role:** Contract for concrete alpha decode bin subclasses to specify decoder factory names and register plugin features.
- **Risks:** Rank offset policy is heuristic; incorrect ranking can affect autoplugging precedence.
- **Study notes:** Use this when tracing plugin feature selection/autoplug decisions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvacompositor.c`
- **Purpose:** VA-API `GstVideoAggregator` compositor supporting multi-input blend/scale into one output via VA VPP.
- **Important symbols/config:** pad properties (`xpos`, `ypos`, `width`, `height`, `alpha`), `gst_va_compositor_update_caps`, `propose_allocation`/`decide_allocation`, `aggregate_frames`, `create_output_buffer`, scale/interpolation properties (Intel IHD-conditional).
- **Dependencies:** `GstVideoAggregator`, `GstVaFilter`, VA allocators/pools/importer, caps helpers, crop/video meta.
- **Integration role:** Hardware compositor element (`vacompositor`) with dynamic request pads and child-proxy pad control.
- **Risks:** Output may require copy via `other_pool` if downstream pool/meta constraints mismatch. Caps feature/format choice logic is nontrivial and format-preference heuristics may surprise pipelines. Runtime behavior is driver-sensitive (property availability by implementation).
- **Study notes:** Debug negotiation by following `update_caps` -> `fixate_src_caps` -> allocation decisions; then inspect per-pad import path and crop handling.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvacompositor.h`
- **Purpose:** Public declarations for compositor pad type and plugin registration.
- **Important symbols/config:** `GstVaCompositorPad` final type and `gst_va_compositor_register`.
- **Dependencies:** `gstvadevice`, `gstvideoaggregator`.
- **Integration role:** Minimal API surface for compositor plugin registration and pad typing.
- **Risks:** Most behavior is implementation-side; header does not expose tuning details beyond pad type.
- **Study notes:** Real behavior/contracts are in `gstvacompositor.c` class init and pad property handling.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvadecoder.c`
- **Purpose:** Low-level VA decoder object wrapping VA config/context lifecycle, caps discovery, and per-picture parameter/slice submission.
- **Important symbols/config:** `gst_va_decoder_open/close`, `set_frame_size(_with_surfaces)`, `get_srcpad_caps/get_sinkpad_caps`, `add_param_buffer`, `add_slice_buffer`, `gst_va_decoder_decode_with_aux_surface`, `GstVaDecodePicture` buffer/slice arrays.
- **Dependencies:** libva (`vaCreateConfig/Context`, `vaBegin/Render/EndPicture`, buffer map/destroy), VA display/profile helpers, `gstvacaps`.
- **Integration role:** Hardware decode execution engine used by higher-level base decoders and codec-specific stateless decode logic.
- **Risks:** Context/config state transitions must remain consistent; failures in VA calls can leave partial state. Buffer destruction relies on display lookup from picture buffer; if missing, cleanup can fail.
- **Study notes:** For decode issues, inspect picture-buffer lifecycle: create -> append VA buffers -> decode -> `_destroy_buffers` on both success and failure paths.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvadecoder.h`
- **Purpose:** Public API for VA decoder object and decode-picture helper lifecycle.
- **Important symbols/config:** Decoder lifecycle/config/caps APIs, decode submission functions, and `GstVaDecodePicture` create/free/dup/surface accessors.
- **Dependencies:** GStreamer VA base types, libva.
- **Integration role:** Contract consumed by base decoder and codec-specific VA decoder implementations.
- **Risks:** API requires strict call order (`open`/context setup before decode); misuse will hard-fail guards.
- **Study notes:** Use as authoritative function map when navigating decode call chains in codec modules.

