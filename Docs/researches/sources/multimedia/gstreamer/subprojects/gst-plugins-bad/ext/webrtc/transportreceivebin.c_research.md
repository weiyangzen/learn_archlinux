# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/transportreceivebin.c

Source group: `group-024354-94f0f0893610`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/fwd.h`
- **Purpose:** Central forward-declaration header to break include cycles across `webrtcbin` internals.
- **Important symbols/config:** Declares opaque types for `GstWebRTCBin`, `WebRTCSCTPTransport`, `TransportStream`, `TransportSendBin`, `TransportReceiveBin`, `WebRTCTransceiver`.
- **Dependencies:** Public GStreamer/WebRTC headers (`gst/gst.h`, `gst/webrtc/webrtc.h`).
- **Integration role:** Used by most internal headers to reference cross-module structs without exposing full definitions.
- **Risks/study notes:** Low risk; if type names drift from real definitions, compile errors surface quickly.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/gstwebrtc.c`
- **Purpose:** Plugin entrypoint; registers `webrtcbin` element with GStreamer.
- **Important symbols/config:** `plugin_init()`, `gst_element_register(..., "webrtcbin", GST_RANK_PRIMARY, GST_TYPE_WEBRTC_BIN)`, `GST_PLUGIN_DEFINE`.
- **Dependencies:** `gstwebrtcbin.h`, GStreamer plugin macros.
- **Integration role:** Required for runtime discovery/loading of the WebRTC plugin.
- **Risks/study notes:** Minimal logic; main failure mode is registration failure due to type/init issues elsewhere.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/gstwebrtcbin.h`
- **Purpose:** Core internal definition of `GstWebRTCBin`, its pads, private state, and async task interface.
- **Important symbols/config:** `GstWebRTCBinPad`, sink/src pad final types, `GstWebRTCBinPrivate` (transceivers/transports/data channel arrays, ICE maps, locks, helper thread state), `gst_webrtc_bin_enqueue_task`, stats getter.
- **Dependencies:** SDP/WebRTC APIs, `transportstream.h`, `webrtcsctptransport.h`, `fwd.h`.
- **Integration role:** Structural contract for nearly all ext/webrtc modules.
- **Risks/study notes:** Concurrency is critical (`pc_lock` then `dc_lock` ordering documented); many mutable pointers/lists imply lifetime hazards if lock discipline breaks.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/gstwebrtcstats.c`
- **Purpose:** Builds WebRTC stats report (`GstStructure`) from internal RTP/ICE/DTLS/SCTP state.
- **Important symbols/config:** `_set_base_stats`, `_get_stats_from_rtp_source_stats`, `_get_stats_from_ice_transport`, `_get_transport_stats_from_dtls_transport`, `_get_codec_stats_from_pad`, `gst_webrtc_bin_create_stats`.
- **Dependencies:** `gstwebrtcbin`, `transportstream`, `transportreceivebin`, SDP helpers, transceiver mapping, RTP session stats, ICE/DTLS objects.
- **Integration role:** Implements `get-stats` style observability aligned to W3C stats dictionaries where possible.
- **Risks/study notes:** Partial spec coverage (many TODOs/XXX); uses deprecated `GValueArray`; ID generation is ad-hoc; some defaults/assumptions (fixed ciphers, no encode/decode metrics) can diverge from future behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/gstwebrtcstats.h`
- **Purpose:** Internal declaration for stats creation API.
- **Important symbols/config:** `gst_webrtc_bin_create_stats(GstWebRTCBin*, GstPad*)`.
- **Dependencies:** GStreamer core/SDP/WebRTC types and `fwd.h`.
- **Integration role:** Exposes stats entrypoint to other webrtcbin internals.
- **Risks/study notes:** Very thin API; caller must ensure valid bin/pad lifecycle.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/meson.build`
- **Purpose:** Build manifest for WebRTC plugin sources/headers and install target.
- **Important symbols/config:** `webrtc_sources`, `webrtc_headers`, option gate `get_option('webrtc').require(libgstwebrtcnice_dep.found())`, `-DGST_USE_UNSTABLE_API`, dependency list.
- **Dependencies:** `gstbase`, `gstsdp`, `gstapp`, `gstwebrtc`, `gstsctp`, `gstrtp`, `gio`, `libgstwebrtcnice`.
- **Integration role:** Controls whether plugin is built and links required libs.
- **Risks/study notes:** Uses unstable API flag; build disabled if `libgstwebrtcnice` missing.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/transportreceivebin.c`
- **Purpose:** Receive-side transport bin wiring ICE source -> RTP caps/queue -> DTLS-SRTP decryptor; exports RTP/RTCP/data outputs.
- **Important symbols/config:** `ReceiveState` gating via `transport_receive_bin_set_receive_state`, pad blocking probes, queue configured leaky while blocked, ICE state notify handler, state-change overrides.
- **Dependencies:** `TransportStream`, DTLS transport internals, utility pad-block helpers, `webrtc-priv`.
- **Integration role:** Ensures inbound media/data are held until ICE connected and downstream is safe.
- **Risks/study notes:** Commented race around early nicesrc startup/not-linked risk; typo-like pad template naming (`rtp_src` declared as sink template) is worth re-checking; blocking logic must stay aligned with ICE state transitions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/transportreceivebin.h`
- **Purpose:** Type/interface definition for receive bin.
- **Important symbols/config:** `TransportReceiveBin` fields (`stream`, ghost pads, pad blocks, mutex, `receive_state`, queue), `transport_receive_bin_set_receive_state`.
- **Dependencies:** `transportstream.h`, GStreamer core.
- **Integration role:** Shared contract for stream setup and receive-state control from other modules.
- **Risks/study notes:** Exposes internal fields; misuse outside expected lock/state patterns can cause race or probe leaks.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/transportsendbin.c`
- **Purpose:** Send-side transport bin wiring RTP/RTCP/data inputs -> DTLS-SRTP encryptor -> ICE sink, with startup gating.
- **Important symbols/config:** Pad-blocking on encoder sink peers, `has_clientness` + ICE-connected checks before starting encoder, `on-key-set` unblocks flow, custom latency query/event behavior.
- **Dependencies:** `TransportStream`, DTLS/ICE internals, utility helpers.
- **Integration role:** Protects send path from premature data flow and coordinates DTLS startup semantics.
- **Risks/study notes:** Concurrency-sensitive (`TSB_LOCK`); ignores upstream latency events intentionally (can surprise pipeline tuning); state transitions and manual lock-state handling are fragile if modified.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/transportsendbin.h`
- **Purpose:** Type/interface definition for send bin.
- **Important symbols/config:** `TransportSendBin` fields (`lock`, `active`, `stream`, `dtlssrtpenc`, `nicesink`, `has_clientness`, RTP/RTCP pad blocks).
- **Dependencies:** `transportstream.h`, `utils.h`.
- **Integration role:** Carries runtime state used by send bin state machine.
- **Risks/study notes:** Public struct fields imply tight coupling; lock must guard block lifecycle.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/transportstream.c`
- **Purpose:** Per-session transport orchestrator: DTLS transport, ICE stream binding, send/receive bins, PT/SSRC maps.
- **Important symbols/config:** `transport_stream_constructed`, `transport_stream_get_caps_for_pt`, `transport_stream_get_pt/get_all_pt`, SSRC map add/find/filter, `dtls-client` property binding.
- **Dependencies:** `transportsendbin`, `transportreceivebin`, `gstwebrtcbin`, ICE/DTLS private APIs.
- **Integration role:** Core bridge between signaling/session metadata and media transport elements.
- **Risks/study notes:** Map consistency is central to stats/routing; duplicates not prevented for SSRC map (`XXX: duplicates?`); lifecycle relies on parent webrtcbin ownership conventions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/transportstream.h`
- **Purpose:** Declares `TransportStream` data model and helper APIs.
- **Important symbols/config:** `PtMapItem`, `SsrcMapItem` (`mid`, `rid`, jitterbuffer weak ref), stream fields for RTX/FEC/red elements and header extensions.
- **Dependencies:** `fwd.h`, RTP, WebRTC transceiver headers.
- **Integration role:** Shared schema for transport/routing/state across send/receive/stats/transceiver code.
- **Risks/study notes:** Rich mutable struct with many cross-module writes; easy to break invariants without clear ownership boundaries.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/utils.c`
- **Purpose:** Shared utility layer for pad templates, SDP selection/parsing helpers, enum conversion, pad-block lifecycle, caps munging.
- **Important symbols/config:** `_find_pad_template`, `_get_latest_*_sdp`, `_create_pad_block/_free_pad_block`, `_remove_optional_offer_fields`, `_rtp_caps_from_media`, `_get_msid_from_media`.
- **Dependencies:** `gstwebrtcbin.h`, GLib/GStreamer SDP/caps APIs.
- **Integration role:** Removes duplication across transport, SDP, and data-channel paths.
- **Risks/study notes:** Helper behavior encodes protocol assumptions (e.g., OPUS field stripping); misuse of ownership in pad-block helpers can leak or double-unref.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/utils.h`
- **Purpose:** Internal utility declarations/macros.
- **Important symbols/config:** pad-block struct and APIs, SDP helpers, ICE stream helpers, enum/string macros.
- **Dependencies:** GStreamer/WebRTC + `fwd.h`.
- **Integration role:** Common internal contract; widely included.
- **Risks/study notes:** Internal-only functions are broadly visible inside plugin; maintain clear ownership/locking expectations in callers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/webrtcdatachannel.c`
- **Purpose:** Concrete `GstWebRTCDataChannel` implementation over SCTP appsrc/appsink pipeline and DCEP control protocol.
- **Important symbols/config:** PPID enums, open/ack packet construction, `_parse_control_packet`, send string/data methods with partial reliability mapping, close procedure, buffered-amount tracking, `WebRTCErrorIgnoreBin` for intercepting element errors.
- **Dependencies:** `gstapp`, `gst/base` byte reader/writer, SCTP metas, `gstwebrtcbin` task queue, `webrtcsctptransport`.
- **Integration role:** Handles negotiated/in-band data channel setup, message IO, error propagation, and lifecycle events to application API.
- **Risks/study notes:** Heavy async/task interplay and lifetime management (`outstanding_channels` safeguard); buffered amount correctness and close sequencing are subtle; unsupported/unknown PPIDs force error/close.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/webrtcdatachannel.h`
- **Purpose:** Internal subclass declaration for data channels and helper APIs.
- **Important symbols/config:** `WebRTCDataChannel` fields (SCTP transport refs, src/sink bins, weak webrtcbin link, error/close state), `webrtc_data_channel_start_negotiation`, link/set-webrtc helpers.
- **Dependencies:** public WebRTC datachannel/dtls types + private webrtc headers + SCTP transport header.
- **Integration role:** Provides internals required by webrtcbin to create/manage channels.
- **Risks/study notes:** Direct field exposure across module boundary increases coupling and lifetime sensitivity.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/webrtcsctptransport.c`
- **Purpose:** Subclass wrapper around `GstWebRTCSCTPTransport` integrating `sctpenc/sctpdec` elements and forwarding stream-reset/state updates.
- **Important symbols/config:** `stream-reset` signal, `_on_sctp_dec_pad_removed`, `_on_sctp_association_established`, `webrtc_sctp_transport_set_priority` (pushes custom sticky event for TOS/QoS).
- **Dependencies:** SCTP elements, `gstwebrtcbin` task queue, WebRTC SCTP/DTLS types.
- **Integration role:** Provides SCTP transport state/event plumbing consumed by data channel logic.
- **Risks/study notes:** Assumes pad naming pattern `src_%u`; depends on asynchronous task dispatch to avoid direct cross-thread callbacks.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/webrtcsctptransport.h`
- **Purpose:** Header for SCTP transport subclass state and API.
- **Important symbols/config:** `WebRTCSCTPTransport` fields (`transport`, `state`, message size/channel limits, `association_established`, `sctpenc/dec`, `webrtcbin`), constructor and priority API.
- **Dependencies:** WebRTC SCTP transport base types, private webrtc internals, `fwd.h`.
- **Integration role:** Shared state container between SCTP transport and data channel modules.
- **Risks/study notes:** Several fields mirror externally observable properties; stale updates can desync if not consistently notified.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/webrtcsdp.c`
- **Purpose:** SDP validation and transformation utilities for signaling, directionality, DTLS setup, ICE credentials, bundle parsing, datachannel SDP parsing.
- **Important symbols/config:** `validate_sdp`, `_check_valid_state_for_sdp_change`, `_validate_ice_attr`, direction/setup intersect/final functions, fingerprint generation, credential generation, SCTP port/max-message-size extraction.
- **Dependencies:** GStreamer SDP/WebRTC enums and utility helpers.
- **Integration role:** Enforces protocol/state correctness before applying local/remote descriptions.
- **Risks/study notes:** Critical security/protocol gate; nuanced RFC/JSEP assumptions embedded; some behaviors are tolerant/fallback-heavy and should be audited against current specs/interoperability targets.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/webrtcsdp.h`
- **Purpose:** Public-to-plugin internal declarations for SDP helpers.
- **Important symbols/config:** `SDPSource` enum, validate and parse helpers, direction/setup APIs, ICE/SCTP/bundle utility declarations.
- **Dependencies:** GStreamer WebRTC types and `fwd.h`.
- **Integration role:** Contract consumed by webrtcbin/transceiver/datachannel negotiation paths.
- **Risks/study notes:** Broad helper surface; changes can ripple into many call sites.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/webrtctransceiver.c`
- **Purpose:** Internal subclass of `GstWebRTCRTPTransceiver` adding transport binding and FEC/NACK config state.
- **Important symbols/config:** `webrtc_transceiver_set_transport`, `webrtc_transceiver_get_dtls_transport`, properties `fec-type`, `fec-percentage`, `do-nack`, cleanup of RTX/FEC state and cached caps.
- **Dependencies:** `gstwebrtcbin`, `transportstream`, utility macros, private webrtc APIs.
- **Integration role:** Links transceiver sender/receiver transport pointers to selected `TransportStream` and stores per-transceiver tuning.
- **Risks/study notes:** Property/state coherence with SDP and pipeline configuration is critical; cached caps and pending MID imply renegotiation edge cases.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtc/webrtctransceiver.h`
- **Purpose:** Header for extended transceiver structure and APIs.
- **Important symbols/config:** `WebRTCTransceiver` fields (stream, RTX map, TOS event, FEC/NACK settings, cached caps, MID lock state, fec/red elements), constructor and transport getter/setter.
- **Dependencies:** RTP transceiver API, private webrtc internals, `transportstream.h`.
- **Integration role:** Shared schema for negotiation and media pipeline configuration in webrtcbin.
- **Risks/study notes:** Large mutable struct with many optional members; requires disciplined ownership and teardown paths to avoid leaks or stale pointers.

