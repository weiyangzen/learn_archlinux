# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/js/index.html

Source group: `group-024090-888f915ea05b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/js/Dockerfile`

- **Purpose**: Builds a static web container (Nginx) for the WebRTC JS demo and applies runtime-default patches to `webrtc.js`.
- **Important configuration/symbols**:
  - `FROM nginx:latest`: unpinned base image (behavior may drift over time).
  - `COPY . /usr/share/nginx/html`: serves whole directory as static assets.
  - `sed` patch 1: sets `default_peer_id = 1`.
  - `sed` patch 2: rewrites `wss` to `ws` in JS signaling URL construction.
- **Dependencies**: Docker, Nginx image, GNU `sed` in image layer.
- **Integration role**: Packaging layer that modifies browser signaling defaults without changing source files directly.
- **Risks**:
  - `nginx:latest` reproducibility/supply-chain drift.
  - Forced `ws` disables TLS for signaling; unsafe on non-local networks.
  - Hardcoded peer ID `1` can cause collisions when multiple clients run.
  - Text replacement is brittle if upstream JS changes formatting/strings.
- **Study notes**:
  - Check whether this image is intended only for local demo.
  - Consider pinning image tag/digest and making peer ID / ws-vs-wss configurable via env or URL params.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/js/index.html`

- **Purpose**: UI shell for the sendrecv WebRTC demo; wires page lifecycle to signaling connect and option parsing via URL hash.
- **Important symbols/configuration**:
  - Loads `adapter-latest.js` (WebRTC compatibility shim) and local `webrtc.js`.
  - `window.onload = websocketServerConnect;` auto-connects to signaling server.
  - `DOMContentLoaded` hash parser supports:
    - `remote-offerer=1`
    - `data-channel=1`
    - `peer-id=<id>`
    - `connect=1` (delayed auto-connect call)
  - UI controls: peer ID input/button, `remote-offerer` checkbox, `data-channel` checkbox, status field, constraints textarea.
- **Dependencies**:
  - External CDN: `https://webrtc.github.io/adapter/adapter-latest.js`.
  - JS globals/functions defined in `webrtc.js`.
- **Integration role**: Human-control layer for signaling + media constraints; enables parameterized demo behavior for testing.
- **Risks**:
  - External script dependency may break offline/restricted environments.
  - Uses inline event handlers (`onclick`, `onkeypress`, `onchange`) and global functions.
  - Auto-connect plus delayed hash-driven connect can create race/duplicate flows if state handling regresses.
- **Study notes**:
  - Hash-based presetting is useful for reproducible test scenarios.
  - Validate whether `onTextKeyPress()` without explicit event argument behaves consistently across browsers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/js/webrtc.js`

- **Purpose**: Full client-side signaling + WebRTC negotiation logic for browser peer in a GStreamer sendrecv demo, including optional data channel.
- **Important symbols/configuration**:
  - Signaling config globals: `ws_server`, `ws_port`, `default_peer_id`.
  - WebRTC config: `rtc_configuration` with Google STUN server.
  - Media defaults: `default_constraints` (720p ideal + audio true).
  - Core state: `peer_connection`, `ws_conn`, `send_channel`, `local_stream`, `connect_attempts`.
  - Negotiation race guards: `callCreateTriggered`, `makingOffer`, `isSettingRemoteAnswerPending`.
  - Signaling protocol messages: `HELLO`, `SESSION <id>`, `SESSION_OK`, `OFFER_REQUEST`, JSON `{sdp:...}` / `{ice:...}`.
- **Dependencies**:
  - Browser Web APIs: `WebSocket`, `RTCPeerConnection`, `RTCIceCandidate`, `getUserMedia`.
  - DOM elements from `index.html` (`status`, `constraints`, `peer-connect`, etc.).
  - Adapter shim behavior for cross-browser compatibility.
- **Integration role**:
  - Connects to signaling server, registers peer ID, starts/answers sessions.
  - Creates tracks + preview, handles remote tracks, ICE exchange, renegotiation.
  - Supports two offer models: local offerer or remote-offerer request flow.
  - Handles data channel both when locally created and when remotely offered.
- **Risks**:
  - Uses undeclared assignments (`peer_id`, `msg`, `textarea`) creating implicit globals.
  - `onLocalDescription()` appears unused; potential stale path.
  - `wss` assumed in code but container patch may force `ws`; security depends on deployment.
  - Basic retry logic (`connect_attempts > 3`) may stop recovery in flaky networks.
  - Multiple DOM/video element appends rely on cleanup timing; potential UI residue if lifecycle changes.
- **Study notes**:
  - Negotiation collision handling follows “perfect negotiation”-style safeguards; review alongside MDN patterns.
  - `local_stream` is a Promise (not stream object), so downstream code must keep promise-aware handling.
  - Good target for lint hardening (`no-undef`, `no-implicit-globals`) and extracting signaling constants/protocol docs.

