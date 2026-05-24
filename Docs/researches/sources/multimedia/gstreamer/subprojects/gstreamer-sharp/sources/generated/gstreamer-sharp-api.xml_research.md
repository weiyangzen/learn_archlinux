# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml`
Chunk count: 8

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml/chunk-0cb402cf2ec6-00001-of-00008_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml/chunk-0cb402cf2ec6-00002-of-00008_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml/chunk-0cb402cf2ec6-00003-of-00008_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml/chunk-0cb402cf2ec6-00004-of-00008_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml/chunk-0cb402cf2ec6-00005-of-00008_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml/chunk-0cb402cf2ec6-00006-of-00008_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml/chunk-0cb402cf2ec6-00007-of-00008_research.md` |
| 8 | 1835008-2039038 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml/chunk-0cb402cf2ec6-00008-of-00008_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0cb402cf2ec6-00001-of-00008`

## CHUNK `chunk-0cb402cf2ec6-00001-of-00008` — `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml`

### Purpose
This chunk is the start of a generated API metadata file used to build C# bindings for GStreamer (`namespace Gst`, `library="gstreamer-1.0-0.dll"`). It describes enums/flags, callbacks, interfaces, objects, virtual methods, signals, properties, and marshalling metadata.

### Important symbols and configuration
- Top-level config: `parser_version="3"`, namespace `Gst`.
- Large enum/flags surface for core runtime behavior:
  - State/data flow (`State`, `StateChangeReturn`, `FlowReturn`, `PadLinkReturn`, `SeekFlags`, `MessageType`).
  - Scheduling/clocking (`ClockType`, `ClockReturn`, `ClockFlags`, `TaskState`).
  - Negotiation/query/event model (`CapsIntersectMode`, `EventType`, `QueryType`, `PadProbeType`).
- Binding metadata patterns:
  - Ownership and marshalling: `owned="true"`, `pass_as="out"`, `pass_as="ref"`, `allow-none`.
  - Callback lifetime semantics: `closure=`, `destroy=`, `scope="notified"/"async"/"call"`.
  - Version gates on members (`version="1.4"`, `1.20`, `1.28`, etc.).
  - Hidden/deprecated API markers (`hidden="1"`, `deprecated="true"`).
- Key types covered in this chunk:
  - Interfaces: `ChildProxy`, `Preset`, `TagSetter`, `TocSetter`, `URIHandler`.
  - Core objects: `Object`, `Element`, `Pad`, `Bin`, `Bus`, `Clock`, `Allocator`, `BufferPool`.
  - Device/plugin model: `Device`, `DeviceMonitor`, `DeviceProvider`, `DeviceProviderFactory`, `ElementFactory`, `MetaFactory`, `DynamicTypeFactory`.
- Chunk ends mid-definition inside `GstPad` fields/method metadata (partial view).

### Dependencies
- Heavy dependence on GLib/GObject ABI/types (`GType`, `GObject`, `GValue`, `GList`, `GError`, `GMutex`, `GRecMutex`, etc.).
- Depends on native GStreamer C ABI (`gst_*` symbols) and plugin feature system.
- Binding generator depends on this metadata fidelity to emit safe managed interop.

### Integration role
This file is a schema-like source of truth for generated `gstreamer-sharp` bindings. It maps native GStreamer API contracts into managed signatures, including:
- Runtime dispatch of virtual methods/signals.
- Ownership/lifetime behavior for interop.
- Version-conditioned API exposure.

### Risks
- Many `warning: missing glib:type-name` entries suggest incomplete introspection typing; can degrade generated type safety.
- Memory/lifetime hazards from pointer-rich signatures (`Gst*`, `gpointer`, out/ref ownership) if generator/runtime marshalling is wrong.
- Version-gated/deprecated APIs can cause runtime incompatibility if bindings are consumed against older/newer lib versions without checks.
- Alias/overlapping flag values (for example `Skip`/`Trickmode`) require careful semantic handling in managed enums.
- Private/internal fields are present in metadata; consumers must avoid treating ABI-private layout as stable.

### Study notes
- Treat this as generated interop contract data, not hand-maintained API code.
- Prioritize review of:
  - ownership annotations,
  - callback closure/destroy semantics,
  - version/deprecation attributes,
  - `missing glib:type-name` hotspots.
- For debugging binding issues, start from problematic symbol here, then trace to generated C# and finally corresponding `gst_*` native signature.

