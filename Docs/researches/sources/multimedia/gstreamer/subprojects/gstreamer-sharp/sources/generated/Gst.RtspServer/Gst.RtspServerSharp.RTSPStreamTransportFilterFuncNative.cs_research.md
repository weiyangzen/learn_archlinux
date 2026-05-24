# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.RtspServer/Gst.RtspServerSharp.RTSPStreamTransportFilterFuncNative.cs

Source group: `group-025193-cbcf89f87246`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `AcceptCertificateHandler.cs`
- Purpose: Signal delegate and args container for RTSP auth TLS certificate acceptance callbacks.
- Important symbols/configuration: `AcceptCertificateHandler`, `AcceptCertificateArgs.Connection`, `PeerCert`, `Errors` mapped from `Args[0..2]`.
- Dependencies/integration: Uses `GLib.SignalArgs`, `GLib.TlsConnection`, `GLib.TlsCertificate`, consumed by `RTSPAuth`’s `accept-certificate` signal.
- Risks/study notes: Positional `Args[]` casting is fragile if signal ABI changes; generated file, so behavior must be fixed at generator/introspection layer.

### `AnnounceRequestHandler.cs`
- Purpose: Delegate + args for RTSP `ANNOUNCE` request signal.
- Important symbols/configuration: `AnnounceRequestHandler`, `AnnounceRequestArgs.Ctx` (`Args[0]`).
- Dependencies/integration: Depends on `RTSPContext`; wired by `RTSPClient.AnnounceRequest`.
- Risks/study notes: Context is struct-like snapshot semantics; verify mutability/lifetime expectations when handlers store it.

### `ClientConnectedHandler.cs`
- Purpose: Delegate + args for server-side client-connected notification.
- Important symbols/configuration: `ClientConnectedArgs.Object` returns `RTSPClient`.
- Dependencies/integration: `GLib.SignalArgs` + `RTSPClient`; expected to be used by `RTSPServer` signals.
- Risks/study notes: `Object` naming is generator-default and non-descriptive; handler code should cast defensively.

### `Constants.cs`
- Purpose: Central string constants for RTSP auth checks, permissions, tokens, ONVIF requirements, and wildcard addresses.
- Important symbols/configuration: `RTSP_AUTH_CHECK_*`, `RTSP_PERM_*`, `RTSP_TOKEN_*`, `RTSP_ADDRESS_POOL_ANY_IPV4/6`.
- Dependencies/integration: Used as protocol/auth keys across `RTSPAuth`, media factory permission checks, and ONVIF handling.
- Risks/study notes: Typos in magic strings break authorization logic silently; prefer these constants over literals.

### `DescribeRequestHandler.cs`
- Purpose: Delegate + args for `DESCRIBE` request signal.
- Important symbols/configuration: `DescribeRequestArgs.Ctx`.
- Dependencies/integration: `RTSPContext` from `Args[0]`; used by `RTSPClient.DescribeRequest`.
- Risks/study notes: Same positional-args fragility as other signal arg wrappers.

### `GetParameterRequestHandler.cs`
- Purpose: Delegate + args for `GET_PARAMETER` request signal.
- Important symbols/configuration: `GetParameterRequestArgs.Ctx`.
- Dependencies/integration: Routed via `RTSPClient.GetParameterRequest`.
- Risks/study notes: Parameter payload handling happens elsewhere; this file only exposes context.

### `Global.cs`
- Purpose: Static P/Invoke bridge for standalone RTSP-server helper APIs.
- Important symbols/configuration: `RtspContextGetType`, `RtspParamsGet/Set`, `RtspSdpFromMedia/Stream`, `RtspSdpMakeMedia`.
- Dependencies/integration: Calls into `gstrtspserver-1.0-0.dll`; marshals `RTSPContext`/`SDPInfo` structs manually.
- Risks/study notes: Manual `StructureToPtrAlloc` + `FreeHGlobal` pairs must stay balanced; check ownership and deep-copy assumptions for nested fields.

