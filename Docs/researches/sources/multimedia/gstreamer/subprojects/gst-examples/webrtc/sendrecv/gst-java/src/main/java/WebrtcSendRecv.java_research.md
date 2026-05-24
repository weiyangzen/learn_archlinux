# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-java/src/main/java/WebrtcSendRecv.java

Source group: `group-024085-0594158d6229`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `WebrtcSendRecv.java`

### Purpose
Java GStreamer WebRTC demo client that:
- Connects to a signaling server over WebSocket.
- Negotiates SDP/ICE with a browser peer.
- Sends local test audio/video and renders incoming remote streams.

### Important Symbols / Configuration
- `REMOTE_SERVER_URL`: default signaling endpoint `wss://webrtc.gstreamer.net:8443`.
- `VIDEO_BIN_DESCRIPTION`: test video pipeline ending in VP8 RTP (`payload=97`).
- `AUDIO_BIN_DESCRIPTION`: test audio pipeline ending in OPUS RTP (`payload=96`).
- Constructor:
  - `Gst.init()`
  - Creates `WebRTCBin("sendrecv")`, parsed audio/video bins, and a `Pipeline`.
  - Registers `onNegotiationNeeded`, `onIceCandidate`, `onIncomingStream`.
- CLI args:
  - `--server=...`
  - `--peer-id=...` (required for session command flow)
- Signaling protocol handling in `webSocketListener`:
  - Sends `"HELLO 564322"` on open.
  - Expects `"HELLO"` then sends `"SESSION <peerId>"`.
  - On `"SESSION_OK"` starts media pipeline (`pipe.play()`).
  - Routes other text payloads to SDP/ICE JSON parser (`handleSdp`).

### Dependencies
- GStreamer Java bindings (`org.freedesktop.gstreamer.*`, `WebRTCBin`, `DecodeBin`, `Pipeline`, `Bus`).
- Async HTTP/WebSocket client (`org.asynchttpclient.*`).
- Jackson (`ObjectMapper`, `JsonNode`) for signaling JSON.
- SLF4J for logging.

### Integration Role
- Acts as an end-to-end example bridging:
  - signaling transport (WebSocket),
  - negotiation lifecycle (offer creation, remote answer, ICE exchange),
  - media graph construction (local encode/pay + remote decode/sink).
- Intended to interoperate with the GStreamer demo signaling server and browser JS app.

### Risks / Weak Spots
- `--peer-id` is only loosely validated (logs “at least peer-id” but checks only `args.length == 0`).
- Uses insecure trust manager (`setUseInsecureTrustManager(true)`), unsafe beyond demo use.
- Hardcoded `"HELLO 564322"` token and protocol assumptions may break with server changes.
- Incoming stream linking appears broad (`webRTCBin.link(decodebin)` vs per-pad linking), potentially fragile for multi-pad cases.
- Dynamic element names are reused constants (`"my-videoqueue"`, etc.); multiple streams of same type may collide.
- Limited error recovery: errors mostly log + `Gst.quit()`; no reconnect/retry paths.

### Study Notes
- Good reference for `WebRTCBin` callback flow:
  1. `onNegotiationNeeded` -> `createOffer`
  2. `onOfferCreated` -> `setLocalDescription` + send SDP offer JSON
  3. `handleSdp` -> apply remote answer / add ICE candidate
  4. `onIncomingStream` + `DecodeBin` pad-added handlers for sink graph creation
- Demonstrates dynamic pipeline expansion (`pipe.add(...)`, `syncStateWithParent()`) for remote media.
- Bus logging (`EOS`, `ERROR`, state changes) is useful for tracing runtime state transitions during negotiation/media start.