### Chunk 2: `chunk-0cb402cf2ec6-00002-of-00008`

## Chunk Notes: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml` (bytes 262144–524288)

- **Purpose**
  - This chunk is GIR-like generated binding metadata for **gstreamer-sharp**.
  - It defines C#-exposed wrappers for core GStreamer runtime types: pipeline graph control, plugin/registry discovery, buffer/memory/caps negotiation, events/messages/queries, threading/task pool, and metadata APIs.

- **Important symbols/configuration in this chunk**
  - Object coverage is broad: `GstPipeline`, `GstPlugin`, `GstPluginFeature`, `GstRegistry`, `GstTask`, `GstTaskPool`, `GstStream`, `GstStreamCollection`, `GstSystemClock`, `GstProxyPad`, `GstTracer`, `GstTypeFindFactory`.
  - Data-plane boxed/struct types are heavily represented: `GstBuffer`, `GstBufferList`, `GstMemory`, `GstCaps`, `GstCapsFeatures`, `GstEvent`, `GstMessage`, `GstQuery`, `GstMeta`, `GstMapInfo`, `GstContext`, `GstPromise`, `GstIterator`.
  - Many APIs are version-gated (`1.2`, `1.6`, `1.10`, `1.14`, `1.18`, `1.20`, `1.22`, `1.24`, `1.26`, `1.28`), signaling runtime feature drift the binding must honor.
  - XML annotations carry ownership/lifetime semantics (`owned="true"`, `pass_as="out"`, `allow-none`, closures/destroy notifiers) critical for generated marshaling.
  - Repeated `<warning>missing glib:type-name</warning>` markers indicate imperfect introspection typing for several pointer-heavy APIs.

- **Dependencies**
  - Depends on GStreamer core ABI/types and GLib/GObject primitives (`GType`, `GError`, `GList`, `GValue`, `GRecMutex`, `GThread`, `GPollFD`, `GDestroyNotify`).
  - Relies on codegen/runtime binding layer to correctly map callbacks, refcounting, nullable pointers, arrays, and out params.

- **Integration role**
  - Serves as the source-of-truth schema for generated C# API surfaces and P/Invoke interop signatures.
  - Encodes both high-level app APIs (pipeline, bus-like messaging/query/event flow) and low-level zero-copy/media-memory operations.
  - Version attributes and deprecation tags shape conditional availability in generated managed wrappers.

- **Risks**
  - Memory/lifetime bugs are high risk due to dense `owned` transfers, `**` out pointers, and miniobject ref semantics.
  - `missing glib:type-name` warnings may cause weakly typed or incorrect generated bindings in edge paths.
  - Hidden/renamed members (for naming conflicts) can create behavioral mismatch between native docs and managed API expectations.
  - ABI reserved fields and unions suggest binary compatibility constraints; direct field access in bindings is fragile.
  - New ID-string APIs (`GstIdStr`, `*_id_str_*`) and deprecated ID variants can produce mixed-era compatibility issues.

- **Study notes**
  - Prioritize auditing generated wrappers for `GstBuffer`/`GstMemory`/`GstMapInfo`, `GstEvent`/`GstMessage` parse methods, and `GstQuery` allocation APIs.
  - Validate how version-gated members are conditionally emitted and runtime-guarded.
  - Cross-check places with `missing glib:type-name` against upstream GIR/manual bindings for marshaling correctness.
  - Confirm naming-conflict handling (e.g., signal renames) is documented for managed consumers.