### `Gst.RtspServerSharp.RTSPClientSendFuncNative.cs`
- Purpose: Managed/unmanaged adapter for custom single-message send callback.
- Important symbols/configuration: native delegate signature, `Invoker.Handler`, `Wrapper.NativeDelegate`, `PersistUntilCalled`.
- Dependencies/integration: Used by `RTSPClient.SendFunc` setter.
- Risks/study notes: Callback lifetime depends on `GCHandle` and destroy notify; message struct marshalling copies data each call.

### `Gst.RtspServerSharp.RTSPClientSendMessagesFuncNative.cs`
- Purpose: Adapter for batched message send callback (`n_messages`).
- Important symbols/configuration: `RTSPClientSendMessagesFuncNative`, invoker/wrapper pair.
- Dependencies/integration: Bound via `RTSPClient.SendMessagesFunc`.
- Risks/study notes: `messages` represented as one `RTSPMessage` + count can be subtle; validate native side expects contiguous array layout.

### `Gst.RtspServerSharp.RTSPClientSessionFilterFuncNative.cs`
- Purpose: Adapter for client session filter callback returning `RTSPFilterResult`.
- Important symbols/configuration: int-return native delegate mapped to enum.
- Dependencies/integration: Used by `RTSPClient.SessionFilter`.
- Risks/study notes: Exceptions escalate with `RaiseUnhandledException(..., true)` (fatal path); ensure filter logic never throws.

### `Gst.RtspServerSharp.RTSPKeepAliveFuncNative.cs`
- Purpose: Adapter for simple no-arg keepalive callback.
- Important symbols/configuration: `RTSPKeepAliveFuncNative(IntPtr user_data)`, wrapper with optional one-shot release.
- Dependencies/integration: Used where keepalive callbacks are accepted in RTSP server bindings.
- Risks/study notes: No return/error channel; failures become global unhandled exceptions.

### `Gst.RtspServerSharp.RTSPMessageSentFuncFullNative.cs`
- Purpose: Adapter for message-sent callback with transport context.
- Important symbols/configuration: callback includes `RTSPStreamTransport`.
- Dependencies/integration: Enables post-send hooks with per-transport visibility.
- Risks/study notes: Object reconstruction via `GLib.Object.GetObject` relies on valid handle lifetime.

### `Gst.RtspServerSharp.RTSPMessageSentFuncNative.cs`
- Purpose: Adapter for message-sent callback without transport argument.
- Important symbols/configuration: void callback, `user_data` lifetime via GCHandle + notify.
- Dependencies/integration: Used by APIs expecting lightweight sent-notification hook.
- Risks/study notes: Same callback lifetime concerns as other wrappers.

### `Gst.RtspServerSharp.RTSPSendFuncNative.cs`
- Purpose: Adapter for RTP-over-RTSP send callback per `Gst.Buffer` and interleaved channel.
- Important symbols/configuration: `RTSPSendFuncNative(IntPtr buffer, byte channel, IntPtr user_data)`.
- Dependencies/integration: Hooks transport data send path.
- Risks/study notes: `GLib.Opaque.GetOpaque` with `owned=false` implies caller must not free buffer; wrong ownership assumptions can crash.

### `Gst.RtspServerSharp.RTSPSendListFuncNative.cs`
- Purpose: Adapter for batched buffer-list send callback.
- Important symbols/configuration: `Gst.BufferList` + channel callback bridge.
- Dependencies/integration: Alternative send path for list-based packet batching.
- Risks/study notes: Same ownership/lifetime caveats as `RTSPSendFuncNative`.

### `Gst.RtspServerSharp.RTSPServerClientFilterFuncNative.cs`
- Purpose: Adapter for filtering clients on `RTSPServer`.
- Important symbols/configuration: native int ↔ `RTSPFilterResult`.
- Dependencies/integration: Used by server-level client iteration/filter APIs.
- Risks/study notes: Throw path is fatal; callbacks should be pure and exception-safe.

