# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtprtxreceive.c

Source group: `group-025017-e7722b92cc14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpptdemux.c`
- **Purpose:** `rtpptdemux` splits one RTP input stream into dynamic src pads by RTP payload type (PT), with one pad per PT (`src_%u`).
- **Important symbols/config:**
  - Signals: `request-pt-map`, `new-payload-type`, `payload-type-change`, action `clear-pt-map`.
  - Property: `ignored-payload-types` (array) to drop selected PTs instead of creating pads.
  - Per-pad state: `GstRtpPtDemuxPad { pad, pt, newcaps }`.
- **Dependencies:** GStreamer core (`GstElement`, pads/events/caps), RTP helpers (`gstrtpbuffer`), GLib containers/values/signals.
- **Integration role:** Usually downstream of jitter/session handling; asks app/owner for PT→caps mapping, creates PT-specific RTP branches, forwards packet-loss custom event to `last_pt` pad.
- **Risks/edge cases:**
  - PT map/caps quality is external (`request-pt-map`); missing caps is fatal (`GST_FLOW_ERROR`).
  - `last_pt` routing for `GstRTPPacketLost` may misroute if stream rapidly alternates PTs.
  - Concurrent pad-map updates rely on object lock; dynamic pad churn can be race-prone if misused externally.
- **Study notes:** Good reference for dynamic pad creation order correctness (stream-start before caps before other sticky events), and for caps rewriting (`payload`, `ssrc`, `ssrc-*` filtering).

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpptdemux.h`
- **Purpose:** Public type/class declaration for `GstRtpPtDemux`.
- **Important symbols/config:** Instance fields (`sink`, `last_pt`, `srcpads`, `ignored_pts`), class signal vfuncs (`request_pt_map`, `new_payload_type`, `payload_type_change`, `clear_pt_map`).
- **Dependencies:** `gst/gst.h` and GObject type macros.
- **Integration role:** Defines ABI contract for apps/elements using PT-map signaling and pad-change notifications.
- **Risks:** `ignored_pts` stored as generic `GValue` array; callers must provide valid integer values.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtprtxqueue.c`
- **Purpose:** `rtprtxqueue` keeps a short RTP history and retransmits requested packets without RFC4588 encapsulation (same SSRC/PT).
- **Important symbols/config:**
  - Properties: `max-size-time` (ms), `max-size-packets`, read-only `requests`, `fulfilled-requests`.
  - Request handling: upstream custom event `GstRTPRetransmissionRequest`.
  - Storage: `GQueue` history + `pending` list for matched retransmits.
- **Dependencies:** GStreamer pads/events/buffers, RTP parser (`gstrtpbuffer`), GLib `GQueue/GList/GMutex`.
- **Integration role:** Lightweight retransmit helper for `rtpbin` pipelines that do not use RFC4588 sender/receiver pair.
- **Risks/edge cases:**
  - Retransmission is deferred until next normal chain/chain-list call; idle streams delay fulfillment.
  - Request lookup is linear scan by seqnum.
  - Queue includes segment events plus buffers; timing trim logic depends on segment bookkeeping.
- **Study notes:** Contrast this element with `rtprtxsend` (threaded, RFC4588-compliant path).

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtprtxqueue.h`
- **Purpose:** Type/instance definition for `GstRTPRtxQueue`.
- **Important symbols/config:** `queue`, `pending`, lock, size limits, head/tail segments, request counters.
- **Dependencies:** `gst/gst.h`, `gst/rtp/gstrtpbuffer.h`.
- **Integration role:** Exposes internal fields used by queue/event/chain logic in `.c`.
- **Risks:** Header macro `GST_IS_RTP_RTX_QUEUE_CLASS(obj)` uses `klass` token in macro body (looks typo-prone).

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtprtxreceive.c`
- **Purpose:** `rtprtxreceive` decapsulates RFC4588 RTX packets back into original RTP packets and associates RTX SSRC streams with master SSRC streams.
- **Important symbols/config:**
  - Properties: `ssrc-map`, `payload-type-map`, `num-rtx-requests`, `num-rtx-packets`, `num-rtx-assoc-packets`.
  - Signals/actions: `add-extension`, `clear-extensions` for RID/repaired-RID header extension handling.
  - Association state: `ssrc2_ssrc1_map`, `seqnum_ssrc1_map`, timeout `ASSOC_TIMEOUT`.
- **Dependencies:** RTP buffer/header-extension APIs, GLib hash tables, GStreamer events/caps/buffers.
- **Integration role:** Receiver-side counterpart to `rtprtxsend`; expected between session path and jitterbuffer/SSRC demux in RTX-enabled sessions.
- **Risks/edge cases:**
  - Association heuristic can drop valid RTX packets if requests are missing/late/conflicting.
  - Same-seqnum requests across different streams are explicitly constrained (RFC4588 caveat).
  - Header extension rewrite path is complex; malformed ext data falls back to copy-as-is.
