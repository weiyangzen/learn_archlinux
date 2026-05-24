# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/janus/janusvideoroom.py

Source group: `group-024073-e83def9d272a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [janusvideoroom.py](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/janus/janusvideoroom.py)

- **Purpose**: Standalone Janus VideoRoom publisher/subscriber demo that wires GStreamer `webrtcbin` media negotiation to Janus signaling over WebSocket, then renders incoming audio/video locally.
- **Important symbols/configuration**:
  - `DO_VP8`, `DO_RTX`, `VIDEO_SRC` select codec, retransmission behavior, and capture source.
  - `PIPELINE_DESC` defines the send path: source -> convert/encode/pay -> RTP -> `webrtcbin` (`sendrecv`) with Google STUN.
  - Event model via `attrs`: `PluginData`, `WebrtcUp`, `Media`, `SlowLink`, `HangUp`, `Ack`, `Jsep`.
  - `JanusGateway` handles Janus session lifecycle (`connect`, `attach`, `sendmessage`, `sendtrickle`, `keepalive`, `recv` parsing).
  - `WebRTCClient` handles SDP/ICE and GStreamer callbacks (`on_negotiation_needed`, `on_offer_created`, `handle_sdp`, `extract_ice_from_sdp`, dynamic decode chain creation).
  - Hard-coded room join payload in `loop()`: `room: 1234`, `ptype: publisher`.
- **Dependencies**:
  - Python: `asyncio`, `websockets`, `attrs`, `ssl`, `json`, `argparse`.
  - GI bindings: `Gst`, `GstWebRTC`, `GstSdp`.
  - Runtime GStreamer plugins checked by `check_plugins()` (`opus`, `vpx`, `nice`, `webrtc`, `dtls`, `srtp`, `rtp`, `rtpmanager`, test sources).
  - External Janus server implementing `janus.plugin.videoroom`.
- **Integration role**: Example bridge between Janus signaling protocol and GStreamer WebRTC media plane. It demonstrates transaction-based Janus messaging, publish offer flow, answer handling, trickle ICE, and media sink setup.
- **Risks / weaknesses**:
  - Async model is fragile: callbacks create new event loops (`asyncio.new_event_loop().run_until_complete(...)`) inside GStreamer signal handlers.
  - `_messages` is a `set`, so message ordering is lost and duplicate payloads collapse.
  - Heavy use of `assert` for protocol/state validation; failures crash instead of recover.
  - Minimal error-path handling for malformed Janus payloads and plugin responses.
  - Security/config rigidity: ad-hoc TLS context setup, fixed STUN server, fixed room id (`1234`), limited CLI configurability.
  - `on_incoming_stream` links `webrtc` to `decodebin` in a simplistic way; dynamic-pad handling is demo-level and may break on more complex streams.
- **Study notes**:
  - Good reference for Janus message shapes (`create`, `attach`, `message`, `trickle`, `keepalive`) and expected event types.
  - Useful pattern for `webrtcbin` offer creation and remote answer application via `GstWebRTC.WebRTCSessionDescription`.
  - Includes workaround of extracting ICE candidates from SDP for older GStreamer behavior, which is historically relevant when reading legacy WebRTC examples.

