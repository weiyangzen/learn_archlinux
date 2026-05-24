## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/gstwebrtcbin.c` (Chunk 1/2)

### Purpose
Implements core `webrtcbin` peer-connection behavior in GStreamer: transceiver/pad lifecycle, SDP offer/answer generation, ICE/DTLS/SCTP transport orchestration, RTP/RTCP pipeline wiring, and WebRTC state signaling.

### Important symbols and configuration
- Locking/threading:
  - `PC_LOCK/UNLOCK`, `ICE_LOCK/UNLOCK`, `DC_LOCK/UNLOCK`
  - dedicated peer-connection thread (`_gst_pc_thread`) with task queue (`gst_webrtc_bin_enqueue_task_full`, `_execute_op`)
- Pad types:
  - `GstWebRTCBinPad`, `GstWebRTCBinSinkPad`, `GstWebRTCBinSrcPad`
  - sink/src templates: `sink_%u` request pad, `src_%u` sometimes pad (`application/x-rtp`)
  - `msid` and `transceiver` properties exposed on pads
- State collation:
  - `_collate_ice_connection_states`, `_collate_ice_gathering_states`, `_collate_peer_connection_states`
  - update tasks notify `ice-*` and `connection-state` properties
- Negotiation:
  - `_check_if_negotiation_is_needed`, `_update_need_negotiation`
  - guards on signaling state, local/remote descriptions, transceiver direction/mline/mid consistency
- SDP construction:
  - `_create_offer_task`, `_create_answer_task`, `sdp_media_from_transceiver`
  - handles bundle policies, ICE credentials, DTLS setup/fingerprint, extmap deduplication, SSRC/MSID, RTX/FEC payload mapping
- Transport/stream mapping:
  - `_find_*` helpers for transceivers/transports/pads/data channels/ICE streams
  - `IceStreamItem`, SSRC map helpers, PT map updates
- Data channels:
  - SCTP transport setup and delayed startup until DTLS connected
  - channel ID generation, ready-state handling, per-channel priority -> DSCP/TOS behavior
- RTP integration:
  - hooks to `rtpbin` (`on_rtpbin_pad_added`, PT map requests, aux sender/receiver, FEC decoder requests, SSRC lifecycle events)

### Dependencies
- Internal modules: `transportstream.h`, `transportreceivebin.h`, `webrtcsdp.h`, `webrtctransceiver.h`, `webrtcdatachannel.h`, `webrtcsctptransport.h`, `utils.h`
- GStreamer subsystems: `rtpbin`, RTP/RTCP, SDP APIs, pad/event/query APIs, promises
- External plugin/runtime requirements checked at runtime:
  - libnice elements: `nicesrc`, `nicesink`
  - DTLS elements: `dtlsdec`, `dtlsenc`
  - SCTP elements: `sctpdec`, `sctpenc`

### Integration role
This file is the orchestration center between WebRTC signaling semantics and actual GStreamer media graph wiring. It translates SDP + transceiver state into concrete bins/pads/links, propagates ICE candidates/state changes, and mediates app-facing signals/properties (`on-negotiation-needed`, `on-ice-candidate`, data-channel/transceiver signals).

### Risks and limitations visible in this chunk
- Heavy concurrency/ordering sensitivity across `pc_lock`, `ice_lock`, `dc_lock` and async task dispatch.
- Multiple explicit `FIXME` areas:
  - partial rollback/pranswer support
  - transceiver stop/recycle edge-cases
  - renegotiation gaps (ICE restarts, some spec corner cases)
  - unspecified state fallbacks in collators
- Strict mline/mid/locked-mline checks can hard-fail renegotiation on mismatch.
- Capability/extmap handling is complex; malformed/duplicated fields can cause negotiation failure.
- Dynamic plugin dependency failures are surfaced at runtime, not compile-time.
- Chunk ends mid-function (`jitter_buffer_set_retransmission`), so downstream jitterbuffer/retransmission behavior is incomplete in this view.

### Study notes
- For architecture tracing, follow this path: `set_*_description -> _set_description_task -> _create_and_associate_transceivers_from_sdp -> _update_transceivers_from_sdp -> pad/transport wiring`.
- For offer/answer debugging, focus on `sdp_media_from_transceiver`, `_create_offer_task`, `_create_answer_task`, and PT/SSRC map helpers.
- For candidate/state race analysis, inspect enqueue points for `_on_local_ice_candidate_task` and `_update_ice_gathering_state_task`.
- Continue with chunk 2 to complete jitterbuffer/NACK behavior and remaining teardown/edge-case handling.