### `Gst.RtspServerSharp.RTSPSessionFilterFuncNative.cs`
- Purpose: Adapter for filtering media inside a session.
- Important symbols/configuration: callback gets `RTSPSession` and `RTSPSessionMedia`.
- Dependencies/integration: Used by session traversal APIs.
- Risks/study notes: Enum contract (`Remove/Keep/Ref`) must be followed to avoid leaks or dropped refs.

### `Gst.RtspServerSharp.RTSPSessionPoolFilterFuncNative.cs`
- Purpose: Adapter for session-pool filtering callbacks.
- Important symbols/configuration: callback args `RTSPSessionPool`, `RTSPSession`.
- Dependencies/integration: Supports pool cleanup/inspection operations.
- Risks/study notes: Fatal-exception path and handle lifetime assumptions apply.

### `Gst.RtspServerSharp.RTSPSessionPoolFuncNative.cs`
- Purpose: Adapter for boolean callback over session pools.
- Important symbols/configuration: `RTSPSessionPoolFuncNative(IntPtr pool, IntPtr user_data)`.
- Dependencies/integration: Used where pool-level predicate callbacks are required.
- Risks/study notes: Return value semantics (`true/false`) need verification against native API expectations.

### `Gst.RtspServerSharp.RTSPStreamTransportFilterFuncNative.cs`
- Purpose: Adapter for filtering transports within a stream.
- Important symbols/configuration: callback over `RTSPStream`, `RTSPStreamTransport`, returning `RTSPFilterResult`.
- Dependencies/integration: Enables transport pruning/selection.
- Risks/study notes: Same fatal exception propagation and enum correctness requirements.

### `HandleMessageHandler.cs`
- Purpose: Signal delegate + args for generic `Gst.Message` handling.
- Important symbols/configuration: `HandleMessageArgs.Message`.
- Dependencies/integration: Connects message bus-like events into managed handlers.
- Risks/study notes: Message ownership/lifetime is external; consumer should avoid stale references.

### `HandleResponseHandler.cs`
- Purpose: Delegate + args for response handling with full RTSP context.
- Important symbols/configuration: `HandleResponseArgs.Ctx`.
- Dependencies/integration: Used by `RTSPClient.HandleResponse` signal.
- Risks/study notes: Context contains many handles; verify which are valid during/after callback.

### `MediaConfigureHandler.cs`
- Purpose: Delegate + args for media configuration signal.
- Important symbols/configuration: `MediaConfigureArgs.Object` (`RTSPMedia`).
- Dependencies/integration: Likely emitted by media factory/server when pipeline is being configured.
- Risks/study notes: Object naming is generic; avoid confusion with `System.Object`.

### `MediaConstructedHandler.cs`
- Purpose: Delegate + args for notification when `RTSPMedia` is constructed.
- Important symbols/configuration: `MediaConstructedArgs.Object`.
- Dependencies/integration: Hook point after media creation.
- Risks/study notes: Construction-time state may be incomplete; confirm safe mutation window.

### `NewRtcpEncoderHandler.cs`
- Purpose: Delegate + args for new RTCP encoder element creation.
- Important symbols/configuration: `NewRtcpEncoderArgs.Object` (`Gst.Element`).
- Dependencies/integration: Provides interception point for encoder customization.
- Risks/study notes: Element may require additional ref management depending on pipeline ownership.

### `NewRtpEncoderHandler.cs`
- Purpose: Delegate + args for new RTP encoder element creation.
- Important symbols/configuration: `NewRtpEncoderArgs.Object`.
- Dependencies/integration: Similar hook to tune RTP encoding path.
- Risks/study notes: Same pipeline lifetime/ownership cautions as RTCP encoder hook.

