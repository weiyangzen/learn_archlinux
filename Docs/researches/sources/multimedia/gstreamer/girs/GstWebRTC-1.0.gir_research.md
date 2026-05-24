# Research: sources/multimedia/gstreamer/girs/GstWebRTC-1.0.gir

Source group: `group-023722-3e17773e1ea9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/girs/GstWebRTC-1.0.gir`

**Purpose**
- Auto-generated GObject Introspection Repository (GIR) for `gstreamer-webrtc-1.0` (`libgstwebrtc-1.0.so.0`).
- Defines the `GstWebRTC` public API surface for language bindings (Python/JS/etc.), not implementation logic.
- Mirrors WebRTC concepts (ICE/DTLS/SCTP/RTP/SDP/data channels) into typed GObject metadata.

**Important symbols / configuration**
- Top-level metadata:
  - Includes: `Gst-1.0`, `GstSdp-1.0`
  - C include: `gst/webrtc/webrtc.h`
  - Namespace: `GstWebRTC` v`1.0`
- Core classes:
  - `WebRTCICE`, `WebRTCICEStream`, `WebRTCICETransport`
  - `WebRTCDTLSTransport`, `WebRTCSCTPTransport`
  - `WebRTCDataChannel`
  - `WebRTCRTPReceiver`, `WebRTCRTPSender`, `WebRTCRTPTransceiver`
  - `WebRTCSessionDescription`
- Key records/value objects:
  - `WebRTCICECandidate`, `WebRTCICECandidateStats`, `WebRTCICECandidatePair`
- Key enums/state models:
  - Signaling/connection: `WebRTCSignalingState`, `WebRTCPeerConnectionState`
  - ICE/DTLS/SCTP states and roles
  - SDP: `WebRTCSDPType`
  - Policy/priorities: bundle/transport policy, `WebRTCPriorityType`
  - Errors: `WebRTCError` (with quark domain)
- Versioned API evolution is explicit (`version="1.20"`, `1.22`, `1.28`), with deprecations marked in-place.

**Dependencies**
- Heavy dependency on GLib/GObject ownership and lifecycle semantics (`transfer-ownership`, nullable, callbacks with `GDestroyNotify`).
- Uses GStreamer types (`Gst.Object`, `Gst.Promise`, `Gst.Caps`) and SDP types (`GstSdp.SDPMessage`).
- Tied to `gst-plugins-bad/gst-libs/gst/webrtc/*` headers/sources as canonical definitions.

**Integration role**
- Acts as the contract between C WebRTC library APIs and GI-based consumers.
- Encodes properties, signals, virtual methods, and constructor/method signatures needed by dynamic bindings.
- Preserves API compatibility metadata (moved symbols, deprecations, added methods) for multi-version consumers.

**Risks / sharp edges**
- File is generated; manual edits are non-persistent and incorrect workflow.
- Many APIs are abstract-class-based; consumers must not assume direct instantiation.
- Ownership semantics are easy to misuse in bindings (notably `full` returns for candidate/session objects).
- Deprecation traps:
  - `WebRTCDataChannel.send_data/send_string` deprecated in favor of `*_full` variants.
  - `WebRTCICE.get_selected_pair` deprecated in favor of transport-level selected pair API.
- Version-gated symbols (especially `1.28` candidate/transport additions) require runtime capability checks.
- Non-introspectable macros won’t be available in GI consumers (`introspectable="0"`).

**Study notes**
- Start with object graph: `ICETransport -> DTLSTransport -> SCTP/DataChannel` and `RTP Sender/Receiver/Transceiver`.
- Track async/error flow via `Gst.Promise`, `throws`, and `WebRTCError` domain usage.
- For compatibility work, diff by `version`/`deprecated-version` attributes first.
- Use docsections/spec links in this GIR to map each class to corresponding W3C WebRTC concepts.