### Chunk 3: `chunk-0cb402cf2ec6-00003-of-00008`

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml` (chunk `0cb402cf2ec6-00003-of-00008`)

**Purpose**
- Generated GStreamer-Sharp API metadata that defines C# bindings for GStreamer core, `Gst.App`, and beginning of `Gst.Audio`.
- Encodes method signatures, ownership semantics, version gates, deprecations, signals, properties, and constants used by the binding generator/runtime interop layer.

**Important symbols/configuration in this chunk**
- Core boxed/struct/object coverage: `GstQuery` setters, `GstSample`, `GstSegment`, `GstStructure`, `GstTagList`, `GstToc`, `GstUri`, `GstValueTable`.
- Large static utility surfaces: `GstGlobal`, `GstParse`, `GstDebug`, `GstApplication`, `GstValue`, `GstTag`, `GstUtil`.
- Constant table includes broad runtime constants/tags/element factory class strings and version constants (`VERSION_MAJOR/MINOR/MICRO/NANO`).
- `Gst.App` namespace introduces `AppSink`/`AppSrc`, callback structs/simple-callback boxed types, signals, and queue/backpressure properties (`max-*`, `leaky-type`, `emit-signals`, `drop` deprecation).
- Versioned API evolution markers are pervasive (`version="1.2"... "1.28"`, deprecated APIs and replacements such as `Id*` → `IdStr*`, `Serialize` → `SerializeFull`).

**Dependencies**
- Heavy dependency on GLib/GObject types and containers: `GType`, `GValue`, `GError`, `GList`, `GSList`, `GHashTable`, `GDate`.
- GStreamer object model: `GstMiniObject`, `GstBuffer`, `GstCaps`, `GstMessage`, `GstEvent`, `GstBaseSink`, `GstBaseSrc`, `GstPlugin`.
- Cross-library linkage visible via namespaces/libraries: core `Gst`, `gstapp-1.0-0.dll`, then `gstaudio-1.0-0.dll`.

**Integration role**
- Acts as the contract source for generated managed wrappers, method overload shaping (`out/ref/owned/allow-none`), and runtime availability checks by GStreamer version.
- Bridges plugin/runtime diagnostics and tooling (`Debug*`, `Parse*`, `Util*`) together with media data-plane APIs (`AppSrc`/`AppSink`, `TagList`, `Structure`, `Uri`).

**Risks / sharp edges**
- Many entries show `warning: missing glib:type-name`; binding generation may rely on fallback type mapping and can mis-handle marshalling for complex pointers.
- Ownership annotations are complex and easy to misuse (`owned="true"`, `pass_as="out/ref"`, `allow-none`), especially in `Take/Replace` patterns and callback lifetimes (`scope="async/notified"` + destroy notify).
- API duplication across classes (`Global`, `Tag`, `Util`) can cause confusing call sites and inconsistent abstraction choice.
- Signal/method name collisions already forced renames (`*Event`), which can surprise users expecting canonical GStreamer signal names.
- Mixed deprecated/new APIs in same surface raises compatibility debt if callers ignore `version`/`deprecated-version`.

**Study notes**
- Prioritize `AppSrc`/`AppSink` flow-control semantics (queue limits, leak policy, blocking, EOS behavior, callback vs signal mode).
- Track new `GstStructure` 1.26+ `IdStr` APIs and deprecated `Id` paths for forward-compatible codegen.
- Review `GstUri` object methods vs older utility-style URI helpers to avoid duplicate wrapper generation.
- Validate marshalling tests for `GList`/`GHashTable` returns and callback destroy-notify behavior.

### Chunk 4: `chunk-0cb402cf2ec6-00004-of-00008`

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml` (chunk `00004/00008`)

- **Purpose**
  - Generated API metadata for `gstreamer-sharp` bindings, mapping GStreamer C APIs (mainly `Gst.Audio` plus start of `Gst.Base`) into managed wrapper definitions.
  - Describes object hierarchy, virtual methods, callbacks, ownership/marshalling hints, properties/signals, and version gating.

- **Important symbols/configuration in this chunk**
  - **Audio core/interface types:** `StreamVolume`, `AudioInfo`, `AudioFormatInfo`, `AudioBuffer`, `AudioConverter`, `AudioResampler`, `AudioStreamAlign`, `DsdInfo`.
  - **Audio element base classes:** `AudioBaseSink`, `AudioBaseSrc`, `AudioSink`, `AudioSrc`, `AudioDecoder`, `AudioEncoder`, `AudioFilter`, `AudioAggregator` (+ pad variants), `AudioRingBuffer`, `AudioClock`, `AudioCdSrc`.
  - **Global helper namespace methods:** many `gst_audio_*`, `gst_buffer_add_audio_*`, DSD helpers, channel position/mask helpers.
  - **Constants block:** converter/resampler option keys, default format/rate/channels, format lists, DSD constants.
  - **Start of `Gst.Base` namespace:** enums/callbacks and major base classes like `Adapter`, `Aggregator`, `AggregatorPad`, `BaseParse`, `BaseSink`, `BaseSrc`, `BaseTransform`, `CollectPads`, `DataQueue`, `PushSrc`.
  - **Binding metadata patterns:** `version`, `deprecated`, `hidden`, `construct-only`, `defaultconstructoraccess="protected"`, `owned="true"`, `pass_as="out/ref"`, callback `closure/destroy/scope`, array length index mapping.

