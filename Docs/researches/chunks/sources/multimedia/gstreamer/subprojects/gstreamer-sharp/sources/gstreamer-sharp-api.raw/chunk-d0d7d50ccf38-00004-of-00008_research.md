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
