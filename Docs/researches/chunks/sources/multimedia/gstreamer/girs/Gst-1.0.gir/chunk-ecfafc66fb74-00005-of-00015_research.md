### CHUNK Notes — `sources/multimedia/gstreamer/girs/Gst-1.0.gir` (bytes `1048576-1310720`)

**Purpose**
- This chunk is GIR introspection metadata for core GStreamer runtime types, mainly `GstElement`, `GstElementClass`, `GstElementFactory`, and `GstEvent`.
- It defines callable API surface, ownership contracts, deprecations, signal hooks, and vfunc/class contracts used by C and language bindings.

**Important symbols/configuration in this chunk**
- `GstElement` operational APIs:
  - Pad discovery/linking: `get_static_pad`, `request_pad`, `request_pad_simple`, `release_request_pad`, `link*`, `unlink*`, `get_compatible_pad*`.
  - State/time/clock: `set_state`, `get_state`, `set_locked_state`, `set_start_time`, `set_base_time`, `set_clock`, `provide_clock`, `get_current_running_time`.
  - Bus/event/query: `post_message`, `message_full*`, `send_event`, `query*`, `seek`, `seek_simple`.
  - Context APIs: `set_context`, `get_context*`, `get_contexts`.
- `GstElement` instance fields expose internal model: state mutex/cond/cookies, current/target/pending states, bus/clock/base-time/start-time, pad lists/counters, contexts.
- `GstElement` signals: `pad-added`, `pad-removed`, `no-more-pads` (noted as often emitted from streaming thread).
- `GstElementClass` vfunc table:
  - Core overridables: `request_new_pad`, `release_pad`, `set_state`, `change_state`, `set_clock`, `send_event`, `query`, `post_message`, `set_context`.
  - Class metadata/pad template APIs: `*_set_metadata`, `*_add_pad_template`, `*_get_pad_template*`.
- `GstElementFactory` creation/introspection:
  - Discovery/creation: `find`, `make*`, `create*`.
  - Capability/type filters: `list_get_elements`, `list_filter`, `can_src/sink_*_caps`, `list_is_type`.
  - Metadata/protocol/type APIs: `get_metadata*`, `get_static_pad_templates`, `get_uri_type`, `get_uri_protocols`, `has_interface`.
- `GstEvent` API block:
  - Constructors for major control/dataflow events (`new_seek`, `new_segment`, `new_flush_*`, `new_qos`, `new_stream_*`, etc.).
  - Parser/accessor methods (`parse_seek`, `parse_segment`, `parse_qos`, `get_structure`, `make_writable`, seqnum/offset accessors).

**Dependencies and relationships**
- Heavy coupling to GLib/GObject introspection model (`GType`, `GList`, `GQuark`, callbacks/signals).
- Depends on other Gst core types: `GstPad`, `GstCaps`, `GstClock`, `GstBus`, `GstMessage`, `GstQuery`, `GstStructure`, `GstSegment`, `GstStreamCollection`, etc.
- `GstElementFactory` bridges plugin registry (`PluginFeature`) to runtime element instances.
- `GstEvent` integrates with both element-level dispatch (`gst_element_send_event`) and pad-level event flow semantics.

**Integration role**
- This GIR segment is binding-critical: transfer annotations (`full` vs `none`), nullable/optional flags, and deprecation/version tags govern safe usage in Python/JS/Rust bindings and docs generation.
- It encodes plugin author contracts (class init metadata/pad templates, vfunc behavior) and application-level pipeline control APIs (state/seek/query/link).

**Risks and sharp edges**
- Ownership pitfalls:
  - Many returns are `transfer-ownership="full"` and require unref/free (`Pad`, `Clock`, `Event`, arrays/lists).
  - Some APIs transfer ownership of input args (`send_event`, `post_message`, custom event structures/taglists).
- Request-pad lifecycle risk:
  - `request_pad*` must be paired with `release_request_pad()` plus appropriate unref.
- Concurrency/state hazards:
  - `set_locked_state` explicitly warns about races without parent-bin state lock.
  - `get_state` can block; async transitions require bus/state handling.
- Thread-context signal handling:
  - `pad-added`/`no-more-pads` may fire on streaming threads; unsafe heavy mutation in handlers can deadlock/race unless state sync is handled.
- Deprecated API drift:
  - `get_request_pad` deprecated in favor of `request_pad_simple`; callback `ElementCallAsyncFunc` deprecated.

**Study notes**
- Prioritize reading these APIs as three layers:
  1. Application control (`set_state`, `seek`, `query_*`, `link_*`).
  2. Plugin implementation contract (`ElementClass` vfuncs + pad template metadata).
  3. Event protocol (`new_*` + `parse_*`) for upstream/downstream negotiation and playback control.
- When using bindings, validate generated signatures against GIR transfer annotations before assuming GC/ref behavior.
- This chunk is partial; full event API and related enums/flags likely continue in later chunks.
