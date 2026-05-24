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
