# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtphdrext-colorspace.h

Source group: `group-025010-2e2ebafb4fad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph265pay.c`
- **Purpose:** RTP payloader for H.265/HEVC (`rtph265pay`), implementing RFC 7798 behavior for bytestream and `hvc1`/`hev1` style inputs.
- **Important symbols/config:** `config-interval` (VPS/SPS/PPS resend policy), `aggregate-mode` (`none`, `zero-latency`, `max`), AP/FU NAL type IDs (`48`, `49`), caps synthesis via `sprop-vps/sps/pps`.
- **Dependencies:** `GstRTPBasePayload`, `GstAdapter`, `gst_codec_utils_h265_*`, `gst_rtp_h265_add_vps_sps_pps()` (shared depay helper), buffer-memory helpers.
- **Integration role:** Converts NAL units into RTP packets (single, FU fragmentation, or AP aggregation), updates outcaps with codec config, handles keyunit events and EOS flushing.
- **Risks:**  
  - `hevcC` parsing assumes VPS/SPS/PPS array order; unusual ordering can be ignored.  
  - Aggregation mode compatibility caveat (explicitly noted for RTSP/WebRTC).  
  - Latency behavior changes in `aggregate-mode=max` based on framerate/alignment.  
  - Complex state paths (adapter, bundle, marker/delta flags) are regression-prone.
