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
