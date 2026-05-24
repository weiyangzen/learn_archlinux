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