- **Dependencies**
  - Strong coupling to GStreamer/GLib type system: `GstBuffer`, `GstCaps`, `GstEvent`, `GstQuery`, `GstSegment`, `GstMeta`, `GType`, `GObject`, `GRecMutex`, etc.
  - Cross-namespace inheritance relies on `Gst.Base`/core classes (`GstElement`, `GstPad`, `GstObject`, `GstSystemClock`).
  - Library mapping visible (`gstbase-1.0-0.dll`), with version-conditioned API surface.

- **Integration role**
  - Serves as source-of-truth input to binding/code generation; determines produced C# signatures, inheritance, overridable virtuals, and runtime marshaling behavior.
  - Enables managed subclassing of base classes (`AudioDecoder`, `AudioEncoder`, `BaseTransform`, `Aggregator`, etc.) and interop for callbacks/signals/properties.

- **Risks**
  - Numerous `<warning>missing glib:type-name</warning>` entries indicate imperfect introspection metadata; potential for incorrect generated type mappings.
  - Heavy use of manual ownership annotations (`owned`, `pass_as`, callbacks with `destroy_notify`) creates memory-lifetime/marshalling risk if generator/runtime handling is wrong.
  - `hidden="true"` and opaque/private structs may expose partial or intentionally restricted API, causing confusion in managed surface.
  - Version-tagged members (`1.6` through `1.28` here) require runtime feature checks; mismatch with installed GStreamer can break calls.
  - Deprecated entries still present; consumers may accidentally use stale APIs.

- **Study notes**
  - Track class hierarchies and virtual-method contracts first (`Audio*` and `Base*` families).
  - Verify marshaling-critical signatures: double pointers, arrays with `array_length_param_index`, and callback scope/closure/destroy semantics.
  - Build a version matrix for methods/properties used in your code to avoid runtime incompatibility.
  - This chunk ends mid-definition (`BaseParseFrame.Copy`), so final behavior details for surrounding types must be confirmed in later chunks.

### Chunk 5: `chunk-0cb402cf2ec6-00005-of-00008`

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

