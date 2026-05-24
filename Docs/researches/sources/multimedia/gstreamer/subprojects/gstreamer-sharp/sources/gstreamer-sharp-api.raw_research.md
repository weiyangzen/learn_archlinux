# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw`
Chunk count: 8

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw/chunk-d0d7d50ccf38-00001-of-00008_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw/chunk-d0d7d50ccf38-00002-of-00008_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw/chunk-d0d7d50ccf38-00003-of-00008_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw/chunk-d0d7d50ccf38-00004-of-00008_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw/chunk-d0d7d50ccf38-00005-of-00008_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw/chunk-d0d7d50ccf38-00006-of-00008_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw/chunk-d0d7d50ccf38-00007-of-00008_research.md` |
| 8 | 1835008-2035595 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw/chunk-d0d7d50ccf38-00008-of-00008_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d0d7d50ccf38-00001-of-00008`

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw` (Chunk `d0d7d50ccf38-00001-of-00008`)

### Purpose
This is a GIR-style API metadata file for the `Gst` namespace (`library="gstreamer-1.0"`), used to generate/maintain C# bindings (`gstreamer-sharp`).  
This chunk defines a large part of core type surface: enums/flags, callback signatures, interfaces, and foundational objects.

### Important symbols and configuration
- **Enums/flags (broad core coverage)**: state machine (`State`, `StateChange`, `StateChangeReturn`), pad/link/flow (`Pad*`, `FlowReturn`), events/queries/messages (`EventType`, `QueryType`, `MessageType`), seek/segment (`SeekFlags`, `SegmentFlags`), errors (`CoreError`, `ResourceError`, etc.).
- **Version-gated API** is explicit via `version="..."` attributes (e.g., 1.4, 1.6, 1.10, 1.20, 1.28), and **deprecations** are annotated (e.g., `ElementCallAsyncFunc`, `gst_element_call_async`, state name helpers).
- **Ownership/marshalling metadata** is pervasive: `owned="true"`, `pass_as="out"/"ref"`, `allow-none`, closure/destroy indices on callbacks.
- **Key interfaces**: `ChildProxy`, `Preset`, `TagSetter`, `TocSetter`, `URIHandler`.
- **Key objects in this chunk**: `Object`, `Element`, `Pad`, `Bin`, `Bus`, `Clock`, `Allocator`, `BufferPool`, `Device*`, `ElementFactory`, `GhostPad`, etc.
- **Binding-quality warnings in metadata**: many `<warning>missing glib:type-name</warning>` markers on params/returns/fields.

### Dependencies
- Depends heavily on **GStreamer core ABI** and **GLib/GObject** types (`GType`, `GObject`, `GParamSpec`, `GList`, `GError`, mutex/cond/thread structs).
- Uses callback conventions tied to C ABI lifetimes and notifier patterns (`GDestroyNotify`, closure indices), which must map cleanly to managed delegates.

### Integration role
- Serves as a **binding contract** between native GStreamer and managed C# API.
- Encodes enough semantic detail (type IDs, ownership, versioning, virtual methods/signals) for wrapper generation and runtime interop behavior.
- Core runtime classes (`GstObject` → `GstElement` → `GstPad`/`GstBin` etc.) indicate this file is central to almost all high-level pipeline usage in `gstreamer-sharp`.

### Risks / pitfalls
- **Interop correctness risk** from missing `glib:type-name` hints; generator may need overrides/manual fixes.
- **Lifetime bugs** likely if `owned/ref/out` metadata is misinterpreted (double-free, leaks, invalid refs).
- **Version skew risk**: symbols gated at newer versions may appear in bindings when linked runtime is older.
- **Deprecated APIs still present** can leak into public managed surface unless filtered.
- **Bitflag width/sign issues** (e.g., values like `4294967295`) can break if mapped to signed enums in C#.

### Study notes (next-pass focus)
- Compare generated C# signatures for callbacks and out/ref ownership against this metadata.
- Audit handling of deprecated + versioned members in generator templates.
- Inspect remaining chunks for:
  - completion of `Pad`/`Element` definitions,
  - boxed/struct types and miniobject handling,
  - any custom overrides that compensate for current warnings.

### Chunk 2: `chunk-d0d7d50ccf38-00002-of-00008`

## Chunk Research Notes: `gstreamer-sharp-api.raw` (bytes 262144–524288)

### Purpose
This chunk is GIR-like raw API metadata used to generate/define C# bindings for core GStreamer runtime types. It captures object hierarchies, constructors/methods, signals, fields, ownership transfer, version gates, and deprecations.

### Important symbols and configuration
- Core object APIs: `GstPipeline`, `GstPlugin`, `GstPluginFeature`, `GstRegistry`, `GstTask`, `GstTaskPool`, `GstSharedTaskPool`, `GstStream`, `GstStreamCollection`, `GstSystemClock`, `GstProxyPad`, `GstPadTemplate`.
- Core data/miniobject APIs: `GstBuffer`, `GstBufferList`, `GstMemory`, `GstCaps`, `GstCapsFeatures`, `GstEvent`, `GstMessage`, `GstQuery`, `GstContext`, `GstPromise`, `GstIterator`, `GstMiniObject`.
- Metadata/control APIs: `GstMeta`, `GstMetaInfo`, `GstCustomMeta`, `GstParentBufferMeta`, `GstProtectionMeta`, `GstMapInfo`, `GstAllocationParams`, `GstBufferPoolAcquireParams`.
- Plugin/registry discovery surface includes list/filter/find/load/register methods and new status APIs (`AddStatus*`, `GetStatus*`, v1.24).
- Version annotations are pervasive (`version="1.2" ... "1.28"`), including new 1.26/1.28 APIs (`GstIdStr`, writable details, `PadProbeInfo` getters/setters, `MapInfo` helpers).
- Binding annotations of note: `owned="true"`, `allow-none="1"`, `pass_as="out/ref"`, callback scopes (`call`, `async`, `notified`), and `deprecated/deprecated-version`.
- Repeated `<warning>missing glib:type-name</warning>` markers indicate incomplete type metadata in raw input.
- Name collision handling is explicit: `PadCreatedEvent` signal renamed because a method with same name exists.
- ABI stability pattern appears via `_gst_reserved` and `union ABI` fields.

### Dependencies
- Depends heavily on GStreamer core C ABI types and GLib/GObject (`GType`, `GError`, `GValue`, `GList`, `GMutex`, `GRecMutex`, `GDestroyNotify`, `GThreadPool`, etc.).
- Depends on many cross-referenced GStreamer structs (`GstStructure`, `GstTagList`, `GstClock`, `GstBufferPool`, `GstAllocator`, `GstToc`, `GstSegment`), showing dense internal coupling.

### Integration role
- This chunk defines the managed interop contract for the “runtime plane” of GStreamer:
- Control plane: pipeline lifecycle, plugins/registry, tasks, clocks, contexts, tracing.
- Data plane: buffers/memory/caps/events/messages/queries/meta exchanged between pads/elements.
- It likely feeds code generation for P/Invoke signatures, marshaling rules, and public managed API shape.

### Risks and edge cases
- Ownership/marshaling risk is high: many methods transfer ownership or use `**` out/ref patterns; incorrect wrapper behavior can leak or double-free.
- `missing glib:type-name` warnings may reduce generation fidelity for some types or require manual overrides.
- Version-gated APIs can break builds/runtime on older GStreamer; wrappers need feature gating.
- Deprecated paths (`*_id` vs `*_id_str`, etc.) require compatibility strategy.
- Direct field exposure of low-level structs (`GstMiniObject`, `GstBuffer`, `GstMessage`) can tempt unsafe mutation bypassing API invariants.
- Concurrency-sensitive APIs (`Task`, `TaskPool`, `Poll`, map/unmap, promise wait/interrupt) require strict lifetime and thread-safety handling.

### Study notes
- Read this chunk as API taxonomy: plugin/registry discovery, scheduling/tasking, stream model, and media payload primitives.
- For binding audits, prioritize methods with `owned="true"` + out/ref parameters and callback destroy notifiers.
- Track API evolution hotspots: 1.24+ status/details/meta serialization; 1.26 `IdStr`/details APIs; 1.28 probe/log/map/context/task-pool additions.
- The chunk is partial and ends mid-`GstQuery` declarations, so final query coverage must be completed from later chunks.

### Chunk 3: `chunk-d0d7d50ccf38-00003-of-00008`

## Chunk `chunk-d0d7d50ccf38-00003-of-00008` (from `gstreamer-sharp-api.raw`)

### Purpose
This chunk is GIR-like raw API metadata used to generate/maintain C# bindings for GStreamer. It defines a large mid-file slice of:
- `Gst` core boxed/struct/object APIs (notably `Structure`, `TagList`, `Uri`, many global/static helpers, constants).
- `GstApp` (`AppSink`, `AppSrc`, callback structs/simple-callback boxed types).
- Start of `GstAudio` enums/flags/interfaces/objects.

### Important symbols and configuration
- Core boxed types with rich method surfaces: `GstSample`, `GstSegment`, `GstStructure`, `GstTagList`, `GstToc`, `GstUri`.
- `GstGlobal` static API hub exposes lifecycle, debug, parsing, value/math utilities, metadata registration, URI helpers, cpuid capability checks, etc.
- `GstConstants` exports many canonical string/integer constants (tags, element factory classes/types, time/format macros, version constants).
- `GstApp` high-level app I/O endpoints:
  - `AppSink`/`AppSrc` methods, properties, signals, and callback APIs.
  - Newer callback container types (`AppSinkSimpleCallbacks`, `AppSrcSimpleCallbacks`, version `1.28`).
- Version/deprecation markers are pervasive (`version="1.28"`, `deprecated-version="1.26"`), indicating multi-version compatibility handling in bindings.
- Ownership/marshalling metadata is explicit: `owned="true"`, `allow-none="1"`, `pass_as="out|ref"`, `shared="true"`.

### Dependencies
- Native libs/namespaces referenced here: `gstreamer-1.0`, `gstapp-1.0`, `gstaudio-1.0`.
- Heavy dependency on GLib/GObject ABI types (`GType`, `GValue`, `GError`, `GList`, `GHashTable`, callbacks with `GDestroyNotify`).
- Cross-type dependencies across GStreamer core objects (`GstBuffer`, `GstCaps`, `GstMetaInfo`, `GstQuery`, `GstParseContext`, etc.).

### Integration role
- Acts as a source-of-truth schema for autogenerated interop signatures in `gstreamer-sharp`.
- Drives:
  - Method signatures (instance/static/virtual),
  - Property and signal exposure,
  - Nullability and ownership semantics,
  - Feature availability per GStreamer version.
- The `GstApp` and `GstAudio` entries are particularly important for application-facing streaming and audio pipeline usage in managed code.

### Risks / binding pitfalls
- Many `warning: missing glib:type-name` entries suggest incomplete introspection typing; this can degrade generator fidelity and require manual binding fixes.
- Memory/lifetime correctness is high-risk due to frequent pointer ownership transfer (`owned=true`) and `**` out/ref parameters.
- API churn risk: many deprecations plus new `IdStr`/`1.26+` replacements can cause dual-path maintenance complexity.
- Name collision handling is visible (signals renamed because methods share names), which may confuse consumers and wrappers.
- Potential metadata oddities (e.g., malformed property display like `EosProp...`) may indicate parser/generator edge cases.

### Study notes
- Track patterns, not individual methods first:
  - `shared="true"` => static/global utility binding.
  - `owned`, `allow-none`, `pass_as` => marshalling/lifetime contract.
  - `version`/`deprecated-version` => conditional API surfacing.
- Prioritize deep review of:
  1. `GstStructure` and `GstTagList` (large typed accessor/mutator surfaces),
  2. `GstUri` (mutable/refcounted URI model),
  3. `AppSink`/`AppSrc` callbacks + signal/property interplay,
  4. `GstGlobal` value/math/debug helpers likely used broadly by higher-level wrappers.

### Chunk 4: `chunk-d0d7d50ccf38-00004-of-00008`

## CHUNK `chunk-d0d7d50ccf38-00004-of-00008` (`gstreamer-sharp-api.raw`)

### Purpose
This chunk is GI-style binding metadata for **GStreamer Sharp** covering large parts of `GstAudio` and `GstBase`. It defines how C APIs map to managed bindings: object hierarchies, virtual methods, callbacks, ownership, array marshalling, properties, constants, and version gates.

### Important symbols / configuration
- **`GstAudio` core classes**: `AudioDecoder`, `AudioEncoder`, `AudioFilter`, `AudioRingBuffer`, `AudioSink`, `AudioSrc`, `AudioClock`, `AudioCdSrc`.
- **Audio data/model types**: `AudioInfo`, `AudioFormatInfo`, `AudioBuffer`, `AudioRingBufferSpec`, `DsdInfo`, metadata structs (`AudioMeta`, `AudioClippingMeta`, `AudioLevelMeta`, `AudioDownmixMeta`, `DsdPlaneOffsetMeta`).
- **Audio processing boxed/opaque types**: `AudioConverter`, `AudioResampler`, `AudioStreamAlign`, `AudioChannelMixer`, `AudioQuantize`.
- **Global/static wrappers** under `GstAudioGlobal` mirror many free C functions (channel mapping, caps conversion, metadata attach/get, DSD conversion).
- **Constants block**: format/rate/channel ranges, converter/resampler option keys, defaults (`AUDIO_DEF_RATE`, `AUDIO_DEF_FORMAT`, etc.), DSD constants.
- **`GstBase` starts here**: enums/flags and callback typedefs, then major base classes:
  - `Adapter`
  - `Aggregator` + `AggregatorPad`
  - `BaseParse`
  - `BaseSink`
  - `BaseSrc`
  - `BaseTransform`
  - `CollectPads`
  - `DataQueue`
  - `PushSrc`
  - utility structs (`BaseParseFrame`, `BitReader`, `BitWriter`, `ByteReader`...; `ByteReader` list is cut mid-definition).
- **Version annotations** are frequent (`1.2` through `1.28`), indicating conditional API surface in bindings.

### Dependencies
- Heavy dependency on **GStreamer core types**: `GstBuffer`, `GstCaps`, `GstQuery`, `GstEvent`, `GstSegment`, `GstMeta`, `GstStructure`, `GstPad`, `GstElement`, allocators/pools, flow return enums.
- Uses **GLib/GObject primitives**: `GType`, `gpointer`, `GMutex/GRecMutex/GCond`, `GDestroyNotify`, callbacks/closures, `GList/GSList`.
- Cross-namespace integration: audio classes inherit from `GstBase` types (`GstBaseTransform`, `GstBaseSrc`, etc.), and `GstBase` lifecycle/query/allocation vfuncs underpin audio element behavior.

### Integration role
This is a **binding contract layer** between native GStreamer and C#:
- Declares inheritance and overridable vfuncs for subclassing managed elements.
- Encodes marshalling rules (`owned`, `pass_as`, arrays + length indices) for generated interop code.
- Exposes feature-gated APIs so runtime/compile-time support can track upstream GStreamer versions.

### Risks / sharp edges
- Many `warning: missing glib:type-name` markers suggest incomplete introspection metadata; bindings may require manual fixes.
- Ownership/marshalling complexity is high (`GstBuffer**`, out arrays, ref pointers, nullable owned args); easy source of leaks/UAF/double-free if generator semantics are wrong.
- Public exposure of low-level fields (locks, segments, internal state) can tempt unsafe direct use from managed code.
- Duplicated function exposure (type methods + `Global`) may create ambiguity in API design.
- Chunk is partial (ends mid-`ByteReader`), so conclusions about full coverage must remain provisional.

### Study notes
- Prioritize verifying generated bindings for:
  - `AudioDecoder`/`AudioEncoder` frame lifecycle methods.
  - `AudioRingBuffer` callback + commit/read APIs.
  - `BaseTransform` and `BaseSrc/Sink` vfunc signatures and ownership.
- Build a checklist for every `missing glib:type-name` occurrence in this range.
- Map versioned APIs to minimum supported GStreamer version in the .NET package.
- Continue next chunk to complete `ByteReader` and remaining `GstBase` utilities.

### Chunk 5: `chunk-d0d7d50ccf38-00005-of-00008`

## Chunk `chunk-d0d7d50ccf38-00005-of-00008` (partial `gstreamer-sharp-api.raw`)

### Purpose
This chunk defines a large mid-file slice of GStreamer API metadata used by `gstreamer-sharp` binding generation: structs, objects, boxed types, enums, callbacks, properties, signals, ownership/array annotations, version gates, and deprecations.

### Important symbols / configuration surface
- `GstBase` area:
  - `ByteWriter`/`ByteReader`-style binary IO API (`Put*`, `Peek*`, endianness-specific primitives, UTF string helpers).
  - `FlowCombiner`, `CollectData`, `DataQueue*`, `TypeFindHelper*` globals, and base constants.
- `GstController`:
  - Control-source/binding model (`DirectControlBinding`, `ARGBControlBinding`, `TimedValueControlSource`, `LFOControlSource`, `TriggerControlSource`).
  - Interpolation/LFO enums and control-point boxed type.
- `GstNet`:
  - Network clocking (`NetClientClock`, `NtpClock`, `PtpClock`, `NetTimeProvider`), packet/meta helpers (`NetTimePacket`, `NetAddressMeta`, `NetControlMessageMeta`).
  - PTP lifecycle/stats global funcs (`PtpInit*`, callbacks, support checks).
- `GstPbutils`:
  - Discoverer APIs (`Discoverer*Info`, async signals), encoding profiles/targets, codec utility helpers (AAC/H264/H265/H266/AV1/VPx/Opus).
  - Plugin-install APIs and “missing plugin” message utilities.
- `GstRtp`:
  - RTP/RTCP base classes (`RTPBasePayload`, `RTPBaseDepayload`, `RTPBaseAudioPayload`, `RTPHeaderExtension`).
  - Packet structs (`RTPBuffer`, `RTCPBuffer`, `RTCPPacket`), payload/FB/SDES/XR enums, source metadata.
  - Extensive static helpers duplicated under `Global`.
- Start of `GstRtsp`:
  - RTSP enum tables (`RTSPHeaderField`, `RTSPStatusCode`, auth/state/msg/time/result/version).

### Dependencies
- Core GLib/GObject types: `GType`, `GError`, `GList`, `GSList`, `GSequence`, `GBytes`, `GVariant`, `GMutex`, `GWeakRef`.
- GStreamer core/media types: `GstBuffer`, `GstCaps`, `GstPad`, `GstElement`, `GstStructure`, `GstMeta`, `GstTagList`, `GstToc`, `GstSegment`, `GstClock`.
- Domain libs: `gstcontroller-1.0`, `gstnet-1.0`, `gstpbutils-1.0`, `gstrtp-1.0`, `gstrtsp-1.0`, plus audio/video frame/info types.
- Gio networking types (`GSocket*`, `GSocketAddress*`, `GSocketControlMessage*`).

### Integration role
This raw metadata is the contract layer for managed binding generation:
- Maps C symbols (`cname`) to managed method/object surfaces.
- Encodes marshaling semantics (`owned`, `pass_as="out/ref"`, array lengths, nullable).
- Encodes API chronology (`version`) and lifecycle (`deprecated`, `deprecated-version`).
- Drives whether generated C# APIs are safe/ergonomic around memory and pointer-heavy primitives.

### Risks / sharp edges
- Frequent `<warning>missing glib:type-name</warning>` suggests incomplete introspection metadata; can degrade generated type fidelity.
- High pointer ownership complexity (`owned`, `out`, nested pointer arrays like `guint8**/***`) is error-prone for memory safety in bindings.
- Mixed old/new APIs (deprecated + newly versioned methods) risks accidental use of obsolete paths.
- Duplicated method exposure (instance/struct + `Global` wrappers) may create naming collisions or confusing API discovery.
- RTP/RTCP low-level structs expose protocol internals; incorrect marshaling can cause subtle runtime corruption.

### Study notes
- Best reading order for this chunk:
  1. Binding semantics: ownership + array annotations + version/deprecation tags.
  2. Subsystem APIs: `GstNet` clocking and `GstRtp` packet primitives (highest marshaling complexity).
  3. Higher-level convenience layers: `GstPbutils` discoverer/encoding/plugin helpers.
- For review tasks, focus first on:
  - `GstBuffer*`/`GstCaps*` return ownership correctness.
  - `out` pointer arrays in RTP/RTCP and codec utils.
  - Version-gated methods (`1.20+`, `1.24+`, `1.26+`, `1.30`) vs target runtime compatibility.

### Chunk 6: `chunk-d0d7d50ccf38-00006-of-00008`

### CHUNK: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw` (`chunk-d0d7d50ccf38-00006-of-00008`)

**Purpose**
- Raw API metadata (GObject-introspection-like XML) used to generate/shape `gstreamer-sharp` bindings.
- This chunk is protocol/media heavy: RTSP control plane (`GstRtsp`), SDP/MIKEY signaling (`GstSdp`), tag metadata (`GstTag`), and early `GstVideo` enums/interfaces.

**Important symbols/configuration**
- `GstRtsp`: `RTSPConnection`, `RTSPMessage`, `RTSPUrl`, `RTSPTransport`, `RTSPWatch`, `RTSPExtension`.
- RTSP lifecycle and I/O show legacy vs modern timeout APIs (`*` vs `*Usec`, many methods deprecated since 1.18).
- TLS/auth hooks: `RTSPConnectionAcceptCertificateFunc`, `SetAcceptCertificateFunc`, digest auth helpers.
- `GstSdp`: `SDPMessage`, `SDPMedia`, `SDPAttribute/Bandwidth/Connection`, plus MIKEY (`MIKEYMessage`, `MIKEYPayload*`) for SRTP key management.
- `GstTag`: `TagDemux`, `TagMux`, `TagXmpWriter`, large tag conversion utility surface (ID3, Vorbis, EXIF, XMP).
- `GstVideo`: extensive enum surface (formats/colorimetry/navigation/input), plus interfaces like `ColorBalance`, `Navigation`, `VideoOrientation`, `VideoOverlay`, and `VideoAggregator`.
- Version gating is embedded (`version="1.2"`, `1.18`, `1.22`, `1.28`, `1.30`), which drives conditional API availability in bindings.

**Dependencies**
- Core GLib/GObject types (`GType`, `GObject`, `GError`, `GArray`, `GList`, `GMainContext`).
- GIO/network/TLS (`GSocket`, `GCancellable`, `GTlsConnection`, `GTlsDatabase`, `GTlsInteraction`).
- GStreamer core/media types (`GstBuffer`, `GstCaps`, `GstStructure`, `GstEvent`, `GstMessage`, `GstQuery`, `GstTaskPool`, `GstAggregator`).
- Satellite libs: `gstrtsp-1.0`, `gstsdp-1.0`, `gsttag-1.0`, `gstvideo-1.0`.

**Integration role**
- Defines the managed ABI contract for C# wrappers: method signatures, ownership (`owned="true"`), out params (`pass_as="out"`), callbacks, virtuals, signals, constants, and deprecations.
- Bridges multiple plugin domains so .NET apps can do RTSP signaling, SDP negotiation, metadata parsing/writing, and video pipeline control through one binding layer.

**Risks**
- Frequent `<warning>missing glib:type-name</warning>` suggests weaker type metadata; can cause generator ambiguity or manual binding patches.
- Ownership-heavy APIs (`owned="true"` on pointers/arrays/strings) increase memory-management error risk in managed wrappers.
- API churn risk from deprecations (`GTimeVal` path vs `Usec` replacements) if wrappers expose both without guidance.
- Duplicate enum members/aliases appear (e.g., repeated `MetaMask`, `Onefield` aliases), which can create naming collisions or confusing generated enums.
- Callback/signal naming conflicts are already present (`SendEvent` renamed warnings), indicating potential event/method surface friction.

**Study notes**
- Prioritize tracing generator handling for: `owned` semantics, `array_length_param_index`, and opaque vs boxed vs struct mapping.
- Verify how version attributes are enforced in generated C# API surface.
- Audit generated RTSP and SDP bindings first; they combine async I/O, pointers, and auth/TLS complexity.
- Check enum alias normalization strategy in generated code to avoid duplicate member exposure.

### Chunk 7: `chunk-d0d7d50ccf38-00007-of-00008`

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw` (chunk `00007/00008`)

### Purpose
This chunk is GIR-like API metadata used to generate `gstreamer-sharp` bindings. It covers a large part of `GstVideo` (object model, boxed/struct types, meta APIs, utility globals, constants) and begins `GstWebRTC` enums/objects.

### Important symbols and configuration
- **Video class hierarchy + vfuncs**
  - `GstVideoDecoder`, `GstVideoEncoder`, `GstVideoFilter`, `GstVideoSink`, `GstVideoAggregatorPad` variants.
  - Extensive virtual methods (`open/close/start/stop`, format negotiation, allocation, event/query handling).
  - Many version-gated additions (`1.18`, `1.20`, `1.22`, `1.24`, `1.26`, `1.28`, `1.30`).
- **Core boxed/struct data models**
  - `GstVideoInfo`, `GstVideoFrame`, `GstVideoCodecFrame`, `GstVideoCodecState`.
  - Timecode types: `GstVideoTimeCode`, `GstVideoTimeCodeInterval`, `GstVideoTimeCodeMeta`.
  - DMA/DRM bridge: `GstVideoInfoDmaDrm`, `GstVideoDmabufPool`.
- **Metadata ecosystem**
  - Meta structs + `GetInfo`/API type funcs: crop, caption, ROI, HDR/HDR10+, mastering display, content light level, affine transform, GL upload, overlay composition, SEI unregistered, ancillary/VBI.
  - Global `gst_buffer_add_*` helpers mirror those metas.
- **Global utility surface**
  - Colorimetry/transfer/primaries conversion helpers.
  - Format conversion (`fourcc`, string, caps helpers), frame mapping helpers, force-keyunit event builders/parsers.
  - Navigation event/message/query constructors/parsers.
- **Constants block**
  - Feature/caps/meta tags and converter/resampler option keys (stringly-typed configuration contract).
  - Video format sets (`VIDEO_FORMATS_ALL_STR`, `VIDEO_FORMATS_ANY_STR`), limits (`VIDEO_MAX_PLANES`, HDR10+ limits), decoder/encoder pad names.

### Dependencies
- Heavy dependency on `Gst`, `GstBase`, `GstVideo`, `GObject`, `GLib` type system.
- Uses many pointer-heavy interop types: `GstBuffer*`, `GstCaps*`, `GstStructure*`, `GList*`, callbacks, destroy notifiers, `GError**`.
- WebRTC section introduces dependency on `gstwebrtc-1.0` types (`GstWebRTC*` enums/objects).

### Integration role
This file is the binding contract between native GStreamer C ABI and managed C# wrappers. Generator output quality (naming, ownership, nullability, version gating, callback marshaling) is directly determined by this metadata.

### Risks / binding hazards observed in this chunk
- Frequent `<warning>missing glib:type-name</warning>` indicates weaker introspection fidelity and potential generator fallbacks.
- Complex ownership markers (`owned="true"`, `pass_as="out/ref"`) create high leak/UAF risk if wrappers mis-handle transfer semantics.
- C# naming friction:
  - method name `2d` (`gst_video_scaler_2d`) and empty name entry in `VideoChromaResample` need sanitized managed names.
  - signal rename collisions already noted (`close`, `send-data`, `send-string`).
- Version strings appear inconsistent in places (`1.16.`, `1.16.` style), which may break strict version parsing.
- Large string constants and huge format lists increase chance of escaping/parsing issues in generated code.
- Chunk ends mid-definition (`WebRTCICE.SetRemoteCredentials`), so full method set must be validated against next chunk.

### Study notes
- Cross-check generated C# for:
  - pointer arrays and fixed-size buffers (`array_len`) marshaling,
  - callback lifetime (`scope`, `destroy`) correctness,
  - method/property availability by version.
- Verify how generator normalizes problematic names (`2d`, blank method name) and deprecated APIs.
- Continue with next chunk to complete `GstWebRTCICE` and related object contracts before drawing final WebRTC conclusions.

### Chunk 8: `chunk-d0d7d50ccf38-00008-of-00008`

## CHUNK Notes: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw` (chunk `...00008-of-00008`)

### Purpose
- This chunk is API metadata (GObject-introspection-like raw schema) used to generate C# bindings for late sections of `GstWebRTC` and a large part of `GstRtspServer`.
- It defines object/class/boxed/struct/enum/callback signatures, ownership rules, signal shapes, version gates, and deprecation markers.

### Important symbols and configuration
- `GstWebRTC` tail:
- `WebRTCICE`, `WebRTCICEStream`, `WebRTCICETransport`, RTP sender/receiver/transceiver, SCTP transport.
- Boxed/value types added in newer versions, especially `1.28`: `WebRTCICECandidate`, `WebRTCICECandidatePair`; candidate-pair API supersedes deprecated `GetSelectedPair`.
- Async callback wiring patterns: closure/destroy/scope (`SetOnIceCandidate`, RTSP send funcs), and nullable inputs (`allow-none`).
- `GstRtspServer` core model:
- Server/client/session graph: `RTSPServer` -> `RTSPClient` -> `RTSPSession`/`RTSPSessionMedia` -> `RTSPMedia`/`RTSPStream`/`RTSPStreamTransport`.
- Media construction/configuration surface: `RTSPMediaFactory`, `RTSPMediaFactoryURI`, `RTSPMountPoints`.
- Auth/permissions/token subsystem: `RTSPAuth`, `RTSPPermissions`, `RTSPToken`, constants like `RTSP_AUTH_CHECK_*`, `RTSP_PERM_*`.
- ONVIF specializations: `RTSPOnvifClient`, `RTSPOnvifMedia`, `RTSPOnvifMediaFactory`, `RTSPOnvifServer`.
- Versioned API evolution appears throughout (`1.6`, `1.8`, `1.12`, `1.14`, `1.16`, `1.18`, `1.20`, `1.22`, `1.24`, `1.26`, `1.28`), affecting binding availability.

### Dependencies
- Heavy dependence on GStreamer core types (`GstElement`, `GstPad`, `GstCaps`, `GstMessage`, `GstClock`, `GstBuffer`, `GstBufferList`, `GstMiniObject`).
- Depends on RTSP/SDP types (`GstRTSPMessage`, `GstRTSPTransport`, `GstRTSPUrl`, `GstSDPMessage`, `GstSDPInfo`), GLib/GIO threading/networking/TLS (`GMainContext`, `GSource`, `GSocket`, `GTls*`, `GError`).
- Binding semantics rely on metadata attributes like `owned`, `pass_as="out"`, `array`, `null_term_array`, and callback lifetime annotations.

### Integration role
- This is binding contract data, not runtime logic; generator correctness here determines managed API shape, memory ownership behavior, callback lifetime safety, and feature exposure by GStreamer version.
- It links high-level managed RTSP/WebRTC API surfaces to underlying C ABI names (`cname`) and signal/vfunc entry points.

### Risks
- Many `<warning>missing glib:type-name</warning>` entries indicate incomplete type metadata; common risk areas are:
- incorrect marshalling for pointer-heavy structs/boxed types;
- ownership/refcount mistakes on returned objects and out params;
- fragile delegate signatures for callbacks/signals with `gpointer` payloads.
- API churn/deprecation risk:
- deprecated methods still present (`GetSelectedPair`, old timeout methods) can leak into managed surface unless filtered by version/deprecation policy.
- Typos preserved from C API surface (e.g., `IsStopOnDisonnect`) may propagate awkward managed names and compatibility constraints.
- Large signal surface on `RTSPClient` increases event hookup and lifecycle complexity in generated wrappers.

### Study notes
- For maintainers of generated bindings, prioritize auditing:
- all `owned="true"` returns and `pass_as="out"` mappings;
- callback lifetime (`closure`, `destroy`, `scope`) correctness;
- version/deprecation filtering strategy.
- For consumers, treat this chunk as authoritative for:
- feature gating by GStreamer version;
- which RTSP/WebRTC operations are object methods vs signals vs virtual methods;
- auth/permissions constant keys required for policy checks.