### `NewRtpRtcpDecoderHandler.cs`
- Purpose: Delegate + args for decoder element creation notification.
- Important symbols/configuration: `NewRtpRtcpDecoderArgs.Object`.
- Dependencies/integration: Hook for inbound RTP/RTCP decode chain adjustments.
- Risks/study notes: Decoder insertion order and caps negotiation concerns are outside this wrapper.

### `NewSessionHandler.cs`
- Purpose: Delegate + args for new session creation event.
- Important symbols/configuration: `NewSessionArgs.Object` (`RTSPSession`).
- Dependencies/integration: Used by `RTSPClient.NewSession` and possibly server-level tracking.
- Risks/study notes: Session may need explicit cleanup depending on filter/ref semantics elsewhere.

### `NewStateHandler.cs`
- Purpose: Delegate + args for integer state-change signal.
- Important symbols/configuration: `NewStateArgs.Object` as raw `int`.
- Dependencies/integration: Consumer must map int to expected enum/state machine externally.
- Risks/study notes: Lack of typed enum increases misuse risk.

### `NewStreamHandler.cs`
- Purpose: Delegate + args for stream creation event.
- Important symbols/configuration: `NewStreamArgs.Object` (`RTSPStream`).
- Dependencies/integration: Hook for per-stream setup.
- Risks/study notes: Stream handle validity window depends on emitter lifecycle.

### `OptionsRequestHandler.cs`
- Purpose: Delegate + args for `OPTIONS` request signal.
- Important symbols/configuration: `OptionsRequestArgs.Ctx`.
- Dependencies/integration: Connected via `RTSPClient.OptionsRequest`.
- Risks/study notes: Often used for capability reporting; ensure handler side effects are minimal.

### `PauseRequestHandler.cs`
- Purpose: Delegate + args for `PAUSE` request.
- Important symbols/configuration: `PauseRequestArgs.Ctx`.
- Dependencies/integration: Mapped to `RTSPClient.PauseRequest`.
- Risks/study notes: Concurrency with transport state transitions should be handled by upper layers.

### `PlayRequestHandler.cs`
- Purpose: Delegate + args for `PLAY` request.
- Important symbols/configuration: `PlayRequestArgs.Ctx`.
- Dependencies/integration: Hooked by `RTSPClient.PlayRequest`.
- Risks/study notes: Play mode/range adjustments occur via separate virtuals in `RTSPClient`.

### `PreAnnounceRequestHandler.cs`
- Purpose: Preflight delegate + args before `ANNOUNCE`.
- Important symbols/configuration: `PreAnnounceRequestArgs.Ctx`.
- Dependencies/integration: Used by `RTSPClient.PreAnnounceRequest` returning status in client class virtual path.
- Risks/study notes: Pre-* callbacks can short-circuit requests; status-code mapping must stay correct.

### `PreDescribeRequestHandler.cs`
- Purpose: Preflight callback args for `DESCRIBE`.
- Important symbols/configuration: `PreDescribeRequestArgs.Ctx`.
- Dependencies/integration: Connected to `RTSPClient.PreDescribeRequest`.
- Risks/study notes: Same status short-circuit behavior as other pre-request hooks.

### `PreGetParameterRequestHandler.cs`
- Purpose: Preflight callback args for `GET_PARAMETER`.
- Important symbols/configuration: `PreGetParameterRequestArgs.Ctx`.
- Dependencies/integration: Used by `RTSPClient.PreGetParameterRequest`.
- Risks/study notes: Ensure parameter auth checks align with constants in `Constants.cs`.

### `PreOptionsRequestHandler.cs`
- Purpose: Preflight callback args for `OPTIONS`.
- Important symbols/configuration: `PreOptionsRequestArgs.Ctx`.
- Dependencies/integration: Bound to `RTSPClient.PreOptionsRequest`.
- Risks/study notes: Incorrect preflight status can break basic RTSP capability negotiation.

### `PrePauseRequestHandler.cs`
- Purpose: Preflight callback args for `PAUSE`.
- Important symbols/configuration: `PrePauseRequestArgs.Ctx`.
- Dependencies/integration: Used by `RTSPClient.PrePauseRequest`.
- Risks/study notes: Must coordinate with session state to avoid protocol inconsistency.

