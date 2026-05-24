## CHUNK: `sources/multimedia/gstreamer/girs/GstAudio-1.0.gir` (262144–524288)

### Purpose
This chunk is GIR introspection metadata for GStreamer audio base APIs, mainly:
- `GstAudioDecoder`/`GstAudioEncoder` class contracts
- `GstAudioFilter` convenience base class
- Core audio type system (`AudioFormat`, `AudioInfo`, flags/layout)
- Audio processing utility APIs (`AudioQuantize`, `AudioResampler`, `AudioRingBuffer`)

It defines callable ABI/ownership/threading metadata for language bindings and plugin implementers.

### Important symbols and configuration surfaces
- `AudioDecoder`:
  - Runtime controls: `set_needs_format`, `set_drainable`, `set_plc`, `set_tolerance`, `set_latency`, `set_output_format`/`set_output_caps`, `set_allocation_caps`.
  - Negotiation/caps helpers: `negotiate`, `proxy_getcaps`.
  - Key properties: `max-errors`, `min-latency`, `plc`, `tolerance`.
  - Class vfuncs show subclass contract (`set_format`, `handle_frame` minimum; many optional handlers/events/queries/allocation/meta transform).
- `AudioEncoder`:
  - Similar lifecycle/negotiate model; explicit timestamp/discontinuity behavior controls:
    - `perfect-timestamp`, `hard-resync`, `tolerance`, `mark-granule`.
  - Framing controls: `set_frame_samples_min/max`, `set_frame_max`, `set_lookahead`, `set_hard_min`.
  - Allocation hooks include newer `prepare_allocator`/`set_allocator` (v1.30).
  - `finish_frame` is central push/drop reporting API.
- `AudioFilter`:
  - Thin `GstBaseTransform`-derived path for same-format filters; key vfunc `setup(info)` + normal transform/transform_ip overrides.
- Format/type metadata:
  - `AudioFormat` enum covers many PCM encodings + native-endian aliases + v1.28 additions (`s20_32*`, `u20_32*`).
  - `AudioFormatInfo` and pack/unpack callbacks (`AudioFormatPack`, `AudioFormatUnpack`).
  - `AudioInfo` conversion/parsing helpers (`from_caps`, `to_caps`, `convert`, `set_format`, etc.).
- Processing helpers:
  - `AudioQuantize` with dithering/noise shaping enums and quantize flags.
  - `AudioResampler` methods for frame math, reset/update, options tuning, and resample execution.
  - `AudioRingBuffer` abstract device/buffer lifecycle and commit/delay operations (chunk ends mid-method list).

### Dependencies
- GStreamer core types: `Gst.Element`, `Gst.Pad`, `Gst.Buffer`, `Gst.Caps`, `Gst.Query`, `Gst.Event`, `Gst.Segment`, `GstMeta`, `GstStructure`, `GstClockTime`.
- GStreamer base lib: `GstBaseTransform`, `GstAdapter`.
- GLib/GObject: `gboolean`, `gint`, `gsize`, `GRecMutex`, `GList`.
- Introspection annotations rely heavily on transfer ownership, nullable, optional, version tags, and MT-safety notes.

### Integration role
- Serves as binding-facing contract layer for implementing/controlling audio codecs, filters, conversion, and device buffering in GStreamer.
- Encodes subclass responsibilities (must-override vfuncs, chain-up expectations) and runtime negotiation/allocation behavior used by plugin authors.

### Risks and gotchas
- Ownership semantics are strict (`transfer full/none`, out params); easy source of leaks or invalid frees in bindings.
- Many methods marked MT-safe, but not all; concurrent calls like `AudioResampler.update()` explicitly disallow parallel access.
- Several per-format settings reset on `set_format()` for encoders (`frame_*`, `lookahead`), which can surprise implementations.
- Enum aliases share numeric values (native-endian aliases), so string/serialization logic must avoid assuming unique values.
- Version-gated APIs (`1.6`, `1.10`, `1.16`, `1.18`, `1.20`, `1.28`, `1.30`) require runtime feature checks in cross-version code.

### Study notes
- This is a partial chunk: begins inside `AudioDecoder` methods and ends mid-`AudioRingBuffer.commit` signature/docs.
- For complete behavioral understanding, pair with adjacent chunks for missing start/end of class/enum definitions and full ringbuffer API tail.
