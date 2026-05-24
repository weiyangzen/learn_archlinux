# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtsp/Gst.RtspSharp.RTSPConnectionAcceptCertificateFuncNative.cs

Source group: `group-025192-7fc37f96d6b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `Constants.cs`
- **Purpose:** Minimal generated constant holder for RTSP defaults.
- **Key symbol:** `RTSP_DEFAULT_PORT = 554` (standard RTSP TCP port).
- **Integration / risks / study notes:** Shared convenience constant for callers building URLs/connections; regenerated file, so edits must happen in generator metadata, not here.

### `Global.cs`
- **Purpose:** Static P/Invoke surface for `gstrtsp-1.0-0.dll` functions (connection creation, auth digest helpers, message/range/url/transport utilities).
- **Important symbols/config:** `RtspConnection*`, `RtspMessageNew*`, `RtspGenerateDigestAuthResponse*`, `RtspRange*`, `RtspTransport*`, `RtspUrlParse`, enum/string conversion helpers (`RtspMethodAsText`, `RtspStatusAsText`, etc.).
- **Dependencies / integration role:** Bridges `Gst.Rtsp` structs/enums with `GLib` marshalling (`StructureToPtrAlloc`, `PtrToStringGFree`, `Opaque.GetOpaque`), enabling managed code to call low-level RTSP C APIs.
- **Risks / study notes:** Heavy manual ownership rules; wrong free strategy can leak or double-free. Includes obsolete/legacy variants and overload duplication with instance APIs in other files.

### `Gst.RtspSharp.RTSPConnectionAcceptCertificateFuncNative.cs`
- **Purpose:** Native/managed callback bridge for TLS certificate-accept hooks on RTSP connections.
- **Important symbols:** `RTSPConnectionAcceptCertificateFuncNative`, `RTSPConnectionAcceptCertificateFuncInvoker`, `RTSPConnectionAcceptCertificateFuncWrapper`.
- **Dependencies / integration role:** Uses `GCHandle`, `GLib.DestroyNotify`, `GLib.Object.GetObject`, and `GLib.ExceptionManager` to safely cross managed/native callback boundaries.
- **Risks / study notes:** Lifetime is subtle (finalizer + destroy notify + optional `PersistUntilCalled`); callback exceptions are converted to unhandled exception flow and false return.

### `IRTSPExtension.cs`
- **Purpose:** Managed interface contract for RTSP extension behavior and matching implementor contract for GInterface adaptation.
- **Important symbols:** `IRTSPExtension` methods (`DetectServer`, `BeforeSend`, `ParseSdp`, etc.), `SendEvent`, and `IRTSPExtensionImplementor`.
- **Dependencies / integration role:** Ties RTSP extension points to `Gst.Rtsp.RTSPMessage`, SDP (`Gst.Sdp`), and stream/caps types for client/server extension logic.
- **Risks / study notes:** Two related interfaces can confuse implementers; event (`SendEvent`) is on adapter-facing interface, not mirrored in implementor method list.

### `RTSPAuthCredential.cs`
- **Purpose:** Managed struct mapping RTSP auth credential native layout.
- **Important symbols:** `Scheme` (`RTSPAuthMethod`), private `_parms` exposed as `parms`, `Authorization`, `GType`.
- **Dependencies / integration role:** Box/unbox support via `GLib.Value`; used by auth-related APIs such as credential free in `Global`.
- **Risks / study notes:** `Equals/GetHashCode` call `.Equals` on potentially null strings; null values can throw `NullReferenceException`.

### `RTSPAuthMethod.cs`
- **Purpose:** Enum for auth scheme selection.
- **Important symbols:** `None`, `Basic`, `Digest`, plus `RTSPAuthMethodGType`.
- **Dependencies / integration role:** Passed into `SetAuth` and credential structs; mapped to native GType.
- **Risks / study notes:** Enum is small and stable; auth security behavior depends on caller/network context, not this wrapper.

### `RTSPAuthParam.cs`
- **Purpose:** Name/value auth parameter struct wrapper.
- **Important symbols:** `Name`, `Value`, `GType`, `New(IntPtr)`.
- **Dependencies / integration role:** Used indirectly via `RTSPAuthCredential.parms`.
- **Risks / study notes:** Same null-sensitive equality/hash pattern as other generated structs.

### `RTSPConnection.cs`
- **Purpose:** Main object-like wrapper (`GLib.Opaque`) for RTSP connection lifecycle, I/O, auth, tunneling, TLS, and socket access.
- **Important symbols/config:** `ConnectUsec`, `Send/Receive/Read/Write*Usec`, `SetAuth`, `SetProxy`, TLS properties (`TlsDatabase`, `TlsInteraction`, `SetTlsValidationFlags`), `AcceptCertificateFunc`, static `Accept/Create/CreateFromSocket`.
- **Dependencies / integration role:** Core bridge between managed code and native RTSP transport/session I/O using GLib sockets/TLS/GObject ownership semantics.
- **Risks / study notes:** Many obsolete timeout APIs coexist with usec versions; callback GCHandle ownership is easy to misuse; duplicate functionality with `Global` static helpers increases API ambiguity.

### `RTSPConnectionAcceptCertificateFunc.cs`
- **Purpose:** Managed delegate signature for TLS certificate acceptance decisions.
- **Important symbols:** `RTSPConnectionAcceptCertificateFunc(GLib.TlsConnection, GLib.TlsCertificate, GLib.TlsCertificateFlags)`.
- **Dependencies / integration role:** Consumed by `RTSPConnection.AcceptCertificateFunc` property and wrapped by native bridge classes.
- **Risks / study notes:** Return value directly affects TLS trust decisions; incorrect implementation can weaken security.

### `RTSPEvent.cs`
- **Purpose:** Bitflag enum for pollable RTSP connection events.
- **Important symbols:** `Read`, `Write`, `[Flags]`, `RTSPEventGType`.
- **Dependencies / integration role:** Used in polling APIs (`Poll*`) on `RTSPConnection`.
- **Risks / study notes:** Small surface; misuse is mostly logical (wrong event masks).

### `RTSPExtensionAdapter.cs`
- **Purpose:** Full GInterface adapter implementing `IRTSPExtension`, wiring native virtual methods/signals to managed implementors.
- **Important symbols:** `GstRTSPExtensionInterface` vtable struct, callback shims (`DetectServer_cb`, etc.), `Initialize`, `GetObject`, `SendEvent`.
- **Dependencies / integration role:** Critical interop glue across GObject type system (`GLib.GType.Register`, interface init handler) and RTSP extension APIs.
- **Risks / study notes:** ABI-sensitive (`class_offset = 2 * IntPtr.Size`); bad assumptions here break callbacks/signals at runtime. Exception path raises unhandled exception then rethrows.

### `RTSPFamily.cs`
- **Purpose:** Address family enum for RTSP URLs.
- **Important symbols:** `None`, `Inet`, `Inet6`.
- **Dependencies / integration role:** Field of `RTSPUrl`.
- **Risks / study notes:** Straightforward mapping; semantics enforced in native URL parsing/connection layers.

### `RTSPHeaderField.cs`
- **Purpose:** Large enum mapping known RTSP header names to IDs.
- **Important symbols:** Standard headers (`Authorization`, `Cseq`, `Transport`, etc.) and vendor/legacy `X*` fields; `Last`.
- **Dependencies / integration role:** Used by `RTSPMessage` add/get/remove header APIs and helper lookups in `Global`.
- **Risks / study notes:** Enum completeness/version sync matters; generated values must stay aligned with native library.

### `RTSPLowerTrans.cs`
- **Purpose:** Bitflag enum for lower transport selection.
- **Important symbols:** `Udp`, `UdpMcast`, `Tcp`, `Http`, `Tls`.
- **Dependencies / integration role:** Used in transport negotiation (`GetTransports`, URL transport flags).
- **Risks / study notes:** Flag combinations allowed; caller must validate combinations against server capability.

### `RTSPMessage.cs`
- **Purpose:** Struct wrapper for RTSP request/response/data messages with header/body parsing and mutation.
- **Important symbols/config:** `Init*`, `Parse*`, `Add/Take/RemoveHeader*`, `Set/Take/StealBodyBuffer`, `MessageType`, `HasBodyBuffer`.
- **Dependencies / integration role:** Central message container used by connection send/receive and extension hooks.
- **Risks / study notes:** Repeated copy-to-native/read-back pattern on a value type is expensive and ownership-sensitive; `Take*` methods transfer ownership semantics that callers must understand.

### `RTSPMethod.cs`
- **Purpose:** Bitflag enum for RTSP/HTTP-like methods.
- **Important symbols:** `Describe`, `Setup`, `Play`, `Teardown`, `Get`, `Post`, etc.
- **Dependencies / integration role:** Used in request initialization/parsing and options conversion helpers.
- **Risks / study notes:** `[Flags]` supports option bitmasks; not every combination is semantically valid as an actual request method.

### `RTSPMsgType.cs`
- **Purpose:** Enum for message kind discrimination.
- **Important symbols:** `Request`, `Response`, `HttpRequest`, `HttpResponse`, `Data`.
- **Dependencies / integration role:** Returned by `RTSPMessage.MessageType`; drives parser/handler branching.
- **Risks / study notes:** Keep sync with native ABI values.

### `RTSPProfile.cs`
- **Purpose:** RTP profile flags used in transport specs.
- **Important symbols:** `Avp`, `Savp`, `Avpf`, `Savpf`.
- **Dependencies / integration role:** Embedded in `RTSPTransport`.
- **Risks / study notes:** Security/RTCP behavior implied by profile choice, but enforced by stack configuration outside this enum.

### `RTSPRange.cs`
- **Purpose:** Basic range struct plus static helpers delegated to native range APIs.
- **Important symbols:** `Min`, `Max`, `Parse`, `ToString`, `GetTimes`, `ConvertUnits`, `Free`.
- **Dependencies / integration role:** Used inside `RTSPTransport` and with `RTSPTimeRange`.
- **Risks / study notes:** API signatures operate mostly on `RTSPTimeRange`, so naming can mislead; ownership around `Free` must match how range was allocated.

### `RTSPRangeUnit.cs`
- **Purpose:** Enum of RTSP range units.
- **Important symbols:** `Smpte`, `Smpte30Drop`, `Smpte25`, `Npt`, `Clock`.
- **Dependencies / integration role:** Used by `RTSPTimeRange` and range conversions.
- **Risks / study notes:** Unit conversion correctness lives in native code; managed layer just forwards.

### `RTSPResult.cs`
- **Purpose:** Native result/error code enum for RTSP operations.
- **Important symbols:** Negative errors (`Eparse`, `Enet`, etc.), `Ok`, `OkRedirect`.
- **Dependencies / integration role:** Return type across nearly all wrappers (`RTSPConnection`, `RTSPMessage`, `RTSPTransport`, etc.).
- **Risks / study notes:** Callers should consistently check non-`Ok` outcomes; error-to-exception mapping is mostly manual except explicit `GException` cases.

### `RTSPState.cs`
- **Purpose:** Session/playback state enum.
- **Important symbols:** `Init`, `Ready`, `Seeking`, `Playing`, `Recording`.
- **Dependencies / integration role:** Used by higher-level stateful RTSP logic (not deeply shown in this subset).
- **Risks / study notes:** Pure data mapping; transition logic is external.

### `RTSPStatusCode.cs`
- **Purpose:** RTSP status code enum (HTTP-like + RTSP-specific codes).
- **Important symbols:** `Ok=200`, auth/client/server errors, RTSP-specific `UnsupportedTransport=461`, etc.
- **Dependencies / integration role:** Used when building/parsing responses and translating status text.
- **Risks / study notes:** Caller should not assume only HTTP-common codes; RTSP extensions present.

### `RTSPTime.cs`
- **Purpose:** Time endpoint representation for RTSP ranges.
- **Important symbols:** `Type` (`RTSPTimeType`), `Seconds`.
- **Dependencies / integration role:** Part of `RTSPTimeRange`.
- **Risks / study notes:** Pointer-type `GType` placeholder indicates mainly ABI transport, not rich managed behavior.

### `RTSPTime2.cs`
- **Purpose:** Secondary time representation (frame/date components) for complex ranges.
- **Important symbols:** `Frames`, `Year`, `Month`, `Day`.
- **Dependencies / integration role:** Included in `RTSPTimeRange` (`Min2`, `Max2`).
- **Risks / study notes:** Semantics depend on chosen `RTSPRangeUnit`; wrapper itself does no validation.

### `RTSPTimeRange.cs`
- **Purpose:** Full RTSP time range struct.
- **Important symbols:** `Unit`, `Min/Max` (`RTSPTime`), `Min2/Max2` (`RTSPTime2`).
- **Dependencies / integration role:** Shared across range parse/convert/get-time APIs.
- **Risks / study notes:** Value-type copies are frequent in wrappers; careful when expecting in-place mutation semantics.

### `RTSPTimeType.cs`
- **Purpose:** Enum for time token interpretation.
- **Important symbols:** `Seconds`, `Now`, `End`, `Frames`, `Utc`.
- **Dependencies / integration role:** Used by `RTSPTime`.
- **Risks / study notes:** Interpretation consistency depends on server/client behavior and range units.

### `RTSPTransMode.cs`
- **Purpose:** Bitflag enum for transport mode family.
- **Important symbols:** `Rtp`, `Rdt`, `Unknown`.
- **Dependencies / integration role:** Used by `RTSPTransport` and transport manager/mime helper APIs.
- **Risks / study notes:** Limited values; extended modes would require generator/native updates.

### `RTSPTransport.cs`
- **Purpose:** Struct wrapper for parsed/constructed `Transport` header parameters plus helper methods.
- **Important symbols/config:** Fields for mode/profile/lower transport, ports/ranges, multicast/TTL/SSRC, `AsText`, `Parse`, `GetMediaType`, `GetManager`.
- **Dependencies / integration role:** Core for negotiation between RTSP control plane and RTP media transport setup.
- **Risks / study notes:** Complex struct with multiple nested ranges and strings; ownership and semantic validity of field combinations are caller responsibility.

### `RTSPUrl.cs`
- **Purpose:** Struct wrapper for RTSP URL decomposition and formatting helpers.
- **Important symbols:** `User/Passwd/Host/Port/Abspath/Query`, `Parse`, `RequestUri`, `GetRequestUriWithControl`, `DecodePathComponents`, `SetPort/GetPort`.
- **Dependencies / integration role:** Input to connection creation and stream selection; used widely in request generation.
- **Risks / study notes:** Contains credentials in plain strings; callers must manage secrecy/logging hygiene.

### `RTSPVersion.cs`
- **Purpose:** Enum for protocol version identifiers.
- **Important symbols:** `Invalid`, `_110`, `_111`, `_220`.
- **Dependencies / integration role:** Used by message parse/response/request APIs.
- **Risks / study notes:** Non-obvious naming (`_110` etc.) reflects numeric encoding; caller should map to human-readable via helper where needed.

### `RTSPWatch.cs`
- **Purpose:** `GLib.Opaque` wrapper for async/main-loop RTSP watch object (queueing, backlog, flush, attach).
- **Important symbols/config:** `Attach`, `SendMessage(s)`, `WriteData`, `SetSendBacklog`, `GetSendBacklog`, `WaitBacklogUsec`, `Flushing`, custom `Unref`.
- **Dependencies / integration role:** Integrates RTSP message I/O with `GLib.MainContext` event loop and backpressure management.
- **Risks / study notes:** Backlog/flush tuning directly impacts latency and memory; ownership via `Owned` + `Unref` must be correct to avoid leaks/use-after-free.

### `RTSPWatchFuncs.cs`
- **Purpose:** Struct mirror for native RTSP watch callback table.
- **Important symbols:** Private callback pointer fields (`_message_received`, `_error_full`, `_tunnel_http_response`, etc.).
- **Dependencies / integration role:** ABI placeholder for callback-based watch integration.
- **Risks / study notes:** Not directly ergonomic in managed code; primarily for interop layout compatibility.

### `SendEventHandler.cs`
- **Purpose:** Signal delegate and args wrapper for RTSP extension `"send"` signal.
- **Important symbols:** `SendEventHandler`, `SendEventArgs` with raw `IntPtr` properties `Object` and `P0`.
- **Dependencies / integration role:** Hooked by `RTSPExtensionAdapter.SendEvent`.
- **Risks / study notes:** Signal args are untyped raw pointers; consumers must know expected native payload types before dereferencing/converting.