- **Study notes:** Good reference for packetization policy tradeoffs (MTU/fragments vs aggregation vs decoder compatibility).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph265pay.h`
- **Purpose:** Public/private struct and enum definitions for `GstRtpH265Pay`.
- **Important symbols/config:** `GstH265Alignment`, `GstRTPH265AggregateMode`, state fields for VPS/SPS/PPS arrays, bundle aggregation, interval control, parser state.
- **Dependencies:** `GstRTPBasePayload`, `GstAdapter`, `gstrtph265types.h`.
- **Integration role:** Shared ABI contract between implementation and type system/macros.
- **Risks:** Large mutable state surface; correctness depends on strict lifecycle reset/finalize behavior.
- **Study notes:** Map fields directly to runtime stages: input parsing, param-set tracking, RTP emission, aggregation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtph265types.h`
- **Purpose:** HEVC NAL unit type constants and related reserved ranges.
- **Important symbols/config:** `GstH265NalUnitType` values (VCL, VPS/SPS/PPS, AUD, EOS/EOB, SEI).
- **Dependencies:** GLib only.
- **Integration role:** Shared semantic constants for H.265 pay/depay logic.
- **Risks:** Minimal; mostly constant mapping integrity.
- **Study notes:** Critical when auditing conditions keyed on NAL type class (IRAP/VCL/non-VCL).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtphdrext-colorspace.c`
- **Purpose:** RTP header extension element for WebRTC color-space metadata (optionally HDR metadata).
- **Important symbols/config:** One-byte vs two-byte extension flag selection, fixed payload sizes (`4` or `28`), caps sync methods (`set_non_rtp_sink_caps`, `update_non_rtp_src_caps`).
- **Dependencies:** `GstRTPHeaderExtension`, `GstByteReader`, `gst/video` colorimetry + HDR structs/helpers.
- **Integration role:** Bridges per-stream caps color metadata and per-packet RTP header extensions (write on frame-end marker packet; read and propagate to non-RTP caps).
- **Risks:** `caps_update_needed` is declared but not initialized before conditional checks; potential undefined behavior path.
- **Study notes:** Good example of bidirectional metadata translation (caps ⇄ RTP extension payload).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtphdrext-colorspace.h`
- **Purpose:** Type declaration/constants for colorspace RTP header extension.
- **Important symbols/config:** URI (`http://www.webrtc.org/experiments/rtp-hdrext/color-space`), payload sizes (`4`, `28`).
- **Dependencies:** `gstrtphdrext.h`.
- **Integration role:** Public API surface used by RTP extension registration/lookup.
- **Risks:** Low; constant contract file.
- **Study notes:** Keep URI and size constants in sync with parser/writer logic.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpilbcdepay.c`
- **Purpose:** Depayloads RTP iLBC (`ILBC`) into `audio/x-iLBC`.
- **Important symbols/config:** `mode` property (20/30 ms), sink caps parsing of `mode` fmtp-like field.
- **Dependencies:** `GstRTPBaseDepayload`, `gst_rtp_buffer_get_payload_buffer`, audio meta-drop helper.
- **Integration role:** Simple RTP payload extraction plus RESYNC flagging on marker bit (talkspurt start).
- **Risks:** `mode` can be set by property and caps; mismatch behavior may be surprising in dynamic renegotiation.
- **Study notes:** Lightweight depayloader pattern for frame-aligned audio codecs.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpilbcdepay.h`
- **Purpose:** Type/enum definitions for iLBC depayloader.
- **Important symbols/config:** `GstiLBCMode` enum values 20/30.
- **Dependencies:** `GstRTPBaseDepayload`.
- **Integration role:** Declares state (`mode`) and GObject type macros.
- **Risks:** Low.
- **Study notes:** Mirrors payloader mode constraints.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpilbcpay.c`
- **Purpose:** Payloads `audio/x-iLBC` into RTP ILBC.
- **Important symbols/config:** Enforces `mode` 20/30, sets frame options (`mode`, bytes per frame), propagates SDP `mode` as string.
- **Dependencies:** `GstRTPBaseAudioPayload`, RTP base payload caps negotiation.
- **Integration role:** Validates input mode, sets RTP encoding-name/clock-rate, frame-based packetization.
- **Risks:** Rejects mode changes mid-stream (correct but operationally strict).
- **Study notes:** Useful reference for frame-based RTP audio payloader setup.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpilbcpay.h`
- **Purpose:** Type declaration for iLBC payloader.
- **Important symbols/config:** `mode` runtime field.
- **Dependencies:** `GstRTPBaseAudioPayload`.
- **Integration role:** ABI for class/instance.
- **Risks:** Low.
- **Study notes:** Minimal state object.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpisacdepay.c`
- **Purpose:** Depayloads RTP iSAC into `audio/isac`.
- **Important symbols/config:** Sink clock-rate accepted at 16k or 32k; src caps `channels=1`.
- **Dependencies:** `GstRTPBaseDepayload`, RTP payload buffer extraction.
- **Integration role:** Straight payload pass-through + caps conversion.
- **Risks:** Assumes mono (`channels=1`) always.
- **Study notes:** Very small depay path; low parsing complexity.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpisacdepay.h`
- **Purpose:** Final type declaration for iSAC depayloader.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`.
- **Dependencies:** `GstRTPBaseDepayload`.
- **Integration role:** Header-level type exposure.
- **Risks:** Low.
- **Study notes:** No custom fields in header.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpisacpay.c`
- **Purpose:** Payloads `audio/isac` into RTP ISAC.
- **Important symbols/config:** Maps sink `rate` to RTP `clock-rate`; preserves PTS/DTS/duration.
- **Dependencies:** `GstRTPBasePayload`, RTP output buffer allocation, audio meta copy.
- **Integration role:** 1 input buffer -> 1 RTP packet payload append.
- **Risks:** No internal framing checks; relies on upstream correctness.
- **Study notes:** Clean baseline implementation for non-fragmenting audio payloaders.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpisacpay.h`
- **Purpose:** Final type declaration for iSAC payloader.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`.
- **Dependencies:** `GstRTPBasePayload`.
- **Integration role:** Type contract only.
- **Risks:** Low.
- **Study notes:** Minimal header.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpj2kcommon.h`
- **Purpose:** Shared constants/enums for JPEG2000 RTP pay/depay.
- **Important symbols/config:** Sampling strings/list, J2K marker enums (SOC/SOT/SOP/SOD/EOC), fixed RTP J2K header size (`8`).
- **Dependencies:** none beyond standard headers.
- **Integration role:** Common vocabulary for caps and codestream marker parsing.
- **Risks:** String inconsistency: `GST_RTP_J2K_YBR410` is `"YCbCr-4:1:0"` but sampling list includes `"YCbCr-4:1:1"`.
- **Study notes:** Validate sampling tokens against RFC and both pay/depay expectations.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpj2kdepay.c`
- **Purpose:** Depayloads RTP JPEG2000 into `image/x-jpc` per RFC 5371/5372.
- **Important symbols/config:** Multi-adapter pipeline (`pu_adapter`, `t_adapter`, `f_adapter`), main-header cache `MH[8]`, fragment tracking (`next_frag`, `have_sync`).
- **Dependencies:** `GstRTPBaseDepayload`, adapters, J2K marker constants, video caps/meta helpers.
- **Integration role:** Reconstructs packetization units/tiles/frames with sync heuristics, rewrites `Psot` when needed, appends EOC if missing.
- **Risks:**  
  - Possible null-deref in setcaps when `sampling` missing and `colorspace` absent before `strcmp`.  
  - EOC check uses `&&` on byte mismatch; likely should be `||` to detect partial mismatch.
