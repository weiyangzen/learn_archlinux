# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtcsessiondescription.c

Source group: `group-024423-85ce879f438a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/datachannel.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/datachannel.c)
- **Purpose:** Abstract `GstWebRTCDataChannel` base implementation: properties, signals, state transitions, and API wrappers around class virtuals (`send_data`, `send_string`, `close`).
- **Important symbols/config:** `G_DEFINE_ABSTRACT_TYPE_WITH_CODE`; properties like `label`, `ordered`, `ready-state`, `buffered-amount`; action signals (`close`, deprecated `send-data`/`send-string`); event signals (`on-open`, `on-close`, `on-error`, message signals).
- **Dependencies:** GLib/GObject threading (`GMutex`), GStreamer debug/logging, private struct/macros from `webrtc-priv.h`.
- **Integration role:** Subclasses call `gst_webrtc_data_channel_on_*()` to publish transport-layer events; public callers use `*_send_*_full()` / `close()` to dispatch into subclass implementations.
- **Risks/study notes:** Threading is manual (`GST_WEBRTC_DATA_CHANNEL_LOCK`); `ready_state` transitions are guarded but async callers may still race around notifications; deprecated signal paths remain for ABI compatibility.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/datachannel.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/datachannel.h)
- **Purpose:** Public header for `GstWebRTCDataChannel` API surface.
- **Important symbols/config:** Type macros, `send_data_full`, `send_string_full`, `close`, deprecated legacy send APIs, autoptr cleanup.
- **Dependencies:** `gst/gst.h`, `webrtc_fwd.h`.
- **Integration role:** Stable entry points used by clients/plugins without exposing internals.
- **Risks/study notes:** Real behavior depends on subclass vfuncs from private class definition; header alone does not guarantee send semantics.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/dtlstransport.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/dtlstransport.c)
- **Purpose:** Concrete `GstWebRTCDTLSTransport` object lifecycle and property bridge to DTLS-SRTP elements.
- **Important symbols/config:** `gst_webrtc_dtls_transport_set_transport`; properties `session-id`, `transport`, `state`, `client`, `certificate`, `remote-certificate`; constructed hook creates `dtlssrtpenc/dec`.
- **Dependencies:** GStreamer elements `dtlssrtpenc`/`dtlssrtpdec`, ICE transport object, GLib random IDs, notify signal on `"connection-state"`.
- **Integration role:** Couples ICE transport with DTLS stack and exposes DTLS state/certs into WebRTC object model.
- **Risks/study notes:** `connection-id` collision comment indicates process-local risk; `on_connection_state_changed` maps raw integer states (implicit contract with element); thread safety is partial (some writes not locked).

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/dtlstransport.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/dtlstransport.h)
- **Purpose:** Public type declaration for DTLS transport object.
- **Important symbols/config:** Type macros and autoptr cleanup; no broad method API here.
- **Dependencies:** `icetransport.h` and forward types.
- **Integration role:** Consumers mainly inspect properties or receive object references from sender/receiver.
- **Risks/study notes:** Most mutable control path is private/internal, not via this header.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/ice.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/ice.c)
- **Purpose:** Abstract ICE facade implementing public API wrappers, boxed types, and base properties/signals.
- **Important symbols/config:** Class vfunc dispatchers (`add_stream`, `add_candidate`, credentials, TURN/STUN/proxy, close, etc.); boxed types for `GstWebRTCICECandidateStats`, `Candidate`, `CandidatePair`; `min-rtp-port`/`max-rtp-port` properties; action signal `add-local-ip-address`.
- **Dependencies:** `icestream.h`, GLib boxed-type APIs, `GstPromise`.
- **Integration role:** Defines ICE backend contract; concrete backend must fill vfunc table and ownership semantics.
- **Risks/study notes:** Extensive `g_assert` on missing vfuncs means backend misconfiguration is fatal; port-range validation only warns (doesn’t reject bad values); deprecated selected-pair API retained.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/ice.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/ice.h)
- **Purpose:** Public ICE base class/type contracts and candidate data structures.
- **Important symbols/config:** `_GstWebRTCICE` protected state; `GstWebRTCICECandidateStats` with ABI compatibility union; helper macros exposing fields; `GstWebRTCICEClass` vfunc matrix; candidate/candidate-pair APIs.
- **Dependencies:** forward declarations and `GstPromise`.
- **Integration role:** Central ABI for ICE backend implementations and apps consuming candidate stats.
- **Risks/study notes:** ABI union pattern is compatibility-critical; callers must free deep-copied structs via provided helpers to avoid leaks.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/icestream.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/icestream.c)
- **Purpose:** Abstract `GstWebRTCICEStream` base with stream-id property and vfunc wrappers.
- **Important symbols/config:** `stream-id` construct-only property; wrapper APIs `find_transport` and `gather_candidates`.
- **Dependencies:** `webrtc-priv.h` for debug category.
- **Integration role:** Per-media-stream ICE abstraction below `GstWebRTCICE`.
- **Risks/study notes:** Like ICE class, missing subclass vfuncs assert at runtime.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/icestream.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/icestream.h)
- **Purpose:** Public ICE stream type and minimal API.
- **Important symbols/config:** Struct with `stream_id`; class vfuncs `find_transport`, `gather_candidates`.
- **Dependencies:** Includes `ice.h`.
- **Integration role:** Bridge object between global ICE manager and per-component ICE transports.
- **Risks/study notes:** Public struct fields expose some internals; ABI changes must preserve layout.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/icetransport.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/icetransport.c)
- **Purpose:** Abstract ICE transport state/signal carrier (connection, gathering, candidate updates).
- **Important symbols/config:** State mutation helpers (`*_state_change`), candidate-related signals, property getters (`component`, `state`, `gathering-state`), selected pair getter vfunc wrapper.
- **Dependencies:** `webrtc-enumtypes.h`, private header, GObject signaling.
- **Integration role:** Per-component transport object surfaced to DTLS and higher APIs.
- **Risks/study notes:** Signal definition for `on-new-candidate` appears to declare one string param while emit helper passes extra args (`stream_id`, `component`, `attr`) in this snippet; verify against full tree/marshaller behavior.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/icetransport.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/icetransport.h)
- **Purpose:** Public ICE transport class/struct and helper API.
- **Important symbols/config:** Protected fields `role`, `component`, `state`, `gathering_state`, `src/sink`; vfunc `get_selected_candidate_pair`.
- **Dependencies:** forward WebRTC declarations.
- **Integration role:** Shared API/ABI for concrete ICE transport implementations.
- **Risks/study notes:** `src/sink` are subclass-populated and not encapsulated; misuse can create graph-lifecycle issues.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/meson.build)
- **Purpose:** Build graph for `gstwebrtc` library, headers, enum generation, pkg-config, GIR.
- **Important symbols/config:** `webrtc_sources/headers`; `gnome.mkenums_simple` for `webrtc-enumtypes`; compile defs include `-DGST_USE_UNSTABLE_API` and `-DBUILDING_GST_WEBRTC`; pkg name `gstreamer-webrtc-1.0`; `subdir('nice')`.
- **Dependencies:** `gstbase_dep`, `gstsdp_dep`; optional GIR tooling.
- **Integration role:** Assembles installable library and exported dependency override for Meson subprojects.
- **Risks/study notes:** API marked unstable by design; enum/header list drift can break generated enumtypes or introspection.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtcsessiondescription.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtcsessiondescription.c)
- **Purpose:** Utility boxed type for SDP session descriptions.
- **Important symbols/config:** `gst_webrtc_sdp_type_to_string`; deep copy/free/new of `GstWebRTCSessionDescription`; boxed type registration with debug category init.
- **Dependencies:** `gst/sdp` copy/free helpers.
- **Integration role:** Safe container for offer/answer/pranswer/rollback payloads crossing API boundaries.
- **Risks/study notes:** Ownership of `GstSDPMessage*` is transfer-full in constructor; misuse can double-free or leak.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtcsessiondescription.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtcsessiondescription.h)
- **Purpose:** Public declaration of session description struct and helper APIs.
- **Important symbols/config:** Struct fields `type` + `GstSDPMessage* sdp`; boxed type/getters; autoptr cleanup.
- **Dependencies:** `gst/sdp/sdp.h`, `webrtc_fwd.h`.
- **Integration role:** Exposes canonical SDP object used by peerconnection APIs.
- **Risks/study notes:** Struct is public; ABI-sensitive and mutable by users.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtpreceiver.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtpreceiver.c)
- **Purpose:** Minimal concrete RTP receiver object with readable DTLS transport property.
- **Important symbols/config:** `transport` property getter under object lock; finalize unrefs transport; `gst_webrtc_rtp_receiver_new()`.
- **Dependencies:** private struct fields from `webrtc-priv.h`, DTLS transport type.
- **Integration role:** Receiver half of transceiver pairing.
- **Risks/study notes:** Setter is intentionally empty (no writable props here); transport assignment must happen internally.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtpreceiver.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtpreceiver.h)
- **Purpose:** Public RTP receiver type declaration.
- **Important symbols/config:** Type macros, autoptr cleanup.
- **Dependencies:** includes DTLS transport header.
- **Integration role:** Read-only object exposure in transceiver/public APIs.
- **Risks/study notes:** No public mutators; behavior depends on internal ownership wiring.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtpsender.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtpsender.c)
- **Purpose:** Concrete RTP sender object with priority control and DTLS transport exposure.
- **Important symbols/config:** `gst_webrtc_rtp_sender_set_priority()` updates DSCP-related logical priority and emits notify; properties `priority`, `transport`.
- **Dependencies:** private struct, RTP transceiver linkage include, DTLS transport type.
- **Integration role:** Sender half of transceiver; priority feeds networking QoS decisions in backend layers.
- **Risks/study notes:** Priority mutation is local state only here; actual packet marking depends on downstream implementation.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtpsender.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtpsender.h)
- **Purpose:** Public RTP sender type + priority setter API.
- **Important symbols/config:** `gst_webrtc_rtp_sender_set_priority`.
- **Dependencies:** DTLS transport and forward declarations.
- **Integration role:** Small, focused API for runtime sender QoS hinting.
- **Risks/study notes:** No direct transport setter in public API; internal orchestration required.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtptransceiver.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtptransceiver.c)
- **Purpose:** Abstract transceiver base managing sender/receiver pair, direction, MID, mline index, codec preferences.
- **Important symbols/config:** Construct-only `sender`/`receiver`/`mlineindex`; runtime `direction`; read-only `mid`, `current-direction`, `kind`; boxed `codec-preferences` (`GstCaps`).
- **Dependencies:** private struct definitions, `GstCaps` APIs.
- **Integration role:** Core API object representing negotiated media section and track directionality.
- **Risks/study notes:** Manual parent wiring/unwiring in `constructed`/`dispose` is sensitive; lock coverage varies by field (`direction` and codec prefs locked, others not).

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtptransceiver.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/rtptransceiver.h)
- **Purpose:** Public transceiver type declaration.
- **Important symbols/config:** Type macros and autoptr cleanup only.
- **Dependencies:** `webrtc_fwd.h`.
- **Integration role:** Public handle while internals remain in private header.
- **Risks/study notes:** API methods are property-driven; consumers need GObject property conventions.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/sctptransport.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/sctptransport.c)
- **Purpose:** Abstract SCTP transport base type with read-only property schema.
- **Important symbols/config:** Properties `transport` (DTLS), `state`, `max-message-size`, `max-channels`; `get_property` intentionally `g_assert_not_reached()` (subclass must implement).
- **Dependencies:** private header and enum types.
- **Integration role:** Contract for plugin/backend SCTP implementations used by data channels.
- **Risks/study notes:** Instantiating without subclass property handler will abort; base class is intentionally incomplete.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/sctptransport.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/sctptransport.h)
- **Purpose:** Public SCTP transport type declaration.
- **Important symbols/config:** Type macros and autoptr cleanup.
- **Dependencies:** `webrtc_fwd.h`.
- **Integration role:** Public-facing handle for SCTP-related state.
- **Risks/study notes:** No direct API methods; property + subclass behavior only.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/webrtc-priv.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/webrtc-priv.h)
- **Purpose:** Internal/private struct definitions and internal helper prototypes for WebRTC object implementations.
- **Important symbols/config:** Concrete struct layouts for transceiver/sender/receiver/dtls/datachannel/sctp; datachannel lock macros; internal constructors and event emit helpers.
- **Dependencies:** Public forward/enums plus sender/receiver headers.
- **Integration role:** Shared private ABI across `.c` files in this library; enables direct field access without public exposure.
- **Risks/study notes:** Any layout change impacts all internal compilation units and potentially ABI if accidentally exposed; thread-safety contracts (e.g., datachannel mutex) are enforced by convention.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/webrtc.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/webrtc.c)
- **Purpose:** Defines `gst_webrtc_error_quark()`.
- **Important symbols/config:** Static-string quark `"gst-webrtc-error-quark"`.
- **Dependencies:** `webrtc_fwd.h` only.
- **Integration role:** Central error domain key used by `GError` in this module family.
- **Risks/study notes:** Minimal, stable utility; correctness depends on consistent enum/error usage elsewhere.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/webrtc.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/webrtc.h)
- **Purpose:** Umbrella include for full GstWebRTC public API.
- **Important symbols/config:** Re-exports forward enums/types and all major transport/session/datachannel headers.
- **Dependencies:** Entire local WebRTC header set.
- **Integration role:** Single include path for downstream users.
- **Risks/study notes:** Header-order coupling can surface if individual headers gain stricter prerequisites.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/webrtc_fwd.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/webrtc_fwd.h)
- **Purpose:** Core forward declarations, enums, export/deprecation macros, and error domain declarations for GstWebRTC.
- **Important symbols/config:** `GST_WEBRTC_API`, deprecation macros, unstable API warning gate (`GST_USE_UNSTABLE_API`), all major WebRTC enums (`ICE`, `DTLS`, `SDP`, `transceiver direction`, `error`, etc.), typedefs for opaque structs.
- **Dependencies:** only `gst/gst.h`.
- **Integration role:** Foundational ABI contract consumed by nearly every public/private header in this module.
- **Risks/study notes:** Enum value stability is ABI-critical; compile-time unstable API warnings are intentional and part of support expectations.

