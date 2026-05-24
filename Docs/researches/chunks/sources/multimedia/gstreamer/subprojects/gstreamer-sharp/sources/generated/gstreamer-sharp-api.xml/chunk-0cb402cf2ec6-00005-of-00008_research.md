### Chunk Notes: [gstreamer-sharp-api.xml](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml) (`chunk-0cb402cf2ec6-00005-of-00008`)

**Purpose**
- This chunk is generated binding metadata mapping native GStreamer C APIs to C# (gstreamer-sharp), covering namespaces around `Gst.Base`, `Gst.Controller`, `Gst.Net`, `Gst.PbUtils`, `Gst.Rtp`, and start of `Gst.Rtsp`.
- It encodes method signatures, ownership (`owned="true"`), array semantics, version gates, deprecations, properties, signals, and virtual methods needed for managed interop generation.

**Important symbols/configuration**
- Core low-level IO helpers: `GstBitReader`, `GstBitWriter`, `GstByteWriter`, `GstByteReader`.
- Typefinding and base helpers: `gst_type_find_helper*`, `FlowCombiner`, base constants/flags.
- Controller automation: `GstTimedValueControlSource`, `InterpolationControlSource`, `LFOControlSource`, `DirectControlBinding`, `ControlPoint` and related signals.
- Net time sync stack: `GstNetClientClock`, `GstNetTimeProvider`, `GstPtpClock`, `GstNetTimePacket`, PTP init/stat callbacks.
- PbUtils media introspection/encoding: `GstDiscoverer*`, `GstEncodingProfile/Target*`, install-plugin APIs, codec utils (AAC/H264/H265/H266/AV1/VPx/Opus).
- RTP/RTCP framework: `GstRTPBasePayload`, `GstRTPBaseDepayload`, `GstRTPHeaderExtension`, `GstRTPBuffer`, `GstRTCPBuffer`, `GstRTCPPacket`, payload/RTCP enums and constants.
- Heavy use of `version="..."` and `deprecated="true"` indicates multi-version surface management.

**Dependencies**
- Native libraries declared per namespace (`gstcontroller-1.0-0.dll`, `gstnet-1.0-0.dll`, `gstpbutils-1.0-0.dll`, `gstrtp-1.0-0.dll`, `gstrtsp-1.0-0.dll`).
- Strong coupling to GLib/GObject and GStreamer core types: `GstBuffer`, `GstCaps`, `GstStructure`, `GList/GSList`, `GError`, `GSocket*`, `GstPad`, `GstClock`, etc.

**Integration role**
- Acts as an authoritative schema for generated C# bindings: object model shape, callback wiring, ownership transfer rules, and API availability by GStreamer version.
- Serves as the bridge layer between native plugin-base/network/rtp functionality and higher-level .NET code.

**Risks observed in this chunk**
- Many `<warning>missing glib:type-name</warning>` markers on complex types can degrade generated type safety or require manual overrides.
- Complex pointer/array/out combos (`guint8**`, `GList*`, variable-length arrays) increase marshaling and lifetime bug risk.
- Mixed deprecations and new APIs in same surface can create compatibility pitfalls if consumers target multiple runtime versions.
- Naming anomaly: two methods on `RTPHeaderExtension` are both named `SetWantsUpdateNonRtpSrcCaps` but map to different C symbols (`..._set_wants_...` and `..._wants_...`), suggesting potential binding-name collision/typo risk.

**Study notes**
- Prioritize reviewing generated C# around: `GstRTPBuffer`, `GstRTCPPacket`, `GstDiscovererInfo`, `GstEncodingProfile`, and `GstNetTimePacket` because they combine ownership + binary data marshaling.
- Cross-check how generator handles version/deprecated attributes and warning-tagged types.
- Validate method-name uniqueness in emitted C# API for `RTPHeaderExtension` and other overloaded-looking entries.
