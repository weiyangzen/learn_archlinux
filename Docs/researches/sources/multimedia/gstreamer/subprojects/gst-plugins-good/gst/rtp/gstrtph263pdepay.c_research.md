# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph263pdepay.c

Source group: `group-025009-4f1f4e699bf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph263pay.h`
- **Purpose**: Internal type/layout definition header for an H.263 RTP payloader (`GstRtpH263Pay`) with RFC-2190/2429-style packet header modes A/B/C.
- **Important symbols/config**:
  - GObject type macros for `GstRtpH263Pay`.
  - `GstRtpH263PayHeaderMode` (`MODE_A/B/C`) with byte sizes encoded as enum values (4/8/12).
  - Payload parsing/packetization structs: `...Context`, `...Pic`, `...Gob`, `...MB`, `...Package`, plus bitfield header structs for A/B/C payload headers.
  - Constants: `N_BLOCKS`, `DEFAULT_MODE_A`, `MTU_SECURITY_OFFSET`.
- **Dependencies**: Core GStreamer (`gst/gst.h`), RTP base payload API (`gstrtpbasepayload.h`), GLib bitfield/endian macros.
- **Integration role**: Defines all shared state and wire-format bitfield views used by the corresponding H.263 payloader implementation (`.c` side not included here).
- **Risks**:
  - Heavy use of C bitfields + endian branches is compiler/ABI-sensitive.
  - Header appears to have a malformed macro near the end (`GST_RTP_H263_PAY_GOBN(...)` missing closing parenthesis), indicating possible local snapshot inconsistency or compile break risk.
- **Study notes**: Treat these bitfields as protocol documentation plus in-memory convenience; verify packed layout assumptions against RFC and compiler behavior.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph263pdepay.c`
- **Purpose**: RTP depayloader for H263-1998/H263-2000 (`rtph263pdepay`), reconstructing elementary H.263 frames from RTP packets.
- **Important symbols/config**:
  - Pad caps accept `encoding-name` `H263-1998` and `H263-2000`; output is `video/x-h263`.
  - `gst_rtp_h263p_depay_setcaps()` maps SDP-style params (`f/i/j/t/k/n/p`) to `h263version` (`h263`, `h263p`, `h263pp`).
  - `wait_start` + `GstAdapter` used for loss/discontinuity recovery and frame assembly.
  - `gst_rtp_h263p_depay_decorate_output_buffer()` parses picture header bits to set/unset `GST_BUFFER_FLAG_DELTA_UNIT`.
- **Dependencies**: RTP buffer APIs, bit reader, adapter, RTP utility helpers (`gst_rtp_drop_non_video_meta`), base depayload lifecycle.
- **Integration role**: Network ingress component that normalizes RTP packetization into decoder-ready H.263 buffers.
- **Risks**:
  - VRC and some RTP picture-header recovery are explicitly TODO/FIXME (loss robustness gaps).
  - Reassembly logic relies on marker bit and packet integrity; malformed streams may cause drops.
  - Padding computation (`padlen`) is somewhat opaque and worth validating against downstream expectations.
- **Study notes**: Follow control flow around `P/V/PLEN/PEBIT` parsing and discont handling first; that is the core interoperability logic.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph263pdepay.h`
- **Purpose**: Type/state definition for H.263+ depayloader object.
- **Important symbols/config**:
  - `GstRtpH263PDepay` extends `GstRTPBaseDepayload`.
  - State fields: `adapter` (frame reassembly), `wait_start` (drop until valid picture start).
