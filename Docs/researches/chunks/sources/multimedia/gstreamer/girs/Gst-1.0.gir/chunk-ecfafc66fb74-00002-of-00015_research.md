## `sources/multimedia/gstreamer/girs/Gst-1.0.gir` (chunk `ecfafc66fb74-00002-of-00015`)

### Purpose
This chunk documents core GStreamer API surfaces in GIR form for language bindings, mainly:
- `GstBufferPool` lifecycle/allocation contract
- `GstBus` message delivery and threading model
- `GstCaps` / `GstCapsFeatures` media-type negotiation APIs
- A large set of `GST_*` macros (type casts, logging, version checks, clock helpers)

### Important Symbols and Configuration
- `GstBufferPool`:
  - Virtuals/methods: `set_config`, `set_active`, `acquire_buffer`, `release_buffer`, `start/stop`, `flush_start/flush_stop`, `set_flushing`
  - Acquire controls: `GstBufferPoolAcquireFlags` (`DONTWAIT`, `KEY_UNIT`, `DISCONT`, subclass-private from `LAST`)
  - Param struct: `GstBufferPoolAcquireParams { format, start, stop, flags }`
- `GstBus`:
  - Async delivery: `add_watch(_full)`, `add_signal_watch(_full)`, `create_watch`
  - Sync path: `set_sync_handler`, `enable_sync_message_emission`, `sync-message` signal
  - Retrieval: `pop`, `peek`, `timed_pop(_filtered)`, `poll`, `post`, `have_pending`
  - State/flags: `set_flushing`, `BusFlags.FLUSHING`
  - Property: `enable-async` (construct-only)
- `GstCaps`:
  - Constructors: `new_any`, `new_empty`, `new_simple`, plus newer `id_str_*` and `static_str_*` variants
  - Core ops: `intersect(_full)`, `merge`, `subtract`, `normalize`, `simplify`, `fixate`, subset/equality checks
  - Mutability/refcount APIs: `is_writable`, `make_writable`, `ref/unref`, atomic `replace/take/steal`
- Versioned additions visible here:
  - 1.4 (`bufferpool` flushing APIs)
  - 1.6 (`bus remove_watch`, caps map/filter APIs)
  - 1.14 (`bus get_pollfd`)
  - 1.16.3 note on sync handler replacement/NULL clearing thread-safety
  - 1.20 (`caps_serialize`, nested serialization compatibility)
  - 1.22 (`GST_CHECK_VERSION` behavior note for dev snapshots)
  - 1.26 (`id_str`/`static_str` caps APIs)
  - 1.28 (`*_ONCE`, `GST_CTX_*` logging macros, `gst_caps_steal`, `GstCallAsyncFunc`)

### Dependencies
- Heavy GLib/GObject integration:
  - `GMainLoop`, `GSource`, `GMainContext`, `GPollFD`, `GDestroyNotify`
  - Object/signals/callbacks/refcount conventions
- Internal GStreamer types:
  - `GstMessage`, `GstPipeline`, `GstTask`, `GstStructure`, `GstCapsFeatures`, `GstFlowReturn`, `GstClockTime`

### Integration Role
- This GIR segment is the binding contract layer: transfer ownership, nullability, callbacks, and threading semantics are explicitly encoded for non-C consumers.
- It ties runtime media negotiation (`GstCaps`) and threading/event delivery (`GstBus`) to memory allocation behavior (`GstBufferPool`), i.e., critical interfaces between elements, pipeline control, and application loops.

### Risks / Footguns
- Ownership pitfalls:
  - Many APIs transfer ownership (`transfer-ownership="full"`), especially pool config/buffers and caps merge/replace/take; leaks/double-unrefs are easy.
- Threading/reentrancy:
  - Bus sync handlers run in posting thread; async handlers run via main loop.
  - `gst_bus_poll()` is explicitly discouraged due to re-entrancy side effects.
- Watch constraints:
  - Only one bus watch per bus; signal watch and normal watch interaction can conflict.
- Mutability hazards:
  - `const GstCaps*` APIs returning non-const internals (`get_structure`, `get_features`) require strict writable-state discipline.
- Compatibility:
  - Caps serialization/parsing behavior differs pre/post 1.20 for nested structures.
  - `gst_caps_subtract()` warns about unreliable behavior with optional properties.
- Buffer pool state transitions:
  - `set_config` can fail when active/outstanding buffers exist; acquire may block unless `DONTWAIT` is used.

### Study Notes
- Learn these as three connected tracks:
  1. Buffer lifecycle (`BufferPool` acquire/release/flush/active transitions)
  2. Message lifecycle (`Bus` sync vs async delivery, main-loop integration)
  3. Format lifecycle (`Caps` construction, intersection/fixation, writable semantics)
- For binding work, prioritize reading transfer/nullability/callback scope annotations over C names alone.
- This is a partial chunk: `CapsFeatures` section begins but is truncated; full feature API behavior needs the next chunk.
