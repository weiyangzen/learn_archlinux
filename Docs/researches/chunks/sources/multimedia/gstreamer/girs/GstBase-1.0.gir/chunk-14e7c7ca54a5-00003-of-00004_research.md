## CHUNK Notes — `sources/multimedia/gstreamer/girs/GstBase-1.0.gir` (bytes `524288-786432`)

### Purpose
This chunk is GIR metadata for `GstBase` utility APIs, mainly low-level buffer parsing/writing and multi-pad collection/queueing primitives. It describes ABI/signatures, ownership, and introspection behavior (not implementation logic).

### Important symbols / configuration
- **Bit/byte IO structs**
  - `GstBitWriter`: bit-level output with capacity/ownership controls (`bit_size`, private `bit_capacity`, `auto_grow`, `owned`).
  - `GstByteReader`: typed reads from memory (`get_*`, `peek_*`, `skip_*`, UTF string helpers, sub-readers).
  - `GstByteWriter`: writer layered on `ByteReader` (`parent` field), supports typed writes + readback semantics.
- **Lifecycle/ownership patterns**
  - Many `free_and_get_*` / `reset_and_get_*` APIs transfer ownership (`g_free`, `gst_buffer_unref` expected).
  - Multiple constructors/initializers (`new`, `new_with_data`, `new_with_size`, `init_*`) expose fixed vs growable memory behavior.
- **CollectPads subsystem**
  - `GstCollectPads`, `GstCollectData`, `GstCollectPadsStateFlags` (`EOS`, `FLUSHING`, `NEW_SEGMENT`, `WAITING`, `LOCKED`).
  - Callback-driven extension points: `set_function`, `set_buffer_function`, `set_event_function`, `set_query_function`, `set_clip_function`, `set_flush_function`, `set_compare_function`.
  - Explicit stream lock macros/APIs (`GST_COLLECT_PADS_STREAM_LOCK`, `_UNLOCK`, `_GET_STREAM_LOCK`).
- **DataQueue appears**
  - Start of `GstDataQueue` API (`new`, fullness/emptiness callbacks, blocking `peek/pop` style behavior), truncated at end of chunk.
- **Version/introspection markers**
  - Some APIs gated by version (`since 1.4/1.6/1.16`).
  - Several constructors/helpers are `introspectable="0"` (C-usable but not exposed to GI bindings as normal callable APIs).

### Dependencies
- Core GLib/GObject types (`guint*`, `gboolean`, `gpointer`, `GType`, `GSList`, `GRecMutex`).
- GStreamer core types (`GstBuffer`, `GstPad`, `GstEvent`, `GstQuery`, `GstSegment`, `GstFlowReturn`, `GstClockTime`).
- Memory management conventions rely on GLib/GStreamer ref/free functions.

### Integration role
- Serves as the **contract layer** for language bindings and API consumers.
- Enables muxers/parsers/base elements to:
  - parse binary protocols safely (`ByteReader`/`BitReader` family),
  - construct encoded payloads (`BitWriter`/`ByteWriter`),
  - coordinate multi-sinkpad synchronization (`CollectPads`),
  - manage thread-safe buffering/backpressure (`DataQueue`).

### Risks / sharp edges
- **Ownership misuse risk**: many APIs return transferred buffers/data; easy leaks/double-frees if caller ignores transfer annotations.
- **Boundary safety assumptions**: docs repeatedly require caller to ensure enough data before scan/read; misuse can cause parse failures or undefined behavior in C callers.
- **Locking discipline required**: many `CollectPads` operations require stream lock held; incorrect locking can deadlock/race.
- **Encoding caveats**: UTF helpers explicitly do not validate UTF correctness; only terminator-based parsing.
- **Callback confusion risk**: `set_function` vs `set_buffer_function` are mutually exclusive behavior paths.

### Study notes
- Treat GIR here as authoritative for **API shape + ownership semantics**, but verify behavior details in corresponding C sources (`gstbytereader.c`, `gstbytewriter.c`, `gstcollectpads.c`, `gstdataqueue.c`) for edge-case logic.
- For bindings work, prioritize:
  1. transfer annotations (`full` vs `none`),
  2. `introspectable="0"` exclusions,
  3. version tags for compatibility guards.
- Chunk is partial: starts mid-`BitReader` context and ends mid-`GstDataQueue` method docs, so full symbol coverage needs adjacent chunks.
