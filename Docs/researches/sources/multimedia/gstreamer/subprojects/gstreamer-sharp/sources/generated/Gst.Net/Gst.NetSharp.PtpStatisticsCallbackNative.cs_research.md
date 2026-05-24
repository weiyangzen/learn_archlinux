# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Net/Gst.NetSharp.PtpStatisticsCallbackNative.cs

Source group: `group-025189-051c88a9fb6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Net/Constants.cs`
- Purpose: Generated constant surface for `Gst.Net` values used by managed callers.
- Important symbols/configuration: `NET_TIME_PACKET_SIZE=16`, `PTP_CLOCK_ID_NONE=ulong.MaxValue`, and PTP statistics event-name strings.
- Dependencies: No runtime calls; depends on naming parity with native GStreamer `gstnet`.
- Integration role: Centralizes magic numbers/string identifiers for other managed wrappers and app code.
- Risks: If native constants/events change, generated values can drift until bindings are regenerated.
- Study notes: Treat this as authoritative for wrapper-layer constants, not a place for manual edits.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Net/Global.cs`
- Purpose: Static P/Invoke bridge exposing `gstnet-1.0-0.dll` functions to C#.
- Important symbols/configuration: Buffer meta add/get helpers, `PtpInit/PtpInitFull/PtpDeinit`, `PtpIsSupported`, `NetTimePacketReceive`, `NetUtilsSetSocketTos`, callback add/remove.
- Dependencies: `gstnet-1.0-0.dll`, GLib marshalling (`StringArrayToStrvPtr`, `StrFreeV`), `GCHandle`, `GLib.GException`.
- Integration role: Main entry point for procedural network/PTP operations outside GObject instance methods.
- Risks: Lifetime/ownership errors at managed-native boundary, callback retention complexity, null-handle behavior, and runtime DLL availability.
- Study notes: Trace callback registration path with `Gst.NetSharp.PtpStatisticsCallbackWrapper`; verify all add/remove pairs in callers.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Net/Gst.NetSharp.PtpStatisticsCallbackNative.cs`
- Purpose: Delegate bridge layer converting native PTP statistics callbacks into managed delegates.
- Important symbols/configuration: `PtpStatisticsCallbackNative`, `PtpStatisticsCallbackInvoker`, `PtpStatisticsCallbackWrapper`, `PersistUntilCalled`.
- Dependencies: `System.Runtime.InteropServices`, `GCHandle`, `GLib.DestroyNotify`, `GLib.ExceptionManager`, `GLib.Opaque`.
- Integration role: Plumbing used by `Global.PtpStatisticsCallbackAdd` for safe callback dispatch.
- Risks: GC/lifetime bugs if wrapper retention is wrong; exception handling suppresses native crashes but can hide repeated callback failures.
- Study notes: Confirm whether `PersistUntilCalled` is actually used in this binding path; inspect for potential retained handle leaks.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Net/NetAddressMeta.cs`
- Purpose: Managed struct wrapper for GStreamer buffer net-address metadata.
- Important symbols/configuration: `Meta`, `Addr` (`GLib.SocketAddress`), `Info`, `New(IntPtr)`, `Zero`.
- Dependencies: `gst_net_address_meta_get_info`, `Marshal.PtrToStructure`, GLib object lookup.
- Integration role: Enables reading/writing source/destination socket address metadata on buffers.
- Risks: `Equals/GetHashCode` call `Addr.Equals`/`Addr.GetHashCode` without null guards; potential NRE for zero/default structs.
- Study notes: Use `Zero`/`New` carefully and treat struct values as snapshots of native memory.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Net/NetClientClock.cs`
- Purpose: GObject wrapper for network-synchronized client clock (`Gst.SystemClock` subclass).
- Important symbols/configuration: ctor `gst_net_client_clock_new`, properties (`address`, `port`, `base-time`, `qos-dscp`, `round-trip-limit`, `minimum-update-interval`, `internal-clock`, `bus`), static `Deinit`.
- Dependencies: `gstnet-1.0-0.dll`, GLib property system, object manager initialization, ABI metadata (`AbiStruct`).
- Integration role: Client-side network clock source for pipeline synchronization.
- Risks: Misconfigured network parameters degrade sync quality; static deinit misuse may affect process-wide clock subsystem state.
- Study notes: Distinguish ctor path for subclassing (`CreateNativeObject`) vs direct native creation.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Net/NetControlMessageMeta.cs`
- Purpose: Managed struct wrapper for socket control-message metadata on buffers.
- Important symbols/configuration: `Message` (`GLib.SocketControlMessage`), `Meta`, `Info`, `New(IntPtr)`, `Zero`.
- Dependencies: `gst_net_control_message_meta_get_info`, marshalling/object retrieval.
- Integration role: Carries ancillary control data between socket I/O and pipeline buffer processing.
- Risks: Same null-safety issue as `NetAddressMeta` in `Equals/GetHashCode` (`Message` may be null).
- Study notes: Compare usage with `BufferAddNetControlMessageMeta`/`BufferGet...` flow in `Global.cs`.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Net/NetTimePacket.cs`
- Purpose: Struct wrapper for simple network time packet exchange.
- Important symbols/configuration: fields `LocalTime`/`RemoteTime`, ctor helpers (`New(byte[])`), `Send`, `Receive`, GType conversions.
- Dependencies: `gst_net_time_packet_new/send/receive/get_type`, manual unmanaged allocation/free, GLib socket/address and exception conversion.
- Integration role: Low-level packet for clock synchronization or diagnostics over sockets.
- Risks: `Send` alloc/free path is sensitive to struct layout correctness; incorrect buffer size or bad socket/address yields runtime exceptions.
- Study notes: `NET_TIME_PACKET_SIZE` in `Constants.cs` aligns with `[SizeConst=16]` marshalling contract.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Net/NetTimeProvider.cs`
- Purpose: Wrapper for network time provider object exposing a local clock over network.
- Important symbols/configuration: ctor `gst_net_time_provider_new(clock,address,port)`, properties (`active`, `address`, `clock`, `port`, `qos-dscp`), `GLib.IInitable.Init`.
- Dependencies: `gstnet-1.0-0.dll`, `gio-2.0-0.dll` (`g_initable_init`), GLib property and ABI metadata systems.
- Integration role: Server/provider counterpart to `NetClientClock`, publishing time to remote clients.
- Risks: Initialization errors surface as `GLib.GException`; network binding/address issues are runtime-only failures.
- Study notes: Since it implements `IInitable`, validate init sequencing in consuming code, especially with cancellables.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Net/PtpClock.cs`
- Purpose: Wrapper for PTP-backed system clock object.
- Important symbols/configuration: ctor `gst_ptp_clock_new(name,domain)`, read-only properties `domain`, `grandmaster-clock-id`, `master-clock-id`, `internal-clock`.
- Dependencies: `gstnet-1.0-0.dll`, GLib property/GType system, object manager, ABI metadata.
- Integration role: Per-domain PTP clock object used after global PTP subsystem init.
- Risks: Requires global PTP support/init state from `Global` APIs; mismatch can produce nonfunctional clocks.
- Study notes: Investigate expected call order: `PtpIsSupported` -> `PtpInit/PtpInitFull` -> `new PtpClock(...)`.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Net/PtpStatisticsCallback.cs`
- Purpose: Public managed delegate definition for PTP statistics callbacks.
- Important symbols/configuration: `delegate bool PtpStatisticsCallback(byte domain, Gst.Structure stats)`.
- Dependencies: `Gst.Structure`; wired to native callback wrapper in `Gst.NetSharp`.
- Integration role: Consumer-facing callback contract used by `Global.PtpStatisticsCallbackAdd`.
- Risks: `stats` may be null depending on native input; callers must be defensive.
- Study notes: Return value semantics are native-driven; verify upstream docs before using callback return to control flow.