### `PrePlayRequestHandler.cs`
- Purpose: Preflight callback args for `PLAY`.
- Important symbols/configuration: `PrePlayRequestArgs.Ctx`.
- Dependencies/integration: Used by `RTSPClient.PrePlayRequest`.
- Risks/study notes: Interaction with `adjust_play_mode` virtual is key for trickplay support.

### `PreRecordRequestHandler.cs`
- Purpose: Preflight callback args for `RECORD`.
- Important symbols/configuration: `PreRecordRequestArgs.Ctx`.
- Dependencies/integration: Used by `RTSPClient.PreRecordRequest`.
- Risks/study notes: Recording often has stricter auth/resource checks; verify policy hooks.

### `PreSetParameterRequestHandler.cs`
- Purpose: Preflight callback args for `SET_PARAMETER`.
- Important symbols/configuration: `PreSetParameterRequestArgs.Ctx`.
- Dependencies/integration: Used by `RTSPClient.PreSetParameterRequest`.
- Risks/study notes: Payload validation and size limits are enforced elsewhere (`ContentLengthLimit` on client).

### `PreSetupRequestHandler.cs`
- Purpose: Preflight callback args for `SETUP`.
- Important symbols/configuration: `PreSetupRequestArgs.Ctx`.
- Dependencies/integration: Used by `RTSPClient.PreSetupRequest`.
- Risks/study notes: Transport negotiation failures should map to correct RTSP status codes.

### `PreTeardownRequestHandler.cs`
- Purpose: Preflight callback args for `TEARDOWN`.
- Important symbols/configuration: `PreTeardownRequestArgs.Ctx`.
- Dependencies/integration: Used by `RTSPClient.PreTeardownRequest`.
- Risks/study notes: Teardown ordering with session cleanup can race under concurrent clients.

### `RTSPAddress.cs`
- Purpose: Managed struct mirror of native `GstRTSPAddress`.
- Important symbols/configuration: fields `Pool`, `Address`, `Port`, `NPorts`, `Ttl`; static `GType`, `New(IntPtr)`.
- Dependencies/integration: Used with `RTSPAddressPool` allocation/reservation APIs and GLib value boxing.
- Risks/study notes: `Equals/GetHashCode` call instance members directly and can null-ref (`Pool`/`Address`); generated equality may be unsafe for default structs.

### `RTSPAddressFlags.cs`
- Purpose: Bitflags for address selection constraints.
- Important symbols/configuration: `Ipv4`, `Ipv6`, `EvenPort`, `Multicast`, `Unicast`.
- Dependencies/integration: Passed into `RTSPAddressPool.AcquireAddress`.
- Risks/study notes: Invalid flag combinations are possible; native layer enforces actual validity.

### `RTSPAddressPool.cs`
- Purpose: Managed wrapper for address range management and allocation.
- Important symbols/configuration: `AddRange`, `AcquireAddress`, `ReserveAddress`, `Clear`, `Dump`, `HasUnicastAddresses`.
- Dependencies/integration: P/Invoke to `gstrtspserver` plus GLib object and ABI metadata initialization.
- Risks/study notes: Returned `RTSPAddress` may encapsulate pointers into native-managed state; confirm copy/ownership behavior from C API docs.

### `RTSPAddressPoolResult.cs`
- Purpose: Result/status enum for reserve operations.
- Important symbols/configuration: `Ok`, `Einval`, `Ereserved`, `Erange`, `Elast`.
- Dependencies/integration: Returned by `RTSPAddressPool.ReserveAddress`.
- Risks/study notes: Negative error-code style; caller should not treat as exception automatically.

