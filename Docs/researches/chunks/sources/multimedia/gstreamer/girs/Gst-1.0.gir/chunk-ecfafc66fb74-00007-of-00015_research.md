## `sources/multimedia/gstreamer/girs/Gst-1.0.gir` (chunk `chunk-ecfafc66fb74-00007-of-00015`)

### Purpose
This chunk defines GStreamer introspection metadata for core runtime messaging/memory/meta primitives, mainly:
- `GstMemory` callback contracts and `MemoryFlags`
- `GstMessage` constructors, parsers, mutators, and `MessageType`
- `GstMeta`/`GstMetaInfo` registration, serialization, and factory loading
- `GstMiniObject` refcount/writability/locking base behavior

It is binding-facing API description (GIR), not implementation logic.

### Important symbols and configuration
- `MemoryFlags`: includes `READONLY`, `NO_SHARE` (deprecated), `NOT_MAPPABLE`, `PHYSICALLY_CONTIGUOUS`, etc.
- Memory callback interfaces: `MemoryMap(Function|FullFunction)`, `MemoryUnmap(...)`, `MemoryShareFunction`, `MemoryIsSpanFunction`.
- `GstMessage`:
  - many `new_*` constructors (`error`, `warning`, `qos`, `stream_*`, `device_*`, `redirect`, etc.)
  - matching `parse_*` methods and setters (`set_qos_*`, `set_details`, `set_group_id`, `set_seqnum`)
  - writability/ref APIs (`is_writable`, `make_writable`, `ref`, `unref`, `replace`, `take`, `steal`)
- `MessageType` bitmask enum with classic and extended IDs (`GST_MESSAGE_EXTENDED` + device/stream/redirect families).
- `GstMeta`/`MetaInfo`:
  - API/type registration (`api_type_register`, `register`, `register_custom`)
  - serialization/deserialization (`serialize`, `deserialize`, `MetaSerializeFunction`, `MetaDeserializeFunction`)
  - params aggregation hooks (`api_type_set_params_aggregator`, `api_type_aggregate_params`)
- `MetaFactory` (since 1.28): registry-backed dynamic loading of meta info.

### Dependencies and coupling
- Heavy GLib/GObject dependence: `GType`, `GQuark`, `GError`, `GValue`, `GByteArray`, mutex/cond.
- Strong coupling to GStreamer core types: `GstObject`, `GstBuffer`, `GstBus`, `GstClock`, `GstStructure`, `GstTagList`, `GstStreamCollection`, `GstContext`.
- Version-gated API surface (`since 1.2`, `1.10`, `1.16`, `1.18`, `1.24`, `1.26`, `1.28`) impacts runtime compatibility in bindings.

### Integration role
- Defines how elements communicate lifecycle/state/QoS/errors to apps through bus messages.
- Defines metadata extension points for plugins and downstream elements (custom meta, transform, serialization).
- Defines low-level copy-on-write semantics (`MiniObject`/`Message`) that drive safe mutation patterns across pipeline threads.

### Risks and pitfalls
- Ownership/transfer mistakes are easy (`transfer-ownership=full/none`, borrowed vs copied parse outputs).
- Type-contract misuse: many `parse_*` methods require exact `GST_MESSAGE_*` type.
- `GST_MESSAGE_EXTENDED` types are not directly usable in mask-only polling APIs.
- Deprecated or internal-only paths (`NO_SHARE`, `STATE_DIRTY`, internal bus messages) can mislead app-level handling.
- Writability assumptions can trigger hidden copies and performance regressions.

### Study notes
- Learn `new_*` ↔ `parse_*` pairs as canonical bus handling workflow.
- Track which parsed outputs are copies (must free) vs borrowed (lifetime tied to message).
- For custom meta, focus on `register_custom(_simple)` + transform/serialize strategy and buffer writability constraints.
- For compatibility, gate codepaths by “Since” versions when targeting mixed GStreamer deployments.
