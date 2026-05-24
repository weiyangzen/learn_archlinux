### Chunk Notes: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml` (chunk `0cb402cf2ec6-00008-of-00008`)

**Purpose**
- This chunk is generated API metadata (GObject-introspection-style XML) used to build C# bindings for late-file namespaces: `Gst.WebRTC` and `Gst.RtspServer`.
- It encodes callable surface (methods/virtuals/signals/properties/fields), version gates, ownership, nullability, and callback marshalling rules.

**Important symbols / configuration**
- **WebRTC ICE layer**: `GstWebRTCICE`, `GstWebRTCICEStream`, `GstWebRTCICETransport`, candidate structs (`GstWebRTCICECandidate`, `...Pair`, `...Stats`), session description (`GstWebRTCSessionDescription`).
- **RTSP server stack**: `GstRTSPServer`, `GstRTSPClient`, `GstRTSPMedia`, `GstRTSPMediaFactory`, `GstRTSPMountPoints`, `GstRTSPSession`, `GstRTSPStream`, `GstRTSPStreamTransport`, `GstRTSPThreadPool`, plus ONVIF subclasses.
- **Config-heavy properties**: transport/protocol/profile settings, latency/buffer/TTL, auth/TLS setup, session timeout/max sessions, multicast and retransmission knobs.
- **Version/deprecation markers**: many APIs gated (`1.6`..`1.28`), e.g. `GetSelectedPair` deprecated in `1.28`.
- **Binding warnings embedded**: repeated `<warning>missing glib:type-name</warning>`, plus renamed signal (`send-message` -> `SendMessageEvent`).

**Dependencies**
- Core GStreamer + GObject types (`GstObject`, `GstElement`, `GstCaps`, `GstBuffer`, `GstMiniObject`).
- GLib/GIO/networking (`GMainContext`, `GSource`, `GSocket`, `GTls*`, `GError`).
- RTSP/SDP/WebRTC domain structs (`GstRTSPMessage`, `GstRTSPTransport`, `GstSDPMessage`, ICE stats/candidates).

**Integration role**
- Defines interop contract consumed by gstreamer-sharp codegen/runtime marshaller.
- Drives managed API shape (class hierarchy, virtual override points, signal events, ownership transfer decisions).
- Supports feature exposure by runtime version via `version=` attributes.

**Risks**
- **Marshalling hazards**: triple pointers/null-terminated arrays (`GstWebRTCICECandidateStats***`), out params, callback closures with destroy notifiers.
- **Type metadata gaps**: missing `glib:type-name` can cause weaker/incorrect binding generation for some pointers.
- **Ownership/refcount errors** likely if `owned="true"` semantics are mishandled.
- **API drift/quirks**: typos like `IsStopOnDisonnect` and signal renames can create surprising managed names and compatibility traps.

**Study notes**
- Map lifecycle flows first:
  - WebRTC: ICE stream/transport creation → candidate gather/add → selected pair/state signals.
  - RTSP: server → client → media factory/media → session/session media → stream/transport.
- Track all `version` and `deprecated-version` tags when validating target GStreamer runtime.
- For binding audits, prioritize entries with warnings + complex pointer signatures + callback closures.
