# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtphdrext-repairedstreamid.h

Source group: `group-025016-cfa5f07ddd0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtphdrext-ntp.h`
- **Purpose:** Declares the RTP header extension element type for RFC6051-style 64-bit NTP timestamps (`rtphdrextntp64`).
- **Important symbols/config:**
  - `GST_TYPE_RTP_HEADER_EXTENSION_NTP_64`
  - `GstRTPHeaderExtensionNtp64` final type declaration
  - `GST_ELEMENT_REGISTER_DECLARE (rtphdrextntp64)`
- **Dependencies:** `gst/gst.h`, `gst/rtp/gstrtphdrext.h`.
- **Integration role:** Public type/registration surface used by plugin init (`gstrtpmanager.c`) and by code that configures RTP extmaps.
- **Risks/study notes:** Header-only; implementation behavior (wire format, read/write semantics) is elsewhere and should be paired during protocol tracing.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtphdrext-repairedstreamid.c`
- **Purpose:** Implements RTP SDES header extension for RFC8852 `repaired-rtp-stream-id` (RID for repair streams).
- **Important symbols/config:**
  - URI: `GST_RTP_HDREXT_BASE "sdes:repaired-rtp-stream-id"`
  - Property: `rid` (read/write, cached last read value or outgoing value)
  - Vfuncs: `get_supported_flags`, `get_max_size`, `write`, `read`
  - Supports one-byte and two-byte RTP ext headers; one-byte constrained to 1..16 bytes.
- **Dependencies:** `gstrtpbuffer.h`, `GstRTPHeaderExtension` API, GObject property/locking.
- **Integration role:** Usable by RTP payloaders/depayloaders and negotiated via extmap URI.
- **Risks/study notes:**
  - `write()` requires `size >= get_max_size()` (strict; assumes caller allocates full max size).
  - `validate_rid()` only allows ASCII `[0-9A-Za-z]` (RFC-aligned), rejects other bytes.
  - Read path updates internal state and emits `notify::rid`, so consumers can observe inbound RID changes.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtphdrext-repairedstreamid.h`
- **Purpose:** Public type declaration for repaired stream ID header extension.
- **Important symbols/config:** `GST_TYPE_RTP_HEADER_EXTENSION_REPAIRED_STREAM_ID`, `GstRTPHeaderExtensionRepairedStreamId`, registration declare.
- **Dependencies:** GStreamer core + RTP header extension base.
- **Integration role:** Compile-time/type glue for plugin registration and external use.
- **Risks/study notes:** No logic; behavior lives in `.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtphdrext-streamid.c`
- **Purpose:** Implements RTP SDES header extension for RFC8852 `rtp-stream-id` (RID).
- **Important symbols/config:**
  - URI: `GST_RTP_HDREXT_BASE "sdes:rtp-stream-id"`
  - Property: `rid`
  - Same functional pattern as repaired RID: flag negotiation, max size, read/write, validation.
- **Dependencies:** Same as repaired variant.
- **Integration role:** Adds stream RID metadata to RTP packets and parses incoming RID.
- **Risks/study notes:**
  - Very close duplication of repaired-stream-id logic; future fixes should be mirrored in both files.
  - Same strict size precondition and one-byte size limit behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtphdrext-streamid.h`
- **Purpose:** Public type declaration for stream ID header extension.
- **Important symbols/config:** `GST_TYPE_RTP_HEADER_EXTENSION_STREAM_ID`, `GstRTPHeaderExtensionStreamId`, registration declare.
- **Dependencies:** GStreamer/GObject RTP header extension headers.
- **Integration role:** API surface for registration and downstream element configuration.
- **Risks/study notes:** Header-only declaration.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtphdrext-twcc.c`
- **Purpose:** Implements transport-wide congestion control (TWCC) RTP header extension writer.
- **Important symbols/config:**
  - URI: `draft-holmer-rmcat-transport-wide-cc-extensions-01`
  - Property: `n-streams` (default 1)
  - One-byte extension only, fixed size 2 bytes (TWCC seqnum).
  - For `n-streams==1`, preserves/reuses existing TWCC info if present.
- **Dependencies:** `gstrtpbuffer.h`, RTP extension framework.
- **Integration role:** Feeds sequence numbering needed by TWCC feedback/control loops.
- **Risks/study notes:**
  - `read()` is effectively a stub (`TRUE`); no parsed metadata exposure yet.
  - Internal `seqnum` is mutable state on the extension object; concurrency assumptions matter if shared unexpectedly.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtphdrext-twcc.h`
- **Purpose:** Declares TWCC header extension type and instance/class structs.
- **Important symbols/config:**
  - Instance fields: `seqnum`, `n_streams`
  - Registration declare: `rtphdrexttwcc`
- **Dependencies:** GStreamer RTP extension base.
- **Integration role:** Exposes TWCC object layout/APIs used by implementation and plugin registration.
- **Risks/study notes:** Uses legacy-style type macros (not `G_DECLARE_FINAL_TYPE`), consistent with older module style.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpjitterbuffer.c`
- **Purpose:** Core RTP jitter buffer element: reordering, loss handling, retransmission scheduling, timing/sync reconstruction, stats.
- **Important symbols/config:**
  - Element: `rtpjitterbuffer`
  - Key properties: `latency`, `drop-on-latency`, `do-lost`, `do-retransmission`, full RTX tuning set, RFC7273 sync toggles, NTP reference meta options.
  - Signals/actions: `request-pt-map`, `clear-pt-map`, `handle-sync`, `set-active`, `on-npt-stop`.
  - Internal architecture: queue + timer queues + dedicated timer thread + srcpad task + multiple condition variables.
  - Sync sources: RTCP SR, inband NTP-64 RTP hdr ext (`ntp64_ext_id`), RTP-Info caps fields.
