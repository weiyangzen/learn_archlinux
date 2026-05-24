# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.RtspServer/RTSPStreamTransportFilterFunc.cs

Source group: `group-025194-82677166d877`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../RTSPMedia.cs`
- **Purpose:** Core managed wrapper for `GstRTSPMedia`; exposes media lifecycle, transport/profile settings, SDP/pipeline hooks, and stream management.
- **Important symbols/config:** Properties like `Shared`, `Reusable`, `Protocols`, `Profiles`, `SuspendMode`, `TransportMode`, `Latency`, `PublishClockMode`; lifecycle methods `Prepare/Unprepare/Suspend/Unsuspend`; virtual overrides (`OnPrepare`, `OnSetupSdp`, `OnHandleMessage`, etc.) wired via ABI field offsets.
- **Dependencies:** `GLib.Object`, `Gst.Element/Pipeline/Clock/Message`, `Gst.Rtsp.*`, `Gst.Sdp`, `RTSPThread`, `RTSPStream`, `RTSPPermissions`, native `gstrtspserver-1.0`.
- **Integration role:** Main per-mount media object used by factories/sessions/streams; central bridge between native RTSP server pipeline behavior and C# extensibility.
- **Risks:** Unsafe vfunc pointer patching is ABI-fragile; many manual marshal/ownership transitions (`Owned`, `OwnedHandle`) can leak or double-free if wrappers are misused; generated file should not be manually edited.
- **Study notes:** Track native state machine (`RTSPMediaStatus`) and when app code should override vfunc vs attach signal handler.

### FILE: `.../RTSPMediaFactory.cs`
- **Purpose:** Wrapper for constructing/configuring `RTSPMedia` instances from URLs/launch strings.
- **Important symbols/config:** `Launch`, `Shared`, `SuspendMode`, `TransportMode`, `Profiles/Protocols`, `EnableRtcp`, `EnsureKeyunitOnStart`; override points `OnGenKey`, `OnCreateElement`, `OnConstruct`, `OnConfigure`; signals `media-constructed`, `media-configure`.
- **Dependencies:** `Gst.Rtsp.RTSPUrl`, `Gst.Element`, `RTSPMedia`, `RTSPAddressPool`, `RTSPPermissions`.
- **Integration role:** Mount-point factory entry used by server routing; defines how each path creates media pipelines.
- **Risks:** ABI/vfunc offset dependence; launch-string misconfiguration can fail at runtime; generated API includes `IsStopOnDisonnect` typo (native symbol spelling mirrored).
- **Study notes:** Compare `Construct()` vs overridden `OnConstruct()` lifecycle to avoid duplicate customization.

### FILE: `.../RTSPMediaFactoryURI.cs`
- **Purpose:** Specialized `RTSPMediaFactory` variant for URI-backed media.
- **Important symbols/config:** `Uri` property; `UseGstpay` property (generic property access).
- **Dependencies:** Inherits `RTSPMediaFactory`; native `gst_rtsp_media_factory_uri_*`.
- **Integration role:** Quick way to mount relay/remap sources without custom factory subclassing.
- **Risks:** URI validity/availability handled at runtime only; property-only wrapper gives little compile-time safety.
- **Study notes:** Prefer this when launch strings are unnecessary and upstream URI source is stable.

### FILE: `.../RTSPMediaStatus.cs`
- **Purpose:** Enum wrapper for media lifecycle states.
- **Important symbols/config:** `Unprepared`, `Preparing`, `Prepared`, `Suspended`, `Error`.
- **Dependencies:** Used by `RTSPMedia.Status`.
- **Integration role:** State reporting for server/session/media orchestration.
- **Risks:** None in wrapper; semantics depend on native state transitions.
- **Study notes:** Map transitions against `Prepare/Unprepare/Suspend/Unsuspend` calls.

### FILE: `.../RTSPMessageSentFunc.cs`
- **Purpose:** Delegate type for message-sent callback without transport argument.
- **Important symbols/config:** `delegate void RTSPMessageSentFunc()`.
- **Dependencies:** Used by transport wrapper callback setters.
- **Integration role:** Hook for side effects/telemetry after outgoing control message.
- **Risks:** No context parameters; limited observability.
- **Study notes:** Prefer `RTSPMessageSentFuncFull` when caller needs transport context.

### FILE: `.../RTSPMessageSentFuncFull.cs`
- **Purpose:** Delegate type for message-sent callback including `RTSPStreamTransport`.
- **Important symbols/config:** `delegate void RTSPMessageSentFuncFull(RTSPStreamTransport trans)`.
- **Dependencies:** `RTSPStreamTransport`.
- **Integration role:** Better callback surface for per-transport bookkeeping.
- **Risks:** Callback lifetime must match GCHandle management in setter wrappers.
- **Study notes:** Use for accurate per-client/session metrics.

### FILE: `.../RTSPMountPoints.cs`
- **Purpose:** Wrapper for path-to-factory mapping.
- **Important symbols/config:** `AddFactory`, `RemoveFactory`, `Match`, `MakePath`; overrideable `OnMakePath`.
- **Dependencies:** `RTSPMediaFactory`, `Gst.Rtsp.RTSPUrl`.
- **Integration role:** Routing table used by `RTSPServer`.
- **Risks:** Factory ownership semantics (`OwnedHandle`) matter; path normalization can affect match behavior.
- **Study notes:** Review `Match(..., out matched)` semantics for partial-prefix behavior.

### FILE: `.../RTSPOnvifClient.cs`
- **Purpose:** ONVIF-specific client subclass wrapper.
- **Important symbols/config:** Constructor/new/type only; no extra managed methods exposed here.
- **Dependencies:** Inherits `RTSPClient`.
- **Integration role:** Allows ONVIF protocol behavior through native subclass type.
- **Risks:** Behavior hidden in native implementation; managed layer offers minimal visibility.
- **Study notes:** Pair with ONVIF server/media factory classes for full ONVIF support.

### FILE: `.../RTSPOnvifMedia.cs`
- **Purpose:** ONVIF media subclass wrapper adding backchannel controls.
- **Important symbols/config:** `CollectBackchannel()`, `BackchannelBandwidth`.
- **Dependencies:** Inherits `RTSPMedia`.
- **Integration role:** Media object for ONVIF backchannel/audio-talk use cases.
- **Risks:** Backchannel setup depends on matching factory/client capabilities.
- **Study notes:** Validate interaction with `RTSPOnvifMediaFactory.RequiresBackchannel`.

### FILE: `.../RTSPOnvifMediaFactory.cs`
- **Purpose:** ONVIF-capable media factory with backchannel/replay support.
- **Important symbols/config:** Override points `OnHasBackchannelSupport`, `OnCreateBackchannelStream`; static `RequiresBackchannel(...)`; properties `BackchannelBandwidth`, `BackchannelLaunch`, `ReplaySupport`, `HasReplaySupport`.
- **Dependencies:** Inherits `RTSPMediaFactory`; uses `RTSPOnvifMedia`, `RTSPContext`.
- **Integration role:** Constructs ONVIF media and optionally injects reverse/backchannel stream paths.
- **Risks:** Complex override/marshalling path for `RTSPContext` struct; runtime failures likely if backchannel launch pipeline mismatches media.
- **Study notes:** Confirm which side (factory override vs static check) decides backchannel necessity.

### FILE: `.../RTSPOnvifServer.cs`
- **Purpose:** ONVIF-specific server subclass wrapper.
- **Important symbols/config:** Constructor/new/type only.
- **Dependencies:** Inherits `RTSPServer`.
- **Integration role:** Native ONVIF server type exposure to C#.
- **Risks:** No managed overrides surfaced; behavior mostly opaque.
- **Study notes:** Operational differences will be in native gstrtspserver ONVIF implementation.

### FILE: `.../RTSPPermissions.cs`
- **Purpose:** Permission/role container wrapper (`MiniObject`) for RTSP auth decisions.
- **Important symbols/config:** `AddPermissionForRole`, `AddRoleEmpty`, `AddRoleFromStructure`, `GetRole`, `IsAllowed`, `RemoveRole`.
- **Dependencies:** `Gst.Structure`, `Gst.MiniObject`.
- **Integration role:** Assigned to media/media-factory for role-based access control.
- **Risks:** String-keyed roles/permissions are typo-prone; no strong schema enforcement.
- **Study notes:** Keep a central constant set for role/permission field names.

### FILE: `.../RTSPPublishClockMode.cs`
- **Purpose:** Enum for RTSP clock publication policy.
- **Important symbols/config:** `None`, `Clock`, `ClockAndOffset`; GType helper binding.
- **Dependencies:** Used by media/factory/stream wrappers.
- **Integration role:** Controls RFC7273-like clock info exposure in SDP/streaming context.
- **Risks:** Enum mapping must stay aligned with native values.
- **Study notes:** Verify server/client interoperability when enabling clock publication.

### FILE: `.../RTSPSendFunc.cs`
- **Purpose:** Delegate type for sending RTP/RTCP buffer on a channel.
- **Important symbols/config:** `delegate bool RTSPSendFunc(Gst.Buffer buffer, byte channel)`.
- **Dependencies:** `Gst.Buffer`.
- **Integration role:** Callback contract for transport send paths.
- **Risks:** Buffer ownership expectations must be respected by implementers.
- **Study notes:** Return value is critical flow-control signal.

### FILE: `.../RTSPSendListFunc.cs`
- **Purpose:** Delegate variant for `Gst.BufferList`.
- **Important symbols/config:** `delegate bool RTSPSendListFunc(Gst.BufferList buffer_list, byte channel)`.
- **Dependencies:** `Gst.BufferList`.
- **Integration role:** Batch send callback contract.
- **Risks:** Same ownership/flow-control concerns as single-buffer delegate.
- **Study notes:** Prefer list form for reduced per-buffer callback overhead.

### FILE: `.../RTSPServer.cs`
- **Purpose:** Top-level RTSP server wrapper: listen/address config, attach to GLib main loop, manage auth/mounts/sessions/threads.
- **Important symbols/config:** Properties `Address`, `Service`, `MountPoints`, `SessionPool`, `ThreadPool`, `Auth`, `Backlog`, `ContentLengthLimit`; methods `Attach`, `CreateSocket`, `CreateSource`, `TransferConnection`, `ClientFilter`; signal/virtual `client-connected`.
- **Dependencies:** `GLib.MainContext/Socket/Source/Cancellable`, `RTSPMountPoints`, `RTSPSessionPool`, `RTSPThreadPool`, `RTSPAuth`, `RTSPClient`.
- **Integration role:** Root integration node for server startup and client lifecycle.
- **Risks:** Error handling via `GException` pointers must be handled by callers; socket ownership (`Owned = false`) patterns can be subtle.
- **Study notes:** Understand difference between `Attach()` convenience and manual `CreateSource()` loop integration.

### FILE: `.../RTSPServerClientFilterFunc.cs`
- **Purpose:** Delegate type for filtering server clients.
- **Important symbols/config:** `RTSPFilterResult RTSPServerClientFilterFunc(RTSPServer, RTSPClient)`.
- **Dependencies:** `RTSPFilterResult`, `RTSPClient`.
- **Integration role:** Used by `RTSPServer.ClientFilter`.
- **Risks:** Filter return policy directly affects client retention/removal.
- **Study notes:** Audit exact `RTSPFilterResult` semantics before destructive filtering.

### FILE: `.../RTSPSession.cs`
- **Purpose:** Wrapper for per-client RTSP session state and managed medias.
- **Important symbols/config:** Properties `Sessionid`, `Timeout`, `ExtraTimeout`, `TimeoutAlwaysVisible`, `Header`; methods `ManageMedia`, `GetMedia/DupMedia`, `ReleaseMedia`, `Touch`, `PreventExpire`, `AllowExpire`, `Filter`, timeout/expiry checks.
- **Dependencies:** `RTSPSessionMedia`, `RTSPMedia`, filter callback wrappers.
- **Integration role:** Session-level bookkeeper linking requests to medias/transports over time.
- **Risks:** Contains obsolete methods (`IsExpired(IntPtr)`, `NextTimeout(IntPtr)`); mixed old/new time APIs can confuse callers.
- **Study notes:** Prefer `*_usec` APIs and consistent timeout units.

### FILE: `.../RTSPSessionFilterFunc.cs`
- **Purpose:** Delegate for filtering medias within one session.
- **Important symbols/config:** `RTSPFilterResult RTSPSessionFilterFunc(RTSPSession, RTSPSessionMedia)`.
- **Dependencies:** Session/session-media wrappers.
- **Integration role:** Used by `RTSPSession.Filter`.
- **Risks:** Same filter-policy sensitivity as other filter delegates.
- **Study notes:** Useful for selective media cleanup on teardown.

### FILE: `.../RTSPSessionMedia.cs`
- **Purpose:** Wrapper for session-specific media association (`path + RTSPMedia` + transport state).
- **Important symbols/config:** `AllocChannels`, `SetTransport`, `GetTransport`, `SetState`, `RtspState`, `Rtpinfo`, `BaseTime`, `Matches`.
- **Dependencies:** `RTSPMedia`, `RTSPStream`, `RTSPStreamTransport`, `Gst.Rtsp` structs.
- **Integration role:** Per-session transport/control context for each mounted media.
- **Risks:** Marshal-heavy struct calls (`RTSPRange`, `RTSPTransport`) are error-prone.
- **Study notes:** Distinguish this from global `RTSPMedia`; this is session-scoped state wrapper.

### FILE: `.../RTSPSessionPool.cs`
- **Purpose:** Session pool manager wrapper.
- **Important symbols/config:** `MaxSessions`, `NSessions`, `Create`, `Find`, `Remove`, `Cleanup`, `CreateWatch`, `Filter`; signal/virtual `session-removed`; override `OnCreateSessionId`.
- **Dependencies:** `RTSPSession`, GLib source/watch integration.
- **Integration role:** Server-wide session lifecycle and cleanup orchestration.
- **Risks:** Session-ID generation override must guarantee uniqueness; cleanup timing affects active clients.
- **Study notes:** Use `CreateWatch()` for event-loop-driven expiry housekeeping.

### FILE: `.../RTSPSessionPoolFilterFunc.cs`
- **Purpose:** Delegate for filtering sessions in pool operations.
- **Important symbols/config:** `RTSPFilterResult RTSPSessionPoolFilterFunc(RTSPSessionPool, RTSPSession)`.
- **Dependencies:** Session/pool wrappers.
- **Integration role:** Used by `RTSPSessionPool.Filter`.
- **Risks:** Incorrect filter decisions can drop active sessions.
- **Study notes:** Combine with `SessionRemoved` signal for observability.

### FILE: `.../RTSPSessionPoolFunc.cs`
- **Purpose:** Simple pool callback delegate.
- **Important symbols/config:** `delegate bool RTSPSessionPoolFunc(RTSPSessionPool pool)`.
- **Dependencies:** `RTSPSessionPool`.
- **Integration role:** Generic callback contract in related API surfaces.
- **Risks:** Minimal typing/context; easy to misuse for complex decisions.
- **Study notes:** Treat as lightweight predicate/hook.

### FILE: `.../RTSPStream.cs`
- **Purpose:** Wrapper for per-stream RTP/RTCP data path, transport negotiation, sockets, QoS, retransmission/FEC, and encoder/decoder hooks.
- **Important symbols/config:** Stream identity/control (`Index`, `Control`, `Pt`, `Caps`), transport config (`Protocols`, `Profiles`, multicast methods), reliability (`RetransmissionPt/Time`, `Ulpfec*`), sockets (`GetRtpSocket` etc.), data path (`RecvRtp/RecvRtcp`, `AddTransport/RemoveTransport`), integration (`JoinBin/LeaveBin`), signals `new-rtp-encoder/new-rtcp-encoder/new-rtp-rtcp-decoder`.
- **Dependencies:** Heavy use of `Gst.Element/Bin/Pad/Buffer/BufferList/Caps`, `Gst.Rtsp` transport/range structs, `RTSPAddressPool`, `RTSPStreamTransport`.
- **Integration role:** Core media-plane object under `RTSPMedia`; drives per-track packet IO and transport behavior.
- **Risks:** Large API surface + many marshal conversions; runtime failures likely when transport/caps/state mismatch pipeline reality.
- **Study notes:** Build a call-flow map: create stream -> allocate/complete transport -> join bin -> send/recv -> teardown.

### FILE: `.../RTSPStreamTransport.cs`
- **Purpose:** Wrapper for one stream transport instance (RTP/RTCP channel endpoints + callbacks).
- **Important symbols/config:** Properties `Transport`, `Url`, `TimedOut`; methods `SetActive`, `KeepAlive`, `RecvData`, `SendRtp/SendRtcp`(+list), `GetRtpinfo`; callback setters `Keepalive`, `MessageSent`, `MessageSentFull`.
- **Dependencies:** `RTSPStream`, `Gst.Buffer/BufferList`, `RTSPTransport/RTSPUrl` structs; native callback wrappers with GCHandle.
- **Integration role:** Session/client-specific transport execution object used by `RTSPStream` and session media.
- **Risks:** Callback lifetime/GCHandle management can leak if misused; setting delegates repeatedly without cleanup may accumulate handles.
- **Study notes:** Prefer `MessageSentFull` when diagnostics need transport identity.

### FILE: `.../RTSPStreamTransportFilterFunc.cs`
- **Purpose:** Delegate for filtering transports of a stream.
- **Important symbols/config:** `RTSPFilterResult RTSPStreamTransportFilterFunc(RTSPStream, RTSPStreamTransport)`.
- **Dependencies:** Stream/transport wrappers.
- **Integration role:** Used by `RTSPStream.TransportFilter`.
- **Risks:** Filter result directly affects active transport set.
- **Study notes:** Useful for targeted transport pruning (e.g., timed-out channels).

### FILE: `.../RTSPSuspendMode.cs`
- **Purpose:** Enum for media suspend behavior.
- **Important symbols/config:** `None`, `Pause`, `Reset`; GType helper.
- **Dependencies:** Used by media/factory properties.
- **Integration role:** Controls how media is paused between client interactions.
- **Risks:** Semantic differences impact resource use and resume latency.
- **Study notes:** Validate mode choice against expected reconnect behavior.

### FILE: `.../RTSPThread.cs`
- **Purpose:** `MiniObject` wrapper for RTSP worker thread abstraction.
- **Important symbols/config:** Exposed struct fields `Type`, `Context`; methods `Reuse()`, `Stop()`.
- **Dependencies:** `GLib.MainContext`, `RTSPThreadType`.
- **Integration role:** Thread-pool unit for client/media work dispatch.
- **Risks:** Direct unsafe field access depends on ABI layout correctness.
- **Study notes:** Understand ownership and lifetime when passed through pool callbacks (`Owned`, `OwnedCopy` patterns elsewhere).

### FILE: `.../RTSPThreadPool.cs`
- **Purpose:** Wrapper for RTSP thread allocation/configuration lifecycle.
- **Important symbols/config:** `MaxThreads`; virtuals `OnGetThread`, `OnConfigureThread`, `OnThreadEnter`, `OnThreadLeave`; methods `GetThread`, static `Cleanup`.
- **Dependencies:** `RTSPThread`, `RTSPContext`, `GLib.Object` vfunc/ABI override mechanism.
- **Integration role:** Server-level execution scheduler for request/media tasks.
- **Risks:** Complex vfunc marshalling with struct contexts; thread customization mistakes can destabilize runtime behavior.
- **Study notes:** Start with default native pool behavior before overriding lifecycle hooks.

### FILE: `.../RTSPThreadType.cs`
- **Purpose:** Enum for thread role classification.
- **Important symbols/config:** `Client`, `Media`.
- **Dependencies:** Used by `RTSPThread`/`RTSPThreadPool`.
- **Integration role:** Determines workload class for thread acquisition.
- **Risks:** None in wrapper.
- **Study notes:** Map to expected latency/QoS requirements per workload class.

### FILE: `.../RTSPToken.cs`
- **Purpose:** `MiniObject` wrapper for auth token fields/claims.
- **Important symbols/config:** `GetString`, `SetString`, `SetBool`, `IsAllowed`, `Structure`, `WritableStructure`.
- **Dependencies:** `Gst.Structure`, `Gst.MiniObject`.
- **Integration role:** Carries auth/authorization metadata for RTSP auth decisions.
- **Risks:** Field names are string-based and unchecked; writable structure mutation can bypass intended invariants.
- **Study notes:** Prefer centralized constants for token field keys.

### FILE: `.../RTSPTransportMode.cs`
- **Purpose:** Flag enum for media transport direction capabilities.
- **Important symbols/config:** `[Flags]` values `Play`, `Record`; GType helper.
- **Dependencies:** Used in media/factory transport-mode properties.
- **Integration role:** Governs whether streams support playback, recording, or both.
- **Risks:** Flag combinations must align with pipeline capabilities.
- **Study notes:** Validate `Record` paths with writable sink/backchannel config.

### FILE: `.../RecordRequestHandler.cs`
- **Purpose:** Signal delegate/args for RECORD request handling.
- **Important symbols/config:** `RecordRequestHandler`, `RecordRequestArgs.Ctx`.
- **Dependencies:** `RTSPContext`, `GLib.SignalArgs`.
- **Integration role:** Event surface for handling incoming RECORD in client/server logic.
- **Risks:** `Args` index assumptions are positional; brittle if signal signature changes.
- **Study notes:** Context object is the key entrypoint for request metadata.

### FILE: `.../RemovedStreamHandler.cs`
- **Purpose:** Signal delegate/args for stream-removal notifications.
- **Important symbols/config:** `RemovedStreamArgs.Object` (`RTSPStream`).
- **Dependencies:** `RTSPStream`, `GLib.SignalArgs`.
- **Integration role:** Hooks media/stream lifecycle observers.
- **Risks:** Signal consumers must not assume stream is still fully usable.
- **Study notes:** Pair with `NewStream` to maintain stream registry consistency.

### FILE: `.../SDPInfo.cs`
- **Purpose:** Managed struct mirror for SDP setup metadata.
- **Important symbols/config:** Fields `IsIpv6`, `ServerIp`; helpers `Zero`, `New(IntPtr)`, equality/hash implementations.
- **Dependencies:** Used by `RTSPMedia.SetupSdp`/`OnSetupSdp`.
- **Integration role:** Passes small SDP context block between managed/native setup paths.
- **Risks:** `ServerIp` nullability can affect `Equals/GetHashCode` if not initialized defensively.
- **Study notes:** Confirm native struct layout compatibility over library versions.

### FILE: `.../SendMessageEventHandler.cs`
- **Purpose:** Signal delegate/args for message-send events.
- **Important symbols/config:** `SendMessageEventArgs.Session`, `Message` (`IntPtr`).
- **Dependencies:** `RTSPSession`, `GLib.SignalArgs`.
- **Integration role:** Low-level hook for outbound message observation.
- **Risks:** `Message` is raw pointer (no typed wrapper), so misuse can cause unsafe access patterns.
- **Study notes:** Treat `Message` as opaque unless mapped to correct native message type.

### FILE: `.../SessionRemovedHandler.cs`
- **Purpose:** Signal delegate/args for session removed events.
- **Important symbols/config:** `SessionRemovedArgs.Object` (`RTSPSession`).
- **Dependencies:** `RTSPSession`, `GLib.SignalArgs`.
- **Integration role:** Session-pool lifecycle notifications.
- **Risks:** Object may be near teardown; handlers should avoid long-lived references.
- **Study notes:** Good place for metrics and cleanup hooks.

### FILE: `.../SetParameterRequestHandler.cs`
- **Purpose:** Signal delegate/args for `SET_PARAMETER` request handling.
- **Important symbols/config:** `SetParameterRequestArgs.Ctx`.
- **Dependencies:** `RTSPContext`, `GLib.SignalArgs`.
- **Integration role:** Control-plane hook for runtime parameter updates.
- **Risks:** Validation/authorization burden is on handler logic.
- **Study notes:** Combine with token/permission checks before applying updates.

### FILE: `.../SetupRequestHandler.cs`
- **Purpose:** Signal delegate/args for `SETUP` request handling.
- **Important symbols/config:** `SetupRequestArgs.Ctx`.
- **Dependencies:** `RTSPContext`, `GLib.SignalArgs`.
- **Integration role:** Hook before transport establishment.
- **Risks:** Incorrect handling can break transport negotiation.
- **Study notes:** Useful intercept point for custom transport policy enforcement.

### FILE: `.../TargetStateHandler.cs`
- **Purpose:** Signal delegate/args for target-state notifications.
- **Important symbols/config:** `TargetStateArgs.Object` (`int`, likely state enum value).
- **Dependencies:** `GLib.SignalArgs`; used by media state signals.
- **Integration role:** Exposes pending state transitions to managed observers.
- **Risks:** Raw `int` typing loses enum safety in this generated handler.
- **Study notes:** Cast consistently to expected state enum where consumed.

