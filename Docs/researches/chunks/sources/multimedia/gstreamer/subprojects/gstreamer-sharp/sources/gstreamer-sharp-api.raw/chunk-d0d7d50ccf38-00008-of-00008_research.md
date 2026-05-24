## CHUNK Notes: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw` (chunk `...00008-of-00008`)

### Purpose
- This chunk is API metadata (GObject-introspection-like raw schema) used to generate C# bindings for late sections of `GstWebRTC` and a large part of `GstRtspServer`.
- It defines object/class/boxed/struct/enum/callback signatures, ownership rules, signal shapes, version gates, and deprecation markers.

### Important symbols and configuration
- `GstWebRTC` tail:
- `WebRTCICE`, `WebRTCICEStream`, `WebRTCICETransport`, RTP sender/receiver/transceiver, SCTP transport.
- Boxed/value types added in newer versions, especially `1.28`: `WebRTCICECandidate`, `WebRTCICECandidatePair`; candidate-pair API supersedes deprecated `GetSelectedPair`.
- Async callback wiring patterns: closure/destroy/scope (`SetOnIceCandidate`, RTSP send funcs), and nullable inputs (`allow-none`).
- `GstRtspServer` core model:
- Server/client/session graph: `RTSPServer` -> `RTSPClient` -> `RTSPSession`/`RTSPSessionMedia` -> `RTSPMedia`/`RTSPStream`/`RTSPStreamTransport`.
- Media construction/configuration surface: `RTSPMediaFactory`, `RTSPMediaFactoryURI`, `RTSPMountPoints`.
- Auth/permissions/token subsystem: `RTSPAuth`, `RTSPPermissions`, `RTSPToken`, constants like `RTSP_AUTH_CHECK_*`, `RTSP_PERM_*`.
- ONVIF specializations: `RTSPOnvifClient`, `RTSPOnvifMedia`, `RTSPOnvifMediaFactory`, `RTSPOnvifServer`.
- Versioned API evolution appears throughout (`1.6`, `1.8`, `1.12`, `1.14`, `1.16`, `1.18`, `1.20`, `1.22`, `1.24`, `1.26`, `1.28`), affecting binding availability.

### Dependencies
- Heavy dependence on GStreamer core types (`GstElement`, `GstPad`, `GstCaps`, `GstMessage`, `GstClock`, `GstBuffer`, `GstBufferList`, `GstMiniObject`).
- Depends on RTSP/SDP types (`GstRTSPMessage`, `GstRTSPTransport`, `GstRTSPUrl`, `GstSDPMessage`, `GstSDPInfo`), GLib/GIO threading/networking/TLS (`GMainContext`, `GSource`, `GSocket`, `GTls*`, `GError`).
- Binding semantics rely on metadata attributes like `owned`, `pass_as="out"`, `array`, `null_term_array`, and callback lifetime annotations.

### Integration role
- This is binding contract data, not runtime logic; generator correctness here determines managed API shape, memory ownership behavior, callback lifetime safety, and feature exposure by GStreamer version.
- It links high-level managed RTSP/WebRTC API surfaces to underlying C ABI names (`cname`) and signal/vfunc entry points.

### Risks
- Many `<warning>missing glib:type-name</warning>` entries indicate incomplete type metadata; common risk areas are:
- incorrect marshalling for pointer-heavy structs/boxed types;
- ownership/refcount mistakes on returned objects and out params;
- fragile delegate signatures for callbacks/signals with `gpointer` payloads.
- API churn/deprecation risk:
- deprecated methods still present (`GetSelectedPair`, old timeout methods) can leak into managed surface unless filtered by version/deprecation policy.
- Typos preserved from C API surface (e.g., `IsStopOnDisonnect`) may propagate awkward managed names and compatibility constraints.
- Large signal surface on `RTSPClient` increases event hookup and lifecycle complexity in generated wrappers.

### Study notes
- For maintainers of generated bindings, prioritize auditing:
- all `owned="true"` returns and `pass_as="out"` mappings;
- callback lifetime (`closure`, `destroy`, `scope`) correctness;
- version/deprecation filtering strategy.
- For consumers, treat this chunk as authoritative for:
- feature gating by GStreamer version;
- which RTSP/WebRTC operations are object methods vs signals vs virtual methods;
- auth/permissions constant keys required for policy checks.