- **Dependencies:**
  - Internal helpers: `rtpjitterbuffer.h`, `rtpstats.h`, `rtptimerqueue.h`, `gstrtputils.h`
  - RTP/RTCP APIs, `gst/net` clocks (NTP/PTP), GStreamer segment/clock/task/event/query subsystems.
- **Integration role:**
  - Central in `rtpbin` pipelines for network jitter smoothing and loss/RTX control.
  - Emits upstream retransmission requests and downstream lost-packet events; also emits sync structures for session-level alignment.
- **Risks/study notes:**
  - Highly concurrency-sensitive (locks + task thread + timer thread); state transitions/flush paths are critical failure surfaces.
  - Complex loss/reorder heuristics (gap buffering/reset, adaptive timers) can produce edge-case behavior under bursty disorder.
  - In class init, `min-sync-interval` property is installed using `PROP_SYNC_INTERVAL` instead of `PROP_MIN_SYNC_INTERVAL` (appears to be an enum/property-ID mismatch risk).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpjitterbuffer.h`
- **Purpose:** Public element/class declaration for `GstRtpJitterBuffer`.
- **Important symbols/config:**
  - Type macros and class callbacks for `request_pt_map`, `handle_sync`, `clear_pt_map`, `set_active`.
  - `GST_ELEMENT_REGISTER_DECLARE (rtpjitterbuffer)`.
- **Dependencies:** GStreamer core + RTP buffer headers.
- **Integration role:** ABI/API surface for element use and subclass/signal hookups.
- **Risks/study notes:**
  - Macro `GST_IS_RTP_JITTER_BUFFER_CLASS(obj)` references `klass` token (likely typo pattern); worth verifying in upstream headers/tooling.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpmanager.c`
- **Purpose:** Plugin entry point registering RTP manager elements/header extensions.
- **Important symbols/config:**
  - `plugin_init()` with `GST_ELEMENT_REGISTER(...)` for `rtpbin`, `rtpjitterbuffer`, `rtpmux`, TWCC/RID/NTP hdr extensions, etc.
  - `GST_PLUGIN_DEFINE(..., rtpmanager, ...)`.
- **Dependencies:** All included element headers in this submodule.
- **Integration role:** Single registration hub; determines runtime availability of RTP stack components.
- **Risks/study notes:** Registration success is OR-accumulated into `ret`; check conventions in surrounding codebase if strict failure handling is desired.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpmux.c`
- **Purpose:** RTP muxer combining multiple RTP sink pads into one RTP stream/SSRC while rewriting seqnum/SSRC/timestamps.
- **Important symbols/config:**
  - Element: `rtpmux` with request pads `sink_%u` and always `src`.
  - Properties: `timestamp-offset`, `seqnum-offset`, readonly `seqnum`, mutable `ssrc`.
  - Core flow: per-buffer rewrite in `process_buffer_locked()`, list support, sticky event forwarding, caps negotiation enforcing clock-rate compatibility.
  - Collision handling via upstream custom event `GstRTPCollision` (select new SSRC and update caps).
- **Dependencies:** RTP buffer APIs, caps/query negotiation, per-pad private state (`GstRTPMuxPadPrivate`).
- **Integration role:** Session-side mux stage for combining compatible RTP sources before transport.
- **Risks/study notes:**
  - Caps logic keeps only clock-rate (and sometimes SSRC) for compatibility checks; payload/encoding mismatches are intentionally relaxed by design.
  - Correct timestamp normalization depends on per-pad `timestamp-offset` and segment handling; mixed upstream timestamp quality can impact output timing continuity.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpmux.h`
- **Purpose:** Public declarations for `GstRTPMux` and subclass hook points.
- **Important symbols/config:**
  - Struct fields for seqnum/SSRC bases, offsets, `last_pad`, and subclass vfuncs:
    - `accept_buffer_locked`
    - `src_event`
  - `GstRTPMuxPadPrivate` stores per-sink timestamp offset + segment.
- **Dependencies:** GStreamer core/RTP headers.
- **Integration role:** ABI contract for `rtpmux` and derived muxers (e.g., specialized mux behavior via vfuncs).
- **Risks/study notes:**
  - Similar macro typo pattern: `GST_IS_RTP_MUX_CLASS(obj)` references `klass` token; verify generated use sites/compilers tolerate it.