### Chunk 6: `chunk-0cb402cf2ec6-00006-of-00008`

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml` (CHUNK `00006/00008`)

### Purpose
This chunk is generated API metadata for gstreamer-sharp bindings, mapping native GStreamer C APIs to .NET-facing types/signatures. It mainly covers `Gst.Rtsp`, `Gst.Sdp`, `Gst.Tags`, and early `Gst.Video`.

### Important symbols/configuration in this chunk
- RTSP protocol surface:
  - Enums: `RTSPHeaderField`, `RTSPStatusCode`, `RTSPMethod` (flags), `RTSPLowerTrans` (flags), `RTSPResult`, etc.
  - Core types: `RTSPConnection`, `RTSPMessage`, `RTSPTransport`, `RTSPUrl`, `RTSPWatch`, `RTSPExtension`.
  - Utility/global wrappers (`GstRtspGlobal`) duplicate many static/constructor-like native calls.
- SDP/MIKEY surface:
  - MIKEY enums and payload/message structs (`MIKEYMessage`, `MIKEYPayload*`).
  - SDP builders/parsers (`SDPMedia`, `SDPMessage`, `SDPAttribute`, `SDPConnection`, etc.).
  - Constants namespace (`MIKEY_VERSION`, SDP bandwidth type literals).
- Tags surface:
  - `TagDemux`, `TagMux`, `TagXmpWriter`, tag constants and license/image enums.
- Video surface (partial):
  - Very large enum/flag coverage (`VideoFormat`, color/transfer/interlace/multiview/navigation enums).
  - Interfaces: `Navigation`, `VideoOverlay`, `VideoOrientation`, `ColorBalance`.
  - `VideoAggregator` starts here; chunk ends mid-definition (`VideoAggregatorConvertPadClass` truncated).

Metadata patterns relevant to binding behavior:
- `version`, `deprecated`, `deprecated-version`
- ownership/marshalling annotations: `owned="true"`, `pass_as="out"`, array metadata
- hidden/shared methods and constructors
- many `<warning>missing glib:type-name</warning>` markers

### Dependencies
- Heavy dependency on GLib/GObject/GIO (`GType`, `GError`, `GSocket`, `GTls*`, `GCancellable`, `GMainContext`).
- GStreamer core/media types (`GstBuffer`, `GstCaps`, `GstStructure`, `GstEvent`, `GstMessage`, `GstQuery`, `GstMiniObject`).
- RTSP/SDP/Tag/Video subsystem C APIs exported from corresponding `*.dll` namespaces.

### Integration role
This file is authoritative input for generated C# interop signatures. It defines:
- what becomes enums/flags/interfaces/classes/boxed types,
- method availability by GStreamer version,
- deprecation migration path (notably RTSP `GTimeVal*` -> `*_usec` APIs),
- memory ownership contracts used by managed wrappers.

### Risks and sharp edges
- Frequent `missing glib:type-name` warnings indicate weaker introspection fidelity; likely marshalling/manual wrapper edge cases.
- Naming normalization artifacts (`RTSPVersion` members like `_110`, `_111`, `_220`) can reduce API clarity.
- Duplicate entry points (type methods plus `Global` wrappers) may cause confusion in higher-level API design.
- Ownership-sensitive APIs (`Take*`, `Steal*`, out double/triple pointers, arrays) are leak/double-free prone if wrapper logic is wrong.
- Aliased/overlapping flag values (`TopField`/`BottomField` patterns) require careful semantic handling.
- Chunk is partial; some class/interface definitions are incomplete at boundary.

### Study notes
- Prioritize reviewing generator handling for:
  - `owned/pass_as` rules,
  - hidden methods,
  - deprecated replacements,
  - array length/index metadata.
- For RTSP and SDP, map which methods are safe/high-level vs low-level ownership-heavy.
- For `Gst.Video`, use this as enum/flags reference but confirm final class completeness in next chunk due to truncation.

### Chunk 7: `chunk-0cb402cf2ec6-00007-of-00008`

## CHUNK Notes — `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml` (chunk `00007/00008`)

### Purpose
This chunk is autogenerated binding metadata for **GStreamer Sharp**. It maps C/GObject APIs to C#-consumable types/signatures, mainly for `Gst.Video` (and beginning of `Gst.WebRTC`) with methods, virtual methods, properties, structs/boxed types, constants, ownership rules, and version guards.

### Important symbols and configuration
- Core video element/object bindings:
  - `VideoDecoder`, `VideoEncoder`, `VideoFilter`, `VideoSink`, `VideoBufferPool`, `VideoDmabufPool`.
  - Pad types for aggregation: `VideoAggregatorPad`, `VideoAggregatorConvertPad`, `VideoAggregatorParallelConvertPad`.
- Core boxed/struct data models:
  - `VideoInfo`, `VideoInfoDmaDrm`, `VideoFrame`, `VideoCodecFrame`, `VideoCodecState`, `VideoFormatInfo`.
  - Many meta structs: `VideoMeta`, `VideoCropMeta`, `VideoOverlayCompositionMeta`, `VideoTimeCodeMeta`, `VideoHDRMeta`, `VideoSEIUserDataUnregisteredMeta`, etc.
- Global/static API surface (`GstVideoGlobal`):
  - Buffer meta add/get helpers (`gst_buffer_add_*`, `gst_buffer_get_*`).
  - Format/colorimetry/timing conversion helpers.
  - Navigation event/message/query builders/parsers.
  - Force-key-unit and still-frame event helpers.
- Constants block (`GstVideoConstants`):
  - Buffer pool/caps feature strings.
  - Converter/resampler option keys (`VIDEO_CONVERTER_OPT_*`, `VIDEO_RESAMPLER_OPT_*`).
  - Format/capability constants, DMA-DRM helpers, HDR limits.
- Version gating is pervasive (`version="1.20"`, `1.24`, `1.30`, etc.), indicating generated API availability by GStreamer release.

### Dependencies
- Heavy dependency on GStreamer core and video subsystems:
  - `GstBuffer`, `GstCaps`, `GstEvent`, `GstQuery`, `GstMessage`, `GstMeta`, `GstStructure`, `GstTagList`, `GstSample`.
- GLib/GObject types and conventions:
  - `GType`, `GDateTime`, `GError`, `GValue`, callbacks/closures, `GList`.
- Cross-namespace coupling starts at end of chunk:
  - `Gst.WebRTC` enums and objects (`WebRTCDataChannel`, `WebRTCICE`, etc.) appear, showing same file spans multiple plugin libraries.

### Integration role
This XML is a **codegen contract** between GObject introspection-like metadata and generated C# bindings. Consumers are generator tooling and resulting managed wrappers, not hand-written runtime code. Correctness here directly affects managed API shape, marshalling, ownership/disposal behavior, and runtime safety.

### Risks and sharp edges
- Repeated `<warning>missing glib:type-name</warning>` indicates incomplete typing metadata; this can degrade generator precision or require manual overrides.
- Many pointer/owned annotations (`owned="true"`, `pass_as="out"`, callback closures) are memory-management critical; mismatches can cause leaks/UAF in bindings.
- API churn risk via versioned symbols and deprecations (e.g., old `send_*` methods/signals in WebRTC data channel, deprecated video helpers).
- Chunk is partial and truncated at end (`SetLocalCredentials` parameter list cut), so symbol completeness cannot be validated from this segment alone.
- Minor metadata oddities are present (e.g., version strings with trailing dot like `1.16.`), worth checking generator tolerance.

### Study notes
- Best way to read this chunk is by clusters:
  1. `VideoDecoder`/`VideoEncoder` lifecycle + frame/state ownership.
  2. `VideoInfo`/`VideoFrame` mapping and alignment APIs.
  3. Meta API families (`*_meta_api_get_type`, `*_meta_get_info`, `gst_buffer_add_*`).
  4. Global conversion/colorimetry/format helpers and constants driving pipeline negotiation.
  5. WebRTC section transition (enum surfaces first, then object APIs/signals).

### Chunk 8: `chunk-0cb402cf2ec6-00008-of-00008`

### Chunk Notes: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml` (chunk `0cb402cf2ec6-00008-of-00008`)

