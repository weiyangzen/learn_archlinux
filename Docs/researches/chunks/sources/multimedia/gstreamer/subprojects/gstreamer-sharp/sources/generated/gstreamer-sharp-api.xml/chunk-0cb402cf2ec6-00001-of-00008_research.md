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