- **Study notes:** Key logic is in `gst_rtp_rtx_receive_src_event()` (request tracking) and `gst_rtp_rtx_receive_chain()` (association + packet rebuild).

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtprtxreceive.h`
- **Purpose:** Declaration for `GstRtpRtxReceive` state.
- **Important symbols/config:** SSRC/PT maps, counters, `last_time`, RID extension pointers, `dummy_writable` scratch buffer.
- **Dependencies:** `gst/gst.h`, `gst/rtp/rtp.h`.
- **Integration role:** Defines the mutable runtime state for RFC4588 receive association and rewrite.
- **Risks:** Bidirectional SSRC map sharing one hash table requires strict uniqueness assumptions.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtprtxsend.c`
- **Purpose:** `rtprtxsend` stores RTP history and emits RFC4588 retransmission packets on request.
- **Important symbols/config:**
  - Properties: `ssrc-map`, `payload-type-map`, `max-size-time`, `max-size-packets`, stats, `clock-rate-map`.
  - Signals/actions: `add-extension`, `clear-extensions`.
  - Per-SSRC state: `SSRCRtxData { rtx_ssrc, seqnum_base/next_seqnum, clock_rate, queue }`.
  - Async path: retransmit outputs queued via `GstDataQueue` and pushed by pad task (`gst_rtp_rtx_send_src_loop`).
- **Dependencies:** GStreamer RTP/base (`gstdataqueue`), GLib hash tables/sequences, RTP header-extension APIs.
- **Integration role:** Sender-side RTX engine; consumes `GstRTPRetransmissionRequest` from downstream session/jitter logic and emits auxiliary RTX packets.
- **Risks/edge cases:**
  - Request misses are normal when packet aged out or not yet transmitted.
  - Correct behavior depends on accurate PT map and (optionally) clock-rate map.
  - Multiple concurrency domains (stream thread + task thread + events) require lock discipline.
- **Study notes:** `gst_rtp_rtx_buffer_new()` is the core RFC4588 packet constructor (OSN prepend + SSRC/PT/seq rewrite).

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtprtxsend.h`
- **Purpose:** Type/state declaration for `GstRtpRtxSend`.
- **Important symbols/config:** retransmit output queue, per-SSRC data maps, PT/clock-rate maps, size limits, stats, RID extension objects.
- **Dependencies:** `gst/gst.h`, `gst/rtp/rtp.h`, `gst/base/gstdataqueue.h`.
- **Integration role:** Defines persistent sender RTX state consumed by the `.c` logic.
- **Risks:** Correctness depends on map consistency across runtime property updates.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpsession.c`
- **Purpose:** `rtpsession` is the RTP/RTCP session manager element wrapping internal `RTPSession` logic (RFC3550-style participant/state management, RTP validation, RTCP scheduling, NACK/TWCC/key-unit signaling).
- **Important symbols/config:**
  - Request pads: `recv_rtp_sink`, `recv_rtcp_sink`, `send_rtp_sink`, `send_rtcp_src`.
  - Dynamic src pads created alongside sinks: `recv_rtp_src`, `sync_src`, `send_rtp_src`.
  - Signals: PT-map (`request-pt-map`, `clear-pt-map`) and many SSRC lifecycle notifications.
  - Properties: bandwidth/RTCP knobs, probation/dropout/misorder, profile, NTP time source, RTCP sync mode, timeout behavior, stats/TWCC.
  - Private runtime: RTCP scheduling thread state, pt-map cache, latency/clock mapping fields, RTX counters.
- **Dependencies:** internal `rtpsession.h`/`RTPSession` core + GStreamer RTP APIs + GLib threading (`GThread`, mutex/cond).
- **Integration role:** Central orchestrator used directly or inside `rtpbin`; bridges RTP/RTCP packets/events between pipeline pads and session core callbacks.
- **Risks/edge cases:**
  - Timing correctness depends on segment timestamps, configured latency, clock availability, and `ntp-time-source`.
  - Threaded RTCP scheduler and pad dataflow interact; stop/join sequencing is carefully handled but complex.
  - PT map caching can become stale until `clear-pt-map`.
- **Study notes:** Start with callback bridge points (`gst_rtp_session_process_rtp/send_rtp/send_rtcp/sync_rtcp`) and custom event translation (`GstRTPRetransmissionRequest`, `GstForceKeyUnit`, TWCC).

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpsession.h`
- **Purpose:** Public type/class declaration for `GstRtpSession`.
- **Important symbols/config:** visible pad/segment fields, `GstRtpSessionPrivate *priv`, class signal vfunc signatures, `GstRtpNtpTimeSource` enum.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** ABI-level contract for session element and signal hooks.
- **Risks:** Most logic is private; direct field assumptions outside element internals are fragile.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpssrcdemux.c`
- **Purpose:** `rtpssrcdemux` splits RTP/RTCP traffic by SSRC, creating paired dynamic pads per SSRC (`src_%u`, `rtcp_src_%u`).
- **Important symbols/config:**
  - Property: `max-streams` cap on number of SSRC streams.
  - Signals/actions: `new-ssrc-pad`, `removed-ssrc-pad`, action `clear-ssrc`.
  - Pad bookkeeping: `GstRtpSsrcDemuxPads { ssrc, rtp_pad, rtcp_pad }`.
  - Custom sticky-forwarding path adds `ssrc` to caps/stream-start events.
- **Dependencies:** RTP and RTCP buffer parsers, GStreamer dynamic pad/event/query APIs, GLib list + recursive mutex.
- **Integration role:** Downstream splitter after session/receive stages, enabling one branch per media source SSRC.
- **Risks/edge cases:**
  - If `max-streams` reached, new SSRC traffic is dropped with warning.
  - RTCP routing assumes sender SSRC can be extracted from first valid RTCP packet type subset.
  - Dynamic pad removal during push is explicitly handled, but still a churn-sensitive path.
- **Study notes:** Useful template for dual-protocol demux (RTP + RTCP) with synchronized pad lifecycle and event rewriting.

