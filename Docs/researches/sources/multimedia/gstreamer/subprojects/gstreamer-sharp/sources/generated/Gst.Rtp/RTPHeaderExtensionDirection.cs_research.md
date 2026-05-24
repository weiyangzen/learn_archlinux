# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTPHeaderExtensionDirection.cs

Source group: `group-025191-5f4346abea68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/AddExtensionHandler.cs`
- **Purpose:** Defines managed signal delegate/args for RTP header-extension addition events.
- **Important symbols/config:** `AddExtensionHandler`, `AddExtensionArgs.Ext` (`Args[0]` cast to `RTPHeaderExtension`).
- **Dependencies:** `GLib.SignalArgs`, `Gst.Rtp.RTPHeaderExtension`.
- **Integration role:** Used by `RTPBasePayload`/`RTPBaseDepayload` `add-extension` signals.
- **Risks/study notes:** Positional `Args[]` casting is brittle if native signal signature changes; file is generated and should not be manually edited.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/Constants.cs`
- **Purpose:** Exposes RTP/RTCP protocol constants and string identifiers to C#.
- **Important symbols/config:** RTCP limits/masks/versions, RTP header-extension URIs (`RTP_HDREXT_*`), static payload mappings (`RTP_PAYLOAD_*`), max CSRC count.
- **Dependencies:** None beyond namespace usage; pure constant carrier.
- **Integration role:** Shared reference values for packet validation, payload typing, and extension handling.
- **Risks/study notes:** Numeric masks/values must stay aligned with native GStreamer headers; generated constants reduce drift but require regen on upstream changes.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/Global.cs`
- **Purpose:** Static P/Invoke façade for many RTP/RTCP free functions in `gstrtp-1.0-0.dll`.
- **Important symbols/config:** `BufferAddRtpSourceMeta`, `Rtp/RtcpBuffer*` map/new/validate methods, NTP conversions, payload lookup, header-extension list/utilities.
- **Dependencies:** `Gst.Buffer`, `Gst.MetaInfo`, `GLib.Marshaller`, `Gst.Rtp` structs/enums; native DLL ABI.
- **Integration role:** Low-level bridge consumed by higher-level wrappers and application code needing direct RTP/RTCP operations.
- **Risks/study notes:** Heavy manual marshaling (`AllocHGlobal`, arrays, strings); ownership semantics vary (`GetOpaque(..., true/false)`), so leaks/UAF risk if assumptions are wrong.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTCPBuffer.cs`
- **Purpose:** Managed struct wrapper around native `GstRTCPBuffer` mapping/editing operations.
- **Important symbols/config:** `Buffer`, `MapInfo`, `AddPacket`, `GetFirstPacket`, `PacketCount`, `Unmap`, static `Map/New/Validate*`.
- **Dependencies:** `Gst.Buffer`, `Gst.MapInfo`, `RTCPPacket`, native `gst_rtcp_buffer_*`.
- **Integration role:** Stateful RTCP packet container for reading/writing compound RTCP buffers.
- **Risks/study notes:** Instance methods copy struct to unmanaged memory, call native, then read back; incorrect copy/update semantics can silently desync state.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTCPFBType.cs`
- **Purpose:** Enum for RTCP feedback subtype values (RTPFB/PSFB).
- **Important symbols/config:** Aliased values (`RtpfbTypeNack` and `PsfbTypePli` both `1`, etc.); GType resolver class.
- **Dependencies:** GLib type system (`gst_rtcpfb_type_get_type`).
- **Integration role:** Used by `RTCPPacket.FbGetType/FbSetType`.
- **Risks/study notes:** Shared numeric values across different RTCP packet classes require contextual interpretation.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTCPPacket.cs`
- **Purpose:** Large managed struct wrapper for RTCP packet-level parsing/mutation APIs.
- **Important symbols/config:** APP/BYE/RB/FB/SR/SDES/XR getters/setters, navigation (`MoveToNext`, `Remove`), type access (`GType`), offsets/internal fields.
- **Dependencies:** `RTCPBuffer`, enums (`RTCPType`, `RTCPFBType`, `RTCPSDESType`, `RTCPXRType`), native `gst_rtcp_packet_*`.
- **Integration role:** Core API for building/inspecting RTCP control content in pipelines.
- **Risks/study notes:** Many methods pass value params where native APIs often expect output pointers (XR methods look especially suspicious); this area merits targeted native-signature verification tests.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTCPSDESType.cs`
- **Purpose:** Enum of SDES item types.
- **Important symbols/config:** Standard fields (`Cname`, `Name`, `Email`, etc.) plus newer IDs (`RtpStreamId`, `Mid`).
- **Dependencies:** GLib type registration via `gst_rtcpsdes_type_get_type`.
- **Integration role:** Used when adding/iterating SDES entries from `RTCPPacket`.
- **Risks/study notes:** Correct interpretation depends on RTCP SDES packet context and item encoding length rules.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTCPType.cs`
- **Purpose:** Enum for RTCP packet types.
- **Important symbols/config:** `Sr=200`, `Rr=201`, `Sdes=202`, `Bye=203`, `App=204`, `Rtpfb/Psfb/Xr`.
- **Dependencies:** GLib type getter.
- **Integration role:** Packet discrimination in `RTCPPacket` and control-flow logic in depayloaders/sessions.
- **Risks/study notes:** Numeric protocol constants are stable, but behavior changes happen in native handlers, not here.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTCPXRType.cs`
- **Purpose:** Enum for RTCP XR block types.
- **Important symbols/config:** `Lrle`, `Drle`, `Prt`, `Rrt`, `Dlrr`, `Ssumm`, `VoipMetrics`.
- **Dependencies:** GLib type getter (`gst_rtcpxr_type_get_type`).
- **Integration role:** Used by `RTCPPacket.XrGetBlockType`.
- **Risks/study notes:** XR APIs are extensive and easy to misbind; validate mapping against upstream C headers.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTPBaseAudioPayload.cs`
- **Purpose:** Base class wrapper for audio RTP payloaders, extending `RTPBasePayload`.
- **Important symbols/config:** Properties/fields (`BufferList`, `BaseTs`, `FrameSize`, `FrameDuration`, `SampleSize`), methods `Push`, `Flush`, frame/sample mode setters.
- **Dependencies:** `RTPBasePayload`, `Gst.Base.Adapter`, GLib ABI metadata/field offsets.
- **Integration role:** Provides managed customization/control for audio payloader subclasses.
- **Risks/study notes:** Direct field-offset access (`abi_info.GetFieldOffset`) is ABI-sensitive; version mismatch can break reads silently.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTPBaseDepayload.cs`
- **Purpose:** Base depayloader wrapper with properties, extension signals, and virtual method hooks.
- **Important symbols/config:** Properties (`auto-header-extension`, `max-reorder`, `source-info`, `stats`), virtuals (`SetCaps`, `Process`, `PacketLost`, `HandleEvent`, `ProcessRtpPacket`), extension signal chain.
- **Dependencies:** `Gst.Element`, `Gst.Pad`, `Gst.Event`, `Gst.Buffer`, `RTPBuffer`, GLib signal/vfunc machinery.
- **Integration role:** Main managed extension point for implementing RTP depayloaders.
- **Risks/study notes:** Vfunc pointer overriding and delegate lifetime are critical; wrong class ABI offsets can crash runtime.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTPBasePayload.cs`
- **Purpose:** Base payloader wrapper with RTP timing/packetization properties and vfunc hooks.
- **Important symbols/config:** Properties (`pt`, `ssrc`, `mtu`, `max/min-ptime`, `seqnum-offset`, extension/source-info flags), virtuals (`GetCaps`, `SetCaps`, `HandleBuffer`, `SinkEvent`, `SrcEvent`, `Query`), `SetOptions`, `Push/PushList`.
- **Dependencies:** `Gst.Element`, pads/events/queries/caps, GLib class ABI/vfunc overriding.
- **Integration role:** Primary base for RTP payload elements and subclass-specific packetization logic.
- **Risks/study notes:** Mixed managed/native ownership (`Owned`, `OwnedCopy`) must be respected; incorrect subclass overrides may bypass native chain behavior.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTPBuffer.cs`
- **Purpose:** Managed struct for RTP packet header/payload access and mutation.
- **Important symbols/config:** Header fields (`Version`, `Padding`, `Extension`, `Marker`, `PayloadType`, `Seq`, `Timestamp`, `Ssrc`), CSRC/extension APIs, static map/new/calc helpers.
- **Dependencies:** `Gst.Buffer`, `Gst.MapInfo`, `GLib.Bytes`, native `gst_rtp_buffer_*`.
- **Integration role:** Core packet-level utility used by payloaders/depayloaders and RTP tooling.
- **Risks/study notes:** Struct contains arrays/map info and is repeatedly marshaled by value; deep-copy assumptions and equality/hash behavior (`Array.Equals`) are weak for structural comparisons.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTPBufferFlags.cs`
- **Purpose:** Enum for RTP-related buffer flags.
- **Important symbols/config:** `Retransmission`, `Redundant`, `Last`.
- **Dependencies:** GLib type getter.
- **Integration role:** Flag-based metadata handling in RTP pipelines.
- **Risks/study notes:** Values are bitflags but sparse/high-bit; code should avoid assuming contiguous small integers.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTPBufferMapFlags.cs`
- **Purpose:** Enum for RTP buffer map behavior flags.
- **Important symbols/config:** `SkipPadding`, `Last`.
- **Dependencies:** GLib type getter.
- **Integration role:** Used with RTP map operations when controlling how mapped payload is interpreted.
- **Risks/study notes:** Interacts with generic `Gst.MapFlags`; call sites must combine correctly.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTPHeaderExtension.cs`
- **Purpose:** Wrapper/extension point for RTP header extension elements.
- **Important symbols/config:** Vfuncs (`get_supported_flags`, `get_max_size`, `write`, `read`, caps/attribute sync), properties (`Direction`, `Id`, `Uri`, `SupportedFlags`), factory `CreateFromUri`.
- **Dependencies:** `Gst.Element`, `Gst.Caps`, `Gst.Buffer`, header-extension enums, GLib ABI/vfunc machinery.
- **Integration role:** Pluggable mechanism for encoding/decoding RTP header extensions and negotiating SDP/caps attributes.
- **Risks/study notes:** Class-level URI setter binding (`gst_rtp_header_extension_class_set_uri`) appears global/class-scoped, not instance-scoped; verify intended usage before runtime mutation.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTPHeaderExtensionDirection.cs`
- **Purpose:** Directionality enum for RTP header extension negotiation/use.
- **Important symbols/config:** `Inactive`, `Sendonly`, `Recvonly`, `Sendrecv`, `Inherited`.
- **Dependencies:** GLib type getter.
- **Integration role:** Used in extension configuration and attribute parsing.
- **Risks/study notes:** Marked `[Flags]`; `Sendrecv=3` is combined value, so bitwise handling is intentional.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTPHeaderExtensionFlags.cs`
- **Purpose:** Enum indicating supported header extension wire formats.
- **Important symbols/config:** `OneByte`, `TwoByte`.
- **Dependencies:** GLib type getter.
- **Integration role:** Guides read/write path selection in `RTPHeaderExtension`.
- **Risks/study notes:** Not all extensions support both formats; callers should check `SupportedFlags`.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTPPayload.cs`
- **Purpose:** Enum of static RTP payload type IDs.
- **Important symbols/config:** Classic AVP assignments (`PCMU`, `GSM`, `H261`, etc.).
- **Dependencies:** GLib type getter.
- **Integration role:** Human-readable payload type constants for legacy/static PT mapping.
- **Risks/study notes:** Dynamic payload range is intentionally absent here; use runtime payload info lookup for dynamic codecs.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTPPayloadInfo.cs`
- **Purpose:** Struct wrapper for payload metadata records (PT/media/encoding/clock rate/bitrate).
- **Important symbols/config:** Fields `PayloadType`, `Media`, `EncodingName`, `ClockRate`, `EncodingParameters`, `Bitrate`; static lookups `ForName`, `ForPt`.
- **Dependencies:** Native `gst_rtp_payload_info_for_*`, GLib string marshaling.
- **Integration role:** Utility for translating between PT and codec descriptors.
- **Risks/study notes:** Contains managed `string` fields inside marshaled struct; correctness depends on generator/native ABI agreement.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTPProfile.cs`
- **Purpose:** Enum for RTP profile families.
- **Important symbols/config:** `Avp`, `Savp`, `Avpf`, `Savpf`.
- **Dependencies:** GLib type getter.
- **Integration role:** Profile selection/labeling in RTP session/pipeline setup.
- **Risks/study notes:** Enum alone does not enforce crypto/feedback behavior; actual enforcement is elsewhere in pipeline configuration.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RTPSourceMeta.cs`
- **Purpose:** Struct wrapper for RTP source metadata attached to `Gst.Buffer`.
- **Important symbols/config:** `Ssrc`, `SsrcValid`, fixed-size `Csrc[15]`, `CsrcCount`, methods `SetSsrc`, `AppendCsrc`, `SourceCount`, static `Info`.
- **Dependencies:** `Gst.Meta`, `Gst.MetaInfo`, native `gst_rtp_source_meta_*`.
- **Integration role:** Carries contributing/source identifiers through pipeline buffers.
- **Risks/study notes:** CSRC count must respect fixed-size 15 limit; wrapper does not visibly enforce bounds beyond native return value.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Rtp/RequestExtensionHandler.cs`
- **Purpose:** Delegate/args wrapper for requesting RTP header extensions by ID/URI.
- **Important symbols/config:** `RequestExtensionHandler`, `RequestExtensionArgs.ExtId`, `RequestExtensionArgs.ExtUri`.
- **Dependencies:** `GLib.SignalArgs`.
- **Integration role:** Used by base payload/depayload classes to resolve extension instances dynamically.
- **Risks/study notes:** Like other signal args wrappers, relies on positional `Args[]` casting and generator staying in sync with native signal signatures.