- **Study notes:** Complex state machine; key for robustness analysis under loss/reordering.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpj2kdepay.h`
- **Purpose:** State struct/type declarations for J2K depayloader.
- **Important symbols/config:** Cached headers, per-stage adapters, sync/fragment counters.
- **Dependencies:** `GstAdapter`, `GstRTPBaseDepayload`.
- **Integration role:** Holds reconstruction pipeline state across packets.
- **Risks:** Stateful parser; resets must be correct on transition/discontinuity.
- **Study notes:** Read with `.c` to understand buffering architecture.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpj2kpay.c`
- **Purpose:** Payloads JPEG2000 codestream into RTP J2K packets.
- **Important symbols/config:** `RtpJ2KHeader` bitfields, `find_pu_end()` marker scanner, packetization-unit segmentation with forced header packet boundaries.
- **Dependencies:** RTP base payload APIs, J2K marker constants, video meta copy.
- **Integration role:** Scans codestream structure (SOC/SOT/SOD/SOP/EOC), computes J2K RTP headers, fragments to MTU, sets marker on frame end.
- **Risks:** Parsing assumptions on marker layout/length fields; malformed codestreams can cause fallback-to-end behavior.
- **Study notes:** Strong reference for RFC-inspired practical packetization (not strictly minimal PU granularity).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpj2kpay.h`
- **Purpose:** Type/instance definition for J2K payloader.
- **Important symbols/config:** width/height fields.
- **Dependencies:** `GstRTPBasePayload`.
- **Integration role:** Type scaffolding.
- **Risks:** Low.
- **Study notes:** Mostly boilerplate.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpjpegdepay.c`
- **Purpose:** Depayloads RTP JPEG (RFC 2435) into complete JPEG frames.
- **Important symbols/config:** Rebuilds JPEG headers (`MakeHeaders`) from RTP type/Q/optional quant tables; caches generated quant tables by Q.
- **Dependencies:** `GstAdapter`, RTP buffer helpers, video caps/meta utilities.
- **Integration role:** Handles fragmented JPEG assembly, optional DRI + quant tables, adds EOI marker if missing, emits parsed `image/jpeg`.
- **Risks:** Strict reliance on first fragment/header; data fragments without prior header are dropped. Robust but may lose recoverable data.
- **Study notes:** Good implementation of RFC2435 header reconstruction, including Huffman/quant table synthesis.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpjpegdepay.h`
- **Purpose:** State struct/type definitions for JPEG depayloader.
- **Important symbols/config:** adapter, discont flag, quant table cache, framerate and media-dimension fallbacks.
- **Dependencies:** `GstAdapter`, `GstRTPBaseDepayload`.
- **Integration role:** Maintains per-stream reconstruction/cache state.
- **Risks:** Cache size fixed to 255 entries (matches Q range, but care around `Q==255` semantics).
- **Study notes:** Pairs tightly with `.c` quant-table logic.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpjpegpay.c`
- **Purpose:** Payloads JPEG frames into RTP JPEG packets (RFC 2435).
- **Important symbols/config:** JPEG marker parser (SOF/DQT/DRI/SOS), RTP JPEG + optional quant/restart headers, `quality` and `type` properties.
- **Dependencies:** RTP base payload, buffer-memory mapping helpers, video meta copy.
- **Integration role:** Parses input JPEG headers, extracts quant tables/dimensions, packets entropy data into MTU-sized RTP payloads, marker on frame end.
- **Risks:**  
  - Requires SOF + DQT presence; unsupported JPEG variants are skipped with warnings.  
  - Complex marker parsing can be sensitive to malformed data.
