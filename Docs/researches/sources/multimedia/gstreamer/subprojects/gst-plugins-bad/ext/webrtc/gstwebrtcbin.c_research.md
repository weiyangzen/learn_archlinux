# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/gstwebrtcbin.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/gstwebrtcbin.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/gstwebrtcbin.c/chunk-a4bf4e2ed26b-00001-of-00002_research.md` |
| 2 | 262144-324576 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/gstwebrtcbin.c/chunk-a4bf4e2ed26b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a4bf4e2ed26b-00001-of-00002`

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

### Chunk 2: `chunk-a4bf4e2ed26b-00002-of-00002`

## CHUNK Notes — `gstwebrtcbin.c` (bytes 262144-324576)

### Purpose in this chunk
This section covers `GstWebRTCBin` runtime wiring and lifecycle: RTPBin setup, pad/transceiver allocation, close-state handling (per W3C close algorithm), property/signal registration, and object init/disposal/finalization.

### Important symbols and configuration
- `_create_rtpbin()`: creates `rtpbin`, forces `rtp-profile=savpf`, enables `do-lost`, connects many RTP/SSRC/FEC/jitter/storage callbacks.
- `on_rtpbin_new_jitterbuffer()`, `jitter_buffer_set_retransmission()`: tries to enable retransmission/NACK behavior on new jitterbuffers via SSRC map.
- `on_rtpbin_new_storage()` and `_update_rtpstorage_latency()`: set RTP storage `size-time` to `jb_latency + RTPSTORAGE_EXTRA_TIME` (ms → ns).
- `gst_webrtc_bin_change_state()`: enforces ICE/DTLS availability, starts/stops internal thread, sets running flag, forces `NO_PREROLL` on `READY->PAUSED`.
- `gst_webrtc_bin_request_new_pad()`: core sink pad request path; validates name/caps/m-line lock, reuses or creates transceiver, blocks pad initially, peeks outgoing RTP SSRC for mapping, tracks pending sink transceivers.
- `peek_sink_buffer()` / `sink_pad_buffer_peek()`: inspects RTP SSRC from outgoing buffers, updates SSRC map + RTX SSRC fallback mapping.
- `gst_webrtc_bin_close()`: implements close procedure semantics (is_closed, signaling state, data channels closed, SCTP/DTLS shutdown, async ICE close via promise callback).
- Property handlers:
  - network/policy: `stun-server`, `turn-server`, `bundle-policy`, `ice-transport-policy`, `http-proxy`
  - media behavior: `latency`, `reuse-source-pads`
  - state/description readbacks: signaling/connection/ICE states and local/remote descriptions.
- `gst_webrtc_bin_class_init()`: registers pad templates, metadata, all properties, and major action/event signals (`create-offer/answer`, set descriptions, add ICE candidate, close, get-stats, transceiver/data-channel APIs, aux sender hooks).
- `gst_webrtc_bin_init()/dispose()/finalize()`: allocates arrays/locks/rtpbin, sets initial closed state and default latency, and performs teardown/unref.

### Dependencies
- GStreamer core (`GstElement`, `GstPad`, probes, state machine, `GstPromise`, `GObject` properties/signals).
- RTP stack (`rtpbin`, jitterbuffer/storage, RTP buffer parsing).
- WebRTC internals (`GstWebRTCICE`, transceivers, DTLS/SCTP transports, session descriptions, stats enums/types).
- GLib threading/memory (`GMutex`, `GCond`, `GWeakRef`, `GPtrArray`, `GArray`, atomic rc box).

### Integration role
This is the orchestration layer between public WebRTC-bin API and internal transport/media machinery:
- maps application pad requests to transceiver graph state,
- bridges runtime RTP observations (SSRC) into negotiation/transmission metadata,
- exposes WebRTC-like control surface through GObject properties and signals,
- keeps lifecycle transitions consistent with both GStreamer state model and WebRTC close semantics.

### Risks and edge cases
- Close is partly async (ICE close), while spec language suggests abrupt sync teardown; potential timing races for callers expecting immediate final state.
- Pad request matching is strict on caps/kind/direction; mismatch paths fail hard and can surprise dynamic pipelines.
- RTX SSRC fallback uses random generation; collision handling is TODO/commented risk.
- `READY->PAUSED` return is intentionally mangled to `NO_PREROLL` due to `nicesrc` behavior; non-obvious for pipeline integrators.
- Heavy lock usage (`PC_LOCK`, `DC_LOCK`, object locks) means deadlock/order discipline is critical; this chunk doesn’t show global lock-order policy.

### Study notes
- Cross-read earlier/later parts for:
  - implementations of callbacks connected in `_create_rtpbin()`,
  - SSRC map structures and negotiation update paths,
  - `_start_thread/_stop_thread/_quit_pc_loop` internals.
- Verify how `reuse-source-pads` affects src pad EOS behavior in renegotiation code paths (mentioned in property docs, logic likely elsewhere).
- Stats signal docs are extensive here; actual stats collection logic is outside this chunk and worth separate tracing.
