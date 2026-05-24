## CHUNK `chunk-7b3a3d1843fd-00003-of-00006` (`sources/multimedia/gstreamer/girs/GstVideo-1.0.gir`)

### Purpose
This chunk is an introspection schema slice for GStreamer’s video base APIs, mainly:
- `GstVideoDecoder` class methods/properties + subclass vfunc contract (`VideoDecoderClass`)
- `GstVideoEncoder` class methods/properties + subclass vfunc contract (`VideoEncoderClass`)
- Supporting video primitives: `VideoDirection`, `VideoDither`, `VideoDmabufPool`, `VideoFilter`, `VideoFieldOrder`
- Large `VideoFormat` enum and `VideoFormatInfo`/pack-unpack callback metadata

It defines ABI/API shape for language bindings and plugin authors, not implementation logic.

### Important symbols and configuration
- Decoder flow/control: `have_frame`, `have_last_subframe`, `set_packetized`, `set_subframe_mode`, `set_needs_sync_point`, `request_sync_point`, `set_output_state`, `negotiate`.
- Decoder resilience/QoS knobs: properties `automatic-request-sync-points`, `automatic-request-sync-point-flags`, `discard-corrupted-frames`, `max-errors`, `min-force-key-unit-interval`, `qos`.
- Encoder flow/control: `handle_frame` vfunc, `finish_frame`, `finish_subframe`, `drop_frame`, `release_frame`, `set_output_state`, `set_headers`, `negotiate`.
- Encoder QoS/latency knobs: `qos`, `set_qos_enabled`, `get_max_encode_time`, `set_latency`, `min-force-key-unit-interval`.
- Memory/allocation path: `get_allocator`, `set_allocator` (1.30), `prepare_allocator` vfunc (1.30), `VideoDmabufPool` (1.28).
- Format model: exhaustive `VideoFormat` enum (including tiled/DMABUF-special formats), `VideoFormatFlags`, `VideoFormatInfo`, `VideoFormatPack`/`Unpack` callbacks.

### Dependencies
- Heavy dependency on `Gst` core types: `GstElement`, `GstPad`, `GstBuffer`, `GstCaps`, `GstQuery`, `GstSegment`, `GstFlowReturn`, `GstClockTime`.
- Uses `GstBase` (`BaseTransform`, `Adapter`) and `GLib/GObject` (`GList`, `GRecMutex`, type system).
- Integrates with event/query systems (force-key-unit events, QoS, allocation queries, caps negotiation).

### Integration role
- Defines the plugin subclass contract for decoders/encoders/filters in the video pipeline lifecycle: open/start/set_format/handle_frame/negotiate/flush/finish/stop/close.
- Encodes ownership and nullability semantics (`transfer-ownership`, nullable, caller-allocates) that bindings must follow exactly.
- Serves as capability surface for cross-language bindings and downstream element interoperability.

### Risks and gotchas
- Ownership hazards: many frame APIs take/return `transfer-ownership="full"`; misuse can leak or double-free.
- Behavioral toggles are high-impact: sync-point request flags can force discard/corrupt marking of frame ranges.
- `set_output_state()` effect is deferred until next `finish_frame()`, easy source of timing bugs.
- Subframe mode contract is strict; incorrect `have_last_subframe()` usage can stall frame release.
- Version-gated APIs/properties (`1.20`, `1.26`, `1.28`, `1.30`) require runtime compatibility checks in bindings/plugins.
- Deprecated fields/methods (`reset`, old tile fields) remain present; avoid new reliance.

### Study notes
- Read decoder and encoder as mirror state machines with shared patterns (QoS, negotiation, pending-frame queues), but different buffer ownership moments.
- For implementation/debugging, trace in this order: `set_format` → state/caps setup → frame handoff (`handle_frame`) → `finish_*`/`drop_*` → negotiation/allocation callbacks.
- Treat `VideoFormat` + `VideoFormatInfo` as the canonical map for plane/component/tiling math; avoid hardcoding layout assumptions.