- **Study notes:** Complementary to depay side; examine both for interoperability assumptions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpjpegpay.h`
- **Purpose:** Type/instance definition for JPEG payloader.
- **Important symbols/config:** `quality`, `type`, dimensions, `quant` mode.
- **Dependencies:** `GstRTPBasePayload`.
- **Integration role:** Runtime configuration storage.
- **Risks:** Property values mostly advisory if SOF overrides geometry/type behavior.
- **Study notes:** Header reflects packetization policy knobs exposed to users.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpklvdepay.c`
- **Purpose:** Depayloads RTP SMPTE336M KLV metadata (RFC 6597).
- **Important symbols/config:** Adapter-based KLV unit reassembly, BER length parser (`klv_get_vlen`), resync logic using marker/seq/timestamp heuristics.
- **Dependencies:** `GstRTPBaseDepayload`, `GstAdapter`.
- **Integration role:** Extracts complete KLV units, marks stream sparse on `STREAM_START`, tolerates imperfect sender marker behavior.
- **Risks:** Pragmatic heuristics may still mis-detect boundaries on badly-behaved senders; resync policy drops uncertain packets.
- **Study notes:** Good example of resilient depayloading for metadata streams.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpklvdepay.h`
- **Purpose:** Type/state definition for KLV depayloader.
- **Important symbols/config:** adapter, `resync`, `last_marker_seq`, `last_rtp_ts`.
- **Dependencies:** `GstAdapter`, `GstRTPBaseDepayload`.
- **Integration role:** Stores boundary-detection state.
- **Risks:** State quality directly affects packet-loss recovery behavior.
- **Study notes:** Simple but critical state variables for robustness.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpklvpay.c`
- **Purpose:** Payloads parsed KLV units into RTP SMPTE336M packets.
- **Important symbols/config:** Validates UL prefix (`0x060E2B34`), fragments by MTU, marker on final fragment.
- **Dependencies:** `GstRTPBasePayload`, RTP metadata copy helper.
- **Integration role:** Converts one KLV buffer into one or multiple RTP packets while preserving timestamps.
- **Risks:** Strict input validation drops nonconforming buffers.
- **Study notes:** Straightforward reference implementation for metadata RTP fragmentation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpklvpay.h`
- **Purpose:** Type declaration for KLV payloader.
- **Important symbols/config:** instance/class wrappers around `GstRTPBasePayload`.
- **Dependencies:** RTP core headers.
- **Integration role:** ABI/type macro header.
- **Risks:** Low.
- **Study notes:** Minimal class.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpldacpay.c`
- **Purpose:** RTP payloader for LDAC (`X-GST-LDAC`) targeting Bluetooth-style packet sizes.
- **Important symbols/config:** Enforces MTU >= `679`, 1-byte RTP payload header carrying LDAC frame count, frame-count derived from `eqmid` and channels.
- **Dependencies:** `GstRTPBasePayload`, audio helpers, RTP meta copy.
- **Integration role:** Pass-through payloader (no frame splitting), appends LDAC payload buffer after RTP header byte.
- **Risks:** Hard MTU assumption; incompatible with generic small-MTU RTP links.
- **Study notes:** Designed around A2DP behavior, not a standards-track RTP profile.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpldacpay.h`
- **Purpose:** Type declaration for LDAC payloader.
- **Important symbols/config:** `frame_count` field.
- **Dependencies:** RTP base headers.
- **Integration role:** Class/instance contract.
- **Risks:**  
  - No include guard present.  
  - `GST_IS_RTP_LDAC_PAY_CLASS` macro uses `klass` symbol but macro arg is `obj` (likely typo/bug).
- **Study notes:** Header hygiene should be audited before reuse.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp1sdepay.c`
- **Purpose:** Depayloads RTP MP1S (MPEG-1 system stream) into `video/mpeg,systemstream=true`.
- **Important symbols/config:** Accepts both `media=other` and `media=video`, encoding-name `MP1S`.
- **Dependencies:** `GstRTPBaseDepayload`, RTP payload extraction.
- **Integration role:** Thin wrapper that strips RTP and forwards payload bytes.
- **Risks:** Minimal validation; assumes upstream packets are compliant.
- **Study notes:** Legacy/simple depayload pattern.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp1sdepay.h`
- **Purpose:** Type declaration for MP1S depayloader.
- **Important symbols/config:** no custom fields beyond base depayload.
- **Dependencies:** `GstRTPBaseDepayload`.
- **Integration role:** Boilerplate type API.
- **Risks:** Low.
- **Study notes:** Minimal header.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp2tdepay.c`
- **Purpose:** Depayloads RTP MP2T/MP2T-ES into MPEG-TS stream buffers.
- **Important symbols/config:** `skip-first-bytes` property, integral TS packet enforcement (`188` bytes).
- **Dependencies:** `GstRTPBaseDepayload`, RTP helpers.
- **Integration role:** Removes optional leading bytes, trims payload to whole TS packets, emits `video/mpegts`.
- **Risks:** Truncates non-integral trailing bytes (warns); may hide upstream framing problems.
- **Study notes:** Useful when interoperating with senders that prepend proprietary bytes.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpmp2tdepay.h`
- **Purpose:** Type/state declaration for MP2T depayloader.
- **Important symbols/config:** `skip_first_bytes` field.
- **Dependencies:** `GstRTPBaseDepayload`.
- **Integration role:** Stores configurable payload offset behavior.
- **Risks:** Misconfiguration can silently strip valid payload bytes.
- **Study notes:** Small header; behavior dominated by `.c` property logic.