### `RTSPAuth.cs`
- Purpose: Core auth/TLS wrapper for RTSP server authentication policies.
- Important symbols/configuration: signals/virtuals `authenticate`, `check`, `generate_authenticate_header`, `accept_certificate`; properties `DefaultToken`, `Realm`, `SupportedMethods`, TLS settings; methods for basic/digest user management and digest file parsing.
- Dependencies/integration: Heavy P/Invoke + GLib class-ABI vfunc overriding; consumed by `RTSPClient.Auth` and request-context checks.
- Risks/study notes: ABI-offset-based vfunc patching is version-sensitive; marshalling and ownership (`RTSPToken`, TLS objects) must match native transfer annotations exactly.

### `RTSPClient.cs`
- Purpose: Primary managed wrapper for client connection lifecycle, RTSP method handling, and extensibility hooks.
- Important symbols/configuration: properties (`MountPoints`, `SessionPool`, `Auth`, `ThreadPool`, `ContentLengthLimit`, `DropBacklog`), method APIs (`Attach`, `Close`, `HandleMessage`, `SendMessage`, `SessionFilter`, send-func setters), extensive request/pre-request signals and virtual methods (`On*`).
- Dependencies/integration: Integrates nearly all RTSP server types (`RTSPContext`, sessions/media/stream/transport, SDP, auth), plus native callback wrappers in `Gst.RtspServerSharp`.
- Risks/study notes: Highest fragility surface: class ABI field offsets, many unmanaged delegates, manual struct marshalling, and fatal exception propagation from callbacks; this file is the key point for protocol customization and should be validated against exact GStreamer version ABI.

### `RTSPClientSendFunc.cs`
- Purpose: Public managed delegate type for overriding client single-message send behavior.
- Important symbols/configuration: `delegate bool RTSPClientSendFunc(RTSPClient, RTSPMessage, bool close)`.
- Dependencies/integration: Set through `RTSPClient.SendFunc`, bridged by `RTSPClientSendFuncNative` wrapper.
- Risks/study notes: Return value likely controls transport success/failure; handler must be non-blocking and exception-safe.

### `RTSPClientSendMessagesFunc.cs`
- Purpose: Public delegate for batched send override.
- Important symbols/configuration: includes `RTSPMessage messages`, `uint n_messages`, `bool close`.
- Dependencies/integration: Used by `RTSPClient.SendMessagesFunc` and native wrapper.
- Risks/study notes: Interpretation of `messages` as array head is subtle; verify contiguous message contract.

### `RTSPClientSessionFilterFunc.cs`
- Purpose: Public delegate type for filtering client sessions.
- Important symbols/configuration: returns `RTSPFilterResult`.
- Dependencies/integration: Used by `RTSPClient.SessionFilter` with wrapper marshalling.
- Risks/study notes: Wrong `RTSPFilterResult` choice can leak refs or remove active sessions unintentionally.

### `RTSPContext.cs`
- Purpose: Struct mirror of per-request processing context passed through most client/auth hooks.
- Important symbols/configuration: handles to server/connection/client/auth/token/session/media/stream, request/response messages, method; `PushCurrent`/`PopCurrent`.
- Dependencies/integration: Central payload for nearly all request, pre-request, auth, and response callbacks.
- Risks/study notes: Equality/hash use many dereferenced members and may null-ref; context contains native handles with lifecycle tied to current request thread, so persisting it long-term is risky.

### `RTSPFilterResult.cs`
- Purpose: Enum controlling filter callback action semantics.
- Important symbols/configuration: `Remove`, `Keep`, `Ref`.
- Dependencies/integration: Used by client/server/session/transport filter delegates and wrappers.
- Risks/study notes: `Ref` semantics require understanding native reference ownership to avoid leaks.

### `RTSPKeepAliveFunc.cs`
- Purpose: Public managed delegate type for keepalive callbacks.
- Important symbols/configuration: `delegate void RTSPKeepAliveFunc()`.
- Dependencies/integration: Bridged by `RTSPKeepAliveFuncNative`.
- Risks/study notes: No parameters or result means side effects are external; callback should avoid throwing and long work.