- **Dependencies**: GStreamer core, adapter, RTP base depayload.
- **Integration role**: Minimal ABI contract used by `gstrtph263pdepay.c`.
- **Risks**: No direct algorithmic risk in header; behavior risk is entirely in `.c` logic.
- **Study notes**: Keep as quick reference for mutable state names while tracing packet path.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph263ppay.c`
- **Purpose**: RTP payloader for H.263/H.263+/H.263++ (`rtph263ppay`) per RFC 4629.
- **Important symbols/config**:
  - Property `fragmentation-mode`: `normal` vs `sync` (`GstFragmentationMode`).
  - `setcaps()` negotiates outbound `encoding-name` (`H263-1998` fallback, or peer-preferred).
  - `sink_getcaps()` translates RTP-side H.263 SDP/profile/level constraints into `video/x-h263` encoder-facing constraints.
  - `gst_rtp_h263p_pay_flush()` packetizes from adapter, sets P bit/header, splits by MTU and optional GOB sync points.
- **Dependencies**: RTP base payload API, adapter, caps negotiation APIs, RTP/video metadata helpers.
- **Integration role**: Network egress for H.263-family streams; also serves as capability bridge between SDP semantics and raw video caps.
- **Risks**:
  - Complex caps translation has many profile/annex branches and partial-feature comments (“Missing D/U/...”), so feature signaling may be approximate.
  - In `custom` parsing path, validity check uses `xmax % 4 && ymax % 4` (likely intended divisibility check); may reject valid sizes or accept wrong ones.
  - Sync fragmentation currently appears conservative (comments note one-GOB-per-packet behavior).
- **Study notes**: Separate understanding into two layers: caps negotiation matrix first, fragmentation algorithm second.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph263ppay.h`
- **Purpose**: Type definitions for H.263 payloader object and fragmentation enum.
- **Important symbols/config**:
  - `GstFragmentationMode` (`NORMAL`, `SYNC`).
  - `GstRtpH263PPay` fields: adapter, first timestamp/duration carry-over, fragmentation mode.
- **Dependencies**: GStreamer core, RTP base payload, adapter.
- **Integration role**: Shared object layout used by payloader implementation.
- **Risks**: Low; state correctness depends on `.c` lifecycle management.
- **Study notes**: Timestamp fields explain how fragmented packet series keep frame timing coherent.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph264depay.c`
- **Purpose**: RTP depayloader for H.264 (RFC 3984), handling single NAL, STAP/MTAP aggregates, and FU-A/FU-B fragmentation; outputs byte-stream or AVC format.
- **Important symbols/config**:
  - Defaults: byte-stream output, non-AU merge by default, optional keyframe-loss behavior (`wait-for-keyframe`, `request-keyframe`).
  - Negotiation (`gst_rtp_h264_depay_negotiate`) selects `stream-format` and `alignment` from downstream allowed caps.
  - SPS/PPS tracking arrays; dynamic caps/`codec_data` regeneration (`gst_rtp_h264_set_src_caps`).
  - Robust FU handling: seqnum continuity checks, recovery for buggy payloaders, discont-triggered keyframe request.
  - AU construction via `picture_adapter` and `gst_rtp_h264_complete_au`.
- **Dependencies**: RTP base depayload, bit reader, pbutils codec helpers, RTP utilities for metadata/filtering, allocation query handling.
- **Integration role**: Central inbound H.264 RTP normalization layer for decoders/muxers, including format conversion for downstream expectations.
- **Risks**:
  - AU-boundary heuristics for merged mode are practical but not fully spec-complete (explicit FIXME for interlaced correctness).
  - MTAP timestamp offset handling is non-trivial; correctness depends on sender compliance.
  - Parameter-set absence in AVC mode triggers force-key logic; interoperability depends on upstream honoring keyframe requests.
- **Study notes**: Best read in three passes: caps/config negotiation, NAL path switch by packet type, then loss-recovery/keyframe gating behavior.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph264depay.h`
- **Purpose**: Full state model for H.264 depayloader.
- **Important symbols/config**:
  - Format toggles: `byte_stream`, `merge`.
  - Reassembly state: `adapter`, `picture_adapter`, FU tracking (`current_fu_type`, `last_fu_seqnum`, timestamps/marker).
  - SPS/PPS arrays + `new_codec_data` flag.
  - Downstream allocator negotiation fields.
  - Keyframe wait/request runtime flags.
  - Exported helper: `gst_rtp_h264_add_sps_pps(...)`.
