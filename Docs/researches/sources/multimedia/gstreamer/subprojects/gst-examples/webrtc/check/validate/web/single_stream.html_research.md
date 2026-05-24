# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/check/validate/web/single_stream.html

Source group: `group-024072-b2f012b7f669`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/check/validate/web/single_stream.html`
- **Purpose**: Minimal browser test page for a single WebRTC stream scenario, intended to pair with the GStreamer WebRTC validate/signaling flow.
- **Important symbols/config**:
  - Loads `adapter-latest.js` (WebRTC compatibility shim) and local `webrtc.js`.
  - `window.onload = websocketServerConnect;` makes signaling connection startup automatic.
  - UI anchors used by JS: `#stream` video element, `#status`, `#text`, `#peer-id`.
  - `.error` CSS class is the only visual error-state styling.
- **Dependencies**:
  - External: `https://webrtc.github.io/adapter/adapter-latest.js`.
  - Local: `webrtc.js`.
  - Runtime expectation: reachable WSS signaling server (configured by query params or JS defaults).
- **Integration role**:
  - Acts as the DOM shell for the signaling/state machine in `webrtc.js`.
  - Exposes test-observable status fields likely consumed during validate runs (human/debug visibility).
- **Risks**:
  - External script pinning is floating (`adapter-latest.js`), so behavior can drift over time.
  - No fallback UI when `webrtc.js` fails or signaling is unreachable.
  - `<textarea id="text">` exists but is not wired in this file; possible stale/debug artifact.
- **Study notes**:
  - This file is intentionally thin; most behavior is delegated to `webrtc.js`.
  - Query-string-driven behavior (peer/server/port) is implemented in JS, not here.

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/check/validate/web/webrtc.js`
- **Purpose**: Passive-side demo/control script for WebRTC negotiation with a signaling server, including SDP/ICE exchange, media stream setup, and data channel test control.
- **Important symbols/config**:
  - Connection defaults: `ws_server`, `ws_port` (auto-detected), `default_peer_id`.
  - WebRTC config: `rtc_configuration` with two STUN servers; `default_constraints = {video: true, audio: false}`.
  - Core state: `connect_attempts`, `peer_connection`, `channels`, `ws_conn`, `local_stream_promise`.
  - Main entry: `websocketServerConnect()`.
  - Signaling handlers: `onServerMessage`, `onIncomingSDP`, `onIncomingICE`, `onLocalDescription`.
  - Peer setup: `createCall()` with `RTCPeerConnection`, `onicecandidate`, `onaddstream`, `ondatachannel`.
  - Data channel ops: `addDataChannel`, `closeDataChannel`, `sendDataChannelMessage`, `find_channel`.
- **Dependencies**:
  - Browser Web APIs: `WebSocket`, `RTCPeerConnection`, `RTCIceCandidate`, `navigator.mediaDevices.getUserMedia`, DOM APIs.
  - Adapter shim from HTML is important for cross-browser WebRTC normalization.
  - Signaling protocol is custom string/JSON messages (`HELLO`, `STATE`, `sdp`, `ice`, `DATA_*`, `OPTIONS`, `SET_TITLE`).
- **Integration role**:
  - Bridges browser peer behavior with the GStreamer-side validate harness through explicit status callbacks (`STATE`, `DATA-*`) over WebSocket.
  - Supports externally driven test actions (`CREATE_OFFER`, `CREATE_ANSWER`, `DATA_CREATE`, `DATA_SEND_MSG`, etc.), indicating this is test orchestration-friendly, not just a standalone demo.
- **Risks**:
  - Several implicit globals due to missing declarations (`peer_id`, `msg`, `channel`, `videoTracks`, `audioTracks`, `sdp`), which can cause accidental state leaks.
  - `handleDataChannelError` references `event.target.label` but only receives `error`; likely runtime bug in error path.
  - Uses deprecated stream APIs (`onaddstream`, `addStream`) instead of modern track/transceiver APIs.
  - `setError()` sends on `ws_conn` unconditionally; can fail if socket is closed/not ready.
  - `find_channel` uses `for...in` on array and call sites don’t null-check before `close()`/`send()`.
  - Reconnect loop behavior depends on close/error timing; error path also schedules reconnect.
- **Study notes**:
  - Signaling message vocabulary is central; mapping it is key to understanding validate interactions.
  - “Passive mode” in header comment aligns with reacting to remote control messages rather than autonomous call flow.
  - `handleOptions()` currently only mutates `bundlePolicy`; extensibility point for test-time peer config injection.