**Purpose**
- This chunk is generated API metadata (GObject-introspection-style XML) used to build C# bindings for late-file namespaces: `Gst.WebRTC` and `Gst.RtspServer`.
- It encodes callable surface (methods/virtuals/signals/properties/fields), version gates, ownership, nullability, and callback marshalling rules.

**Important symbols / configuration**
- **WebRTC ICE layer**: `GstWebRTCICE`, `GstWebRTCICEStream`, `GstWebRTCICETransport`, candidate structs (`GstWebRTCICECandidate`, `...Pair`, `...Stats`), session description (`GstWebRTCSessionDescription`).
- **RTSP server stack**: `GstRTSPServer`, `GstRTSPClient`, `GstRTSPMedia`, `GstRTSPMediaFactory`, `GstRTSPMountPoints`, `GstRTSPSession`, `GstRTSPStream`, `GstRTSPStreamTransport`, `GstRTSPThreadPool`, plus ONVIF subclasses.
- **Config-heavy properties**: transport/protocol/profile settings, latency/buffer/TTL, auth/TLS setup, session timeout/max sessions, multicast and retransmission knobs.
- **Version/deprecation markers**: many APIs gated (`1.6`..`1.28`), e.g. `GetSelectedPair` deprecated in `1.28`.
- **Binding warnings embedded**: repeated `<warning>missing glib:type-name</warning>`, plus renamed signal (`send-message` -> `SendMessageEvent`).

**Dependencies**
- Core GStreamer + GObject types (`GstObject`, `GstElement`, `GstCaps`, `GstBuffer`, `GstMiniObject`).
- GLib/GIO/networking (`GMainContext`, `GSource`, `GSocket`, `GTls*`, `GError`).
- RTSP/SDP/WebRTC domain structs (`GstRTSPMessage`, `GstRTSPTransport`, `GstSDPMessage`, ICE stats/candidates).

**Integration role**
- Defines interop contract consumed by gstreamer-sharp codegen/runtime marshaller.
- Drives managed API shape (class hierarchy, virtual override points, signal events, ownership transfer decisions).
- Supports feature exposure by runtime version via `version=` attributes.

**Risks**
- **Marshalling hazards**: triple pointers/null-terminated arrays (`GstWebRTCICECandidateStats***`), out params, callback closures with destroy notifiers.
- **Type metadata gaps**: missing `glib:type-name` can cause weaker/incorrect binding generation for some pointers.
- **Ownership/refcount errors** likely if `owned="true"` semantics are mishandled.
- **API drift/quirks**: typos like `IsStopOnDisonnect` and signal renames can create surprising managed names and compatibility traps.

**Study notes**
- Map lifecycle flows first:
  - WebRTC: ICE stream/transport creation → candidate gather/add → selected pair/state signals.
  - RTSP: server → client → media factory/media → session/session media → stream/transport.
- Track all `version` and `deprecated-version` tags when validating target GStreamer runtime.
- For binding audits, prioritize entries with warnings + complex pointer signatures + callback closures.
