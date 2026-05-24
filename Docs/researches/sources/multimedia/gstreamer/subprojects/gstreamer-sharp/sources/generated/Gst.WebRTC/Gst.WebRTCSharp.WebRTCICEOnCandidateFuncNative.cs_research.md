# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/Gst.WebRTCSharp.WebRTCICEOnCandidateFuncNative.cs

Source group: `group-025201-ce668c36e829`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/AddLocalIpAddressHandler.cs`
- Purpose: Generated signal delegate/event-args wrapper for ICE `"add-local-ip-address"`.
- Key symbols/config: `AddLocalIpAddressHandler`, `AddLocalIpAddressArgs.Address` from `Args[0]`.
- Dependencies: `GLib.SignalArgs`.
- Integration role: Used by `WebRTCICE` event surface to expose native signal payload to C#.
- Risks: Assumes `Args[0]` is always string; type mismatch would fail at runtime.
- Study notes: Signal arg classes are thin typed views over positional GLib args.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/Constants.cs`
- Purpose: Placeholder partial `Constants` type for generated bindings.
- Key symbols/config: Empty `partial class Constants`.
- Dependencies: none used yet.
- Integration role: Extension point for constants split across generated/manual parts.
- Risks: None in current state; consumers may expect members that are generated elsewhere.
- Study notes: Common generator pattern to keep API stable even with no constants.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/Global.cs`
- Purpose: Global P/Invoke helpers for module-level gstwebrtc functions.
- Key symbols/config: `WebrtcErrorQuark()`, `WebrtcSdpTypeToString(WebRTCSDPType)`, DllImport `gstwebrtc-1.0-0.dll`.
- Dependencies: `GLib.Marshaller`, native `gstwebrtc` shared library.
- Integration role: Converts native global functions into managed utility calls.
- Risks: DLL name/version coupling; missing native library breaks at load time.
- Study notes: `quark` is GLib error-domain ID; SDP type string conversion is native-backed.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/Gst.WebRTCSharp.WebRTCICEOnCandidateFuncNative.cs`
- Purpose: Marshal bridge between managed ICE-candidate callback and native function-pointer ABI.
- Key symbols/config: `WebRTCICEOnCandidateFuncNative`, `WebRTCICEOnCandidateFuncInvoker`, `WebRTCICEOnCandidateFuncWrapper`, GCHandle persistence.
- Dependencies: `System.Runtime.InteropServices`, `GLib.DestroyNotify`, `GLib.Object`.
- Integration role: Enables passing callbacks both directions (`managed -> native` and `native -> managed`) in `WebRTCICE`.
- Risks: Lifetime bugs (GCHandle/release), callback ownership ambiguity, double-free if notify misuse.
- Study notes: Wrapper+invoker split is core interop pattern in these bindings.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/OnErrorEventHandler.cs`
- Purpose: Event args/delegate for `"on-error"` event style signal.
- Key symbols/config: `OnErrorEventHandler`, `OnErrorEventArgs.Error` (`IntPtr`).
- Dependencies: `GLib.SignalArgs`.
- Integration role: Typed hook for error signal payload transport.
- Risks: Error exposed as raw pointer; requires higher layer to interpret/own `GError`.
- Study notes: Event/handler duplicate files indicate generator emits multiple naming variants.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/OnErrorHandler.cs`
- Purpose: Alternate delegate/args for `"on-error"` signal.
- Key symbols/config: `OnErrorHandler`, `OnErrorArgs.Error`.
- Dependencies: `GLib.SignalArgs`.
- Integration role: Used directly by `WebRTCDataChannel.OnError`.
- Risks: Same raw-pointer caveat as above.
- Study notes: Compare with `OnErrorEventHandler` to avoid wiring wrong delegate type.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/OnMessageDataEventHandler.cs`
- Purpose: Event-args wrapper for binary data message signal.
- Key symbols/config: `OnMessageDataEventArgs.Data` (`GLib.Bytes`).
- Dependencies: `GLib.Bytes`, `GLib.SignalArgs`.
- Integration role: Supports data-channel binary message events.
- Risks: `GLib.Bytes` lifetime/ownership needs care when retaining payload.
- Study notes: Payload is boxed positional signal arg (`Args[0]`).

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/OnMessageDataHandler.cs`
- Purpose: Delegate variant for `"on-message-data"`.
- Key symbols/config: `OnMessageDataHandler`, `OnMessageDataArgs.Data`.
- Dependencies: `GLib.SignalArgs`, `GLib.Bytes`.
- Integration role: Bound in `WebRTCDataChannel.OnMessageData`.
- Risks: Same byte-buffer lifetime risks.
- Study notes: Distinguish `...Handler` vs `...EventHandler` by consuming API signature.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/OnMessageStringEventHandler.cs`
- Purpose: Event args/delegate for text message signal.
- Key symbols/config: `OnMessageStringEventArgs.Data` (string).
- Dependencies: `GLib.SignalArgs`.
- Integration role: String-path complement to binary data channel messaging.
- Risks: UTF-8 conversion correctness depends on upstream marshalling.
- Study notes: Signal arg indexing is fixed (`Args[0]`).

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/OnMessageStringHandler.cs`
- Purpose: Delegate variant for `"on-message-string"`.
- Key symbols/config: `OnMessageStringHandler`, `OnMessageStringArgs.Data`.
- Dependencies: `GLib.SignalArgs`.
- Integration role: Used by `WebRTCDataChannel.OnMessageString`.
- Risks: None beyond usual runtime cast issues.
- Study notes: Mirrors `SendString`/`SendStringFull` method path.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/OnNewCandidateHandler.cs`
- Purpose: Signal delegate/args for ICE transport new candidate event.
- Key symbols/config: `OnNewCandidateArgs.Object` (string candidate attribute).
- Dependencies: `GLib.SignalArgs`.
- Integration role: Hooked by `WebRTCICETransport.OnNewCandidate`.
- Risks: Property name `Object` is semantically vague and easy to misuse.
- Study notes: Generated naming may not reflect domain meaning cleanly.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/SendDataEventHandler.cs`
- Purpose: Signal delegate/args for outbound binary send event.
- Key symbols/config: `SendDataEventArgs.Data` (`GLib.Bytes`).
- Dependencies: `GLib.SignalArgs`, `GLib.Bytes`.
- Integration role: Bound in `WebRTCDataChannel.SendDataEvent`.
- Risks: Deprecated send APIs nearby may cause mixed usage.
- Study notes: This is event side; actual sending also exposed as method APIs.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/SendStringEventHandler.cs`
- Purpose: Signal delegate/args for outbound text send event.
- Key symbols/config: `SendStringEventArgs.Data`.
- Dependencies: `GLib.SignalArgs`.
- Integration role: Bound in `WebRTCDataChannel.SendStringEvent`.
- Risks: String encoding assumptions at native boundary.
- Study notes: Pairs with `SendString`/`SendStringFull` methods.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCBundlePolicy.cs`
- Purpose: Managed enum for bundle policy.
- Key symbols/config: `WebRTCBundlePolicy` values; `gst_webrtc_bundle_policy_get_type()`.
- Dependencies: GLib `GType` system and gstwebrtc native type registration.
- Integration role: Used in property/config APIs elsewhere in WebRTC stack.
- Risks: Enum drift if native adds new values not regenerated.
- Study notes: `GType` wrapper class is required for GLib enum reflection.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCDTLSRole.cs`
- Purpose: DTLS role enum binding.
- Key symbols/config: `Client`, `Server`, `Unknown`; `gst_webrtc_dtls_role_get_type`.
- Dependencies: GLib enum/GType machinery.
- Integration role: State/config reporting on DTLS transport.
- Risks: Unknown fallback handling in callers.
- Study notes: Keep mapping synced with native ABI.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCDTLSSetup.cs`
- Purpose: DTLS setup mode enum.
- Key symbols/config: `Actpass`, `Active`, `Passive`, `None`.
- Dependencies: native get_type function.
- Integration role: SDP/transport negotiation representation.
- Risks: `None` may represent unset and be misinterpreted as valid final mode.
- Study notes: Align with SDP setup attribute semantics.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCDTLSTransport.cs`
- Purpose: Wrapper object for DTLS transport state and properties.
- Key symbols/config: Properties `certificate`, `client`, `remote-certificate`, `session-id`, `state`, `transport`; `GType`.
- Dependencies: `Gst.Object`, `WebRTCICETransport`, GLib property APIs.
- Integration role: Connects RTP/data transports with ICE-level transport and DTLS state.
- Risks: Certificate represented as string may hide binary/format expectations.
- Study notes: Read-only vs settable properties expose what can be mutated from managed side.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCDTLSTransportState.cs`
- Purpose: DTLS transport lifecycle enum.
- Key symbols/config: `New`, `Closed`, `Failed`, `Connecting`, `Connected`.
- Dependencies: GType registration function.
- Integration role: Consumed by `WebRTCDTLSTransport.State`.
- Risks: State machine assumptions in app logic.
- Study notes: Use for state-driven retries/error handling.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCDataChannel.cs`
- Purpose: Full managed binding for WebRTC data channel object (properties, signals, methods, virtual overrides).
- Key symbols/config: Properties (`BufferedAmount`, `ReadyState`, etc.), signals (`on-error`, `on-open`, `on-message-*`, `send-*`), methods (`Close`, `SendDataFull`, `SendStringFull`), P/Invokes, override plumbing.
- Dependencies: `GLib.Object`, `GLib.Value`, `GLib.Bytes`, `gstwebrtc` C API.
- Integration role: Main application-facing API for SCTP data messaging over WebRTC.
- Risks: deprecated `SendData`/`SendString` still exposed; extensive marshalling/lifetime paths; callback exceptions routed to `ExceptionManager`.
- Study notes: Prefer `*Full` APIs for explicit error handling (`GException`) and bool success.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCDataChannelState.cs`
- Purpose: Data-channel ready-state enum.
- Key symbols/config: `Connecting`, `Open`, `Closing`, `Closed` (starts at 1).
- Dependencies: GType lookup.
- Integration role: Used by `WebRTCDataChannel.ReadyState`.
- Risks: Non-zero start can break assumptions in custom serialization.
- Study notes: Match W3C-like state semantics but with native numbering.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCError.cs`
- Purpose: Enumerates WebRTC-specific error categories.
- Key symbols/config: values like `DataChannelFailure`, `SdpSyntaxError`, `InvalidState`, etc.
- Dependencies: native `gst_webrtc_error_get_type`.
- Integration role: Supports domain classification of `GError` via quark/type.
- Risks: App may treat enum as exhaustive while native can evolve.
- Study notes: Pair with `Global.WebrtcErrorQuark()` for domain checks.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCFECType.cs`
- Purpose: FEC type enum binding.
- Key symbols/config: `None`, `UlpRed`.
- Dependencies: GType provider.
- Integration role: RTP/media config surface.
- Risks: Limited set may lag newer FEC modes.
- Study notes: Mostly consumed in codec/negotiation configuration.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICE.cs`
- Purpose: Core ICE agent wrapper with rich virtual-method override table plus direct API methods/properties.
- Key symbols/config: Properties (`MinRtpPort`, `MaxRtpPort`, `StunServer`, `TurnServer`, `HttpProxy`, `IsController`, `ForceRelay`), methods (`AddCandidate`, `AddStream`, `GatherCandidates`, `Set*Credentials`, `SetTos`, `Close`), callback hook `OnIceCandidate`, many class ABI fields.
- Dependencies: `Gst.Object`, `Gst.Promise`, `WebRTCICEStream`, `WebRTCICETransport`, custom callback wrapper namespace `Gst.WebRTCSharp`.
- Integration role: Central connectivity engine for candidate gathering, credential exchange, transport lookup, and network policy.
- Risks: Very high interop complexity (manual ABI offsets, function pointers, GCHandle ownership, marshal alloc/free paths); version/ABI mismatch is critical failure mode.
- Study notes: This file is the key study target for understanding generated virtual override mechanics in gstreamer-sharp.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICECandidate.cs`
- Purpose: Struct binding for single ICE candidate.
- Key symbols/config: fields `Candidate`, `Component`, `SdpMid`, `SdpMlineIndex`, pointer-backed `stats`.
- Dependencies: `WebRTCICECandidateStats`, marshalling (`PtrToStructure`).
- Integration role: Data model used in candidate-pair/stats paths.
- Risks: `Equals`/`GetHashCode` call `.Equals` on nullable strings; possible null-reference.
- Study notes: `_stats` is pointer-backed view, not deep-managed ownership.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICECandidatePair.cs`
- Purpose: Struct for selected/local-remote candidate pair.
- Key symbols/config: pointer fields `_local`, `_remote` exposed as value properties.
- Dependencies: `WebRTCICECandidate`.
- Integration role: Returned by transport selected-pair APIs.
- Risks: Lifetime tied to native memory snapshot semantics.
- Study notes: `New(IntPtr)` does shallow marshal; verify ownership when storing long term.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICECandidateProtocolType.cs`
- Purpose: ICE candidate protocol enum.
- Key symbols/config: `Tcp`, `Udp`.
- Dependencies: GType binding.
- Integration role: Candidate metadata typing.
- Risks: No support here for future protocols.
- Study notes: Usually read from stats/candidate attrs, not directly set.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICECandidateStats.cs`
- Purpose: Struct for candidate statistics/details.
- Key symbols/config: `Ipaddr`, `Port`, `Type`, `Proto`, `RelayProto`, `Prio`, `Url`.
- Dependencies: native struct marshalling.
- Integration role: Used in selected-pair/local/remote candidate inspection methods.
- Risks: `Equals`/`GetHashCode` null-string dereference risk.
- Study notes: Typed as strings for many fields; parsing/normalization left to caller.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICECandidateType.cs`
- Purpose: ICE candidate type enum.
- Key symbols/config: `Host`, `ServerReflexive`, `PeerReflexive`, `Relayed`.
- Dependencies: GType provider.
- Integration role: Candidate classification.
- Risks: None beyond enum drift.
- Study notes: Maps to standard ICE candidate taxonomy.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICEComponent.cs`
- Purpose: ICE component enum.
- Key symbols/config: `Rtp`, `Rtcp`.
- Dependencies: native get_type.
- Integration role: Used in stream/transport lookup and candidate APIs.
- Risks: RTCP mux scenarios may make `Rtcp` less used; app assumptions can stale.
- Study notes: Passed frequently as int across P/Invoke boundaries.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICEConnectionState.cs`
- Purpose: ICE connection-state enum.
- Key symbols/config: `New`..`Closed` including `Checking`, `Completed`, `Disconnected`.
- Dependencies: GType mapping.
- Integration role: Exposed on `WebRTCICE`/`WebRTCICETransport`.
- Risks: State transitions are async; polling logic can race.
- Study notes: Distinct from peer-connection state and DTLS state.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICEGatheringState.cs`
- Purpose: ICE gathering-state enum.
- Key symbols/config: `New`, `Gathering`, `Complete`.
- Dependencies: GType function.
- Integration role: Candidate gathering progress reporting.
- Risks: Callers may treat `Complete` as connection-ready (it is not).
- Study notes: Combine with connection-state and signaling state for full picture.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICEOnCandidateFunc.cs`
- Purpose: Managed delegate signature for ICE candidate callback.
- Key symbols/config: `(WebRTCICE ice, uint stream_id, string candidate)`.
- Dependencies: `WebRTCICE`.
- Integration role: Consumed by `WebRTCICE.OnIceCandidate` property and wrapper file.
- Risks: Callback thread/context not specified here; UI-thread assumptions unsafe.
- Study notes: This is the public managed-facing callback type.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICERole.cs`
- Purpose: ICE role enum.
- Key symbols/config: `Controlled`, `Controlling`.
- Dependencies: GType mapping.
- Integration role: Exposed on `WebRTCICETransport.Role`.
- Risks: Role confusion can break nomination/selection behavior.
- Study notes: Related but not identical to `IsController` boolean API in `WebRTCICE`.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICEStream.cs`
- Purpose: Wrapper for per-stream ICE object.
- Key symbols/config: property `stream-id`; methods `FindTransport`, `GatherCandidates`; class ABI for virtual hooks.
- Dependencies: `WebRTCICETransport`, `Gst.Object`.
- Integration role: Stream-scoped operations inside overall ICE agent.
- Risks: Direct field access via ABI offsets can break across native ABI changes.
- Study notes: Lightweight companion to `WebRTCICE` with narrower scope.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICETcpCandidateType.cs`
- Purpose: TCP candidate subtype enum.
- Key symbols/config: `Active`, `Passive`, `So`, `None`.
- Dependencies: GType function.
- Integration role: Candidate attribute interpretation for TCP ICE.
- Risks: `So` naming is opaque; caller may mis-handle without RFC context.
- Study notes: Rarely used unless TCP ICE paths enabled.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICETransport.cs`
- Purpose: Wrapper for ICE transport object including state, candidate events, and selected pair retrieval.
- Key symbols/config: Properties `Component/GatheringState/State`, raw fields `Role/Src/Sink`, signals `on-new-candidate`, `on-selected-candidate-pair-change`, methods `NewCandidate`, `SelectedPairChange`, state change methods.
- Dependencies: `Gst.Object`, `Gst.Element`, candidate structs/enums.
- Integration role: Per-component transport lifecycle and candidate-pair signaling bridge.
- Risks: Mixed property API + direct struct field offsets; signal payload naming (`Object`) weakly typed.
- Study notes: Useful junction between networking internals and pipeline elements (`Src`/`Sink`).

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCICETransportPolicy.cs`
- Purpose: ICE transport policy enum.
- Key symbols/config: `All`, `Relay`.
- Dependencies: GType provider.
- Integration role: Policy-level candidate filtering semantics.
- Risks: Policy may be configured elsewhere; this file only defines type.
- Study notes: `Relay` often paired with TURN/force-relay settings.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCKind.cs`
- Purpose: Media kind enum.
- Key symbols/config: `Unknown`, `Audio`, `Video`.
- Dependencies: GType mapping.
- Integration role: Used by transceivers/tracks metadata.
- Risks: `Unknown` handling required in generic code paths.
- Study notes: Base classification used across RTP APIs.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCPeerConnectionState.cs`
- Purpose: Peer connection state enum.
- Key symbols/config: `New`, `Connecting`, `Connected`, `Disconnected`, `Failed`, `Closed`.
- Dependencies: native type registration.
- Integration role: High-level session state reporting type.
- Risks: Different from ICE/DTLS/SCTP states; conflation causes logic bugs.
- Study notes: Use as top-level UX/state indicator, not low-level transport controller.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCPriorityType.cs`
- Purpose: RTP/data priority enum.
- Key symbols/config: `VeryLow=1` .. `High=4`.
- Dependencies: GType provider.
- Integration role: Used by `WebRTCRTPSender.Priority` and data channel property.
- Risks: Non-zero baseline can surprise when defaulting ints.
- Study notes: Numeric ordering matches relative priority scale.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCRTPReceiver.cs`
- Purpose: Wrapper for RTP receiver object.
- Key symbols/config: Property `Transport` (`WebRTCDTLSTransport`), `GType`.
- Dependencies: `Gst.Object`, DTLS transport class.
- Integration role: Read-side RTP endpoint in transceiver model.
- Risks: Minimal API here; may need other files for track/media details.
- Study notes: Mostly a typed handle around native receiver object.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCRTPSender.cs`
- Purpose: Wrapper for RTP sender object with priority control.
- Key symbols/config: Property `Priority` (setter calls `gst_webrtc_rtp_sender_set_priority`), `Transport`.
- Dependencies: `WebRTCPriorityType`, `WebRTCDTLSTransport`.
- Integration role: Send-side control point exposed through transceiver/sender APIs.
- Risks: Setter bypasses generic property set and uses direct native call; behavior differs from simple property semantics.
- Study notes: Priority mutation is explicit native method-backed.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCRTPTransceiver.cs`
- Purpose: Wrapper for RTP transceiver state/configuration.
- Key symbols/config: `CodecPreferences`, `CurrentDirection`, `Direction`, `Kind`, `Mid`, `Mlineindex`, `Receiver`, `Sender`.
- Dependencies: `Gst.Caps`, sender/receiver classes, direction/kind enums.
- Integration role: Central media-line abstraction linking send+receive and negotiated direction.
- Risks: `CodecPreferences` uses custom `GLib.Value(value, "GstCaps*")`; incorrect caps ownership/use can misbehave.
- Study notes: Key object for SDP m-line level control in managed API.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCRTPTransceiverDirection.cs`
- Purpose: Transceiver direction enum.
- Key symbols/config: `Inactive`, `Sendonly`, `Recvonly`, `Sendrecv`, plus `None`.
- Dependencies: GType mapping.
- Integration role: Used by transceiver `Direction`/`CurrentDirection`.
- Risks: `None` vs `Inactive` semantic distinction should be handled explicitly.
- Study notes: Maps to SDP direction attributes.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCSCTPTransport.cs`
- Purpose: Wrapper for SCTP transport properties.
- Key symbols/config: `MaxChannels`, `MaxMessageSize`, `State`, `Transport` (DTLS).
- Dependencies: `Gst.Object`, `WebRTCDTLSTransport`, SCTP state enum.
- Integration role: Underlies data channels (SCTP over DTLS).
- Risks: Read-only state/properties mean control happens elsewhere; assumptions about mutability can fail.
- Study notes: Inspect with data channel behavior for end-to-end SCTP diagnostics.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCSCTPTransportState.cs`
- Purpose: SCTP transport state enum.
- Key symbols/config: `New`, `Connecting`, `Connected`, `Closed`.
- Dependencies: native get_type.
- Integration role: Exposed through `WebRTCSCTPTransport.State`.
- Risks: Parallel state machines (ICE/DTLS/SCTP) can diverge.
- Study notes: Useful for debugging data channel readiness timing.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCSDPType.cs`
- Purpose: SDP type enum.
- Key symbols/config: `Offer=1`, `Pranswer=2`, `Answer=3`, `Rollback=4`.
- Dependencies: GType and `Global.WebrtcSdpTypeToString`.
- Integration role: Session description type discriminant.
- Risks: Numeric values are explicit/non-zero; avoid hardcoded assumptions.
- Study notes: Closely tied to signaling state transitions.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCSessionDescription.cs`
- Purpose: Struct binding for WebRTC session description (`type + SDP`).
- Key symbols/config: field `Type`, pointer-backed property `Sdp`, static ctor `New(type,sdp)` via native `gst_webrtc_session_description_new`.
- Dependencies: `Gst.Sdp.SDPMessage`, GLib opaque handling.
- Integration role: Core payload object for offer/answer exchange in higher APIs.
- Risks: `sdp.Owned = false` mutation changes ownership semantics; null safety in `Equals/GetHashCode` may be fragile.
- Study notes: Important ownership boundary between managed SDP object and native session-description allocation.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCSignalingState.cs`
- Purpose: Signaling state enum.
- Key symbols/config: `Stable`, `HaveLocalOffer`, `HaveRemoteOffer`, `Have*Pranswer`, `Closed`.
- Dependencies: GType mapping.
- Integration role: Tracks offer/answer negotiation phase.
- Risks: Confusing with peer-connection/ICE states leads to wrong control flow.
- Study notes: Use as negotiation state machine indicator.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.WebRTC/WebRTCStatsType.cs`
- Purpose: Enum taxonomy for WebRTC stats object categories.
- Key symbols/config: `Codec`, `InboundRtp`, `DataChannel`, `CandidatePair`, `Certificate`, etc.
- Dependencies: GType binding.
- Integration role: Likely used when parsing/reporting stats entries from other APIs.
- Risks: Enum expansion in native may require regeneration for full coverage.
- Study notes: Useful reference for stats pipeline/report mapping.