- **Dependencies**: GStreamer core, adapter, RTP base depayload.
- **Integration role**: Shared ABI and reusable SPS/PPS update helper used by both depay and pay modules.
- **Risks**: State density is high; reset ordering is critical to avoid stale FU/AU carryover.
- **Study notes**: Use this header as a map when verifying reset paths (`setcaps`, `discont`, state changes, flush/eos).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph264pay.c`
- **Purpose**: RTP payloader for H.264 (RFC 3984), supporting AVC/bytestream inputs, MTU fragmentation (FU-A), and optional STAP-A aggregation.
- **Important symbols/config**:
  - Properties:
    - `sprop-parameter-sets` (deprecated explicit override),
    - `config-interval` (SPS/PPS resend cadence; `-1` every IDR),
    - `aggregate-mode` (`none`, `zero-latency`, `max-stap`).
  - Parses AVC `codec_data` (`avcC`) to populate SPS/PPS/profile-level and set RTP outcaps.
  - Bytestream path scans start codes (`next_start_code`), collects NAL queue via adapter, and updates SPS/PPS dynamically.
  - Payload strategies: single NAL, FU-A fragmentation, STAP-A bundling with timestamp/discont-aware flush rules.
  - Responds to `GstForceKeyUnit` and EOS/flush events for SPS/PPS resend and adapter/bundle draining.
- **Dependencies**: RTP base payload, pbutils codec utils, video metadata helpers, shared depay helper `gst_rtp_h264_add_sps_pps`, custom buffer-memory traversal helper.
- **Integration role**: Outbound H.264 RTP packetizer and SDP caps producer (`profile-level-id`, `sprop-parameter-sets`).
- **Risks**:
  - Bundle/fragment transition logic is subtle; end-of-AU marker correctness is sensitive to upstream alignment and marker flags.
  - Bytestream NAL boundary detection relies on start-code scanning heuristics.
  - Compatibility caveat: STAP-A aggregation may break some RTP consumers (noted in property docs).
- **Study notes**: Focus on `gst_rtp_h264_pay_handle_buffer()` as orchestrator; it decides mode, parse path, and emission behavior.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph264pay.h`
- **Purpose**: State/type definitions for H.264 RTP payloader.
- **Important symbols/config**:
  - Enums: stream format (`BYTESTREAM/AVC`), alignment (`NAL/AU`), aggregation mode.
  - Core state: SPS/PPS arrays, input parse queue, adapter, cap override string, config interval tracking, outgoing flag staging (`delta_unit`, `discont`), STAP bundle state.
- **Dependencies**: GStreamer core, adapter, RTP base payload.
- **Integration role**: Internal contract for `gstrtph264pay.c`.
- **Risks**: Multiple interdependent booleans/intervals can create edge-case regressions if modified without full event/state coverage.
- **Study notes**: Use alongside event handlers to understand when each state field is reset/consumed.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph265depay.c`
- **Purpose**: RTP depayloader for H.265/HEVC (RFC 7798) with support for single NAL, AP (type 48), FU (type 49), and optional AU merging.
- **Important symbols/config**:
  - Downstream negotiation chooses output `stream-format` (`byte-stream`, `hvc1`, `hev1`) and alignment (`nal`/`au`).
  - Properties `wait-for-keyframe` / `request-keyframe` (since 1.26) mirror H.264 depay loss behavior.
  - VPS/SPS/PPS tracking and codec_data reconstruction (`hvcC`-like block) for non-bytestream outputs.
  - FU reassembly with sequence checks, buggy-sender workaround, and discont-triggered keyframe request.
  - AU completion path via `picture_adapter` analogous to H.264 depay.
- **Dependencies**: RTP base depayload, bit reader/Golomb helpers, pbutils H.265 helpers, RTP metadata utilities.
- **Integration role**: Main inbound HEVC RTP bridge, including parameter-set management and downstream-format adaptation.
- **Risks**:
  - Several RFC features intentionally unimplemented or assumed absent (`DONL` handling `#if 0`, PACI type 50 unsupported).
  - `hvcC` derivation parses limited SPS fields and explicitly ignores `min_spatial_segmentation_idc`; metadata may be incomplete.
  - AU-boundary heuristics and marker dependence can affect edge streams.
- **Study notes**: Compare structure with H.264 depay; many control patterns are parallel, but HEVC header semantics differ.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph265depay.h`
- **Purpose**: Type/state declaration for H.265 depayloader plus exported VPS/SPS/PPS helper.
- **Important symbols/config**:
  - NAL type constants (`VPS/SPS/PPS`), output stream-format enum (`BYTESTREAM/HVC1/HEV1`).
  - `GstRtpH265Depay` fields: output format flags, adapters, FU tracking, VPS/SPS/PPS arrays, allocator params, keyframe wait/request state.
  - API: `gst_rtp_h265_add_vps_sps_pps(...)`.
- **Dependencies**: GStreamer core, adapter, RTP base depayload, H.265 types header.
- **Integration role**: Shared state contract and helper API for depay implementation and potential reuse by companion modules.
- **Risks**: Similar to H.264 header: complex mutable state requires strict reset discipline.
- **Study notes**: Useful to map lifecycle-sensitive fields when auditing discont/flush/state-change behavior.

