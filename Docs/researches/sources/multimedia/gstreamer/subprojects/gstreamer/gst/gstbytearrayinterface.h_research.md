# Research: sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstbytearrayinterface.h

Source group: `group-025231-313e62c51d75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [gstbuffer.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstbuffer.h)
- **Purpose:** Core `GstBuffer` API and data model (payload + timing + offsets + metadata) for pipeline data flow.
- **Important symbols/config:** `GstBuffer` fields (`pool`, `pts/dts/duration`, `offset/offset_end`), `GstBufferFlags`, copy flags (`GstBufferCopyFlags`), map/unmap APIs, metadata APIs (`gst_buffer_add_meta`, `gst_buffer_foreach_meta`), `GstParentBufferMeta`, `GstReferenceTimestampMeta`.
- **Dependencies:** `GstMiniObject`, `GstClockTime`, `GstAllocator/GstMemory`, `GstCaps`, `GstMeta`.
- **Integration role:** Central currency between elements; interacts tightly with buffer pools (`buffer->pool`), allocators, and downstream timing/sync.
- **Risks:** Heavy macro field access can bypass safety expectations; shallow vs deep copy flags are easy to misuse; writability/COW requirements must be respected before mutation.
- **Study notes:** Track lifecycle path: allocation → memory blocks → map/edit → metadata/timestamps → pool return/reset.

### [gstbufferlist.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstbufferlist.c)
- **Purpose:** `GstBufferList` implementation for batching multiple buffers in one push.
- **Important symbols/config:** Inline preallocated array (`arr[1]`) with optional dynamic growth, `_gst_buffer_list_copy/free`, `gst_buffer_list_foreach`, `gst_buffer_list_insert/remove`, `gst_buffer_list_get_writable`, deep copy and size calculation helpers.
- **Dependencies:** `GstMiniObject` parent tracking APIs, `GstBuffer`, GLib alloc/memmove.
- **Integration role:** Reduces per-buffer push overhead and preserves grouped transfer semantics across pads.
- **Risks:** `foreach` callback semantics are subtle (writable vs non-writable list behavior); parent add/remove and refcount handling must stay balanced; in-place mutation requires list writability.
- **Study notes:** Read `gst_buffer_list_foreach()` carefully; it encodes most ownership and mutation edge cases.

### [gstbufferlist.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstbufferlist.h)
- **Purpose:** Public API/type macros for `GstBufferList`.
- **Important symbols/config:** `GstBufferListFunc` contract, inline/non-inline ref/copy/replace/take/steal/make_writable APIs, list operations (`new_sized`, `insert`, `foreach`, `copy_deep`).
- **Dependencies:** `gstbuffer.h`, `GstMiniObject` inline helpers.
- **Integration role:** ABI surface used by elements/pads to construct and transform batched buffer payloads.
- **Risks:** Callback contract requires correct unref behavior when replacing/removing buffers; caller must ensure writability before mutation APIs.
- **Study notes:** Compare callback contract in header with implementation behavior in `gstbufferlist.c`.

### [gstbufferpool.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstbufferpool.c)
- **Purpose:** Base `GstBufferPool` implementation for preallocation, recycling, and bounded buffer acquisition.
- **Important symbols/config:** Private state (`queue`, `active/started/configured`, `outstanding/cur_buffers`, allocator/params), lifecycle (`set_active`, `do_start/do_stop`), acquire/release/reset/default alloc paths, config helpers (`caps/size/min/max/allocator/options` keys in `GstStructure`).
- **Dependencies:** `GstObject`/class vfuncs, `GstVecDeque`, GLib mutex/cond/atomics, `GstAllocator`, `GstMeta`.
- **Integration role:** Performance-critical bridge between allocation policy and runtime streaming pressure/backpressure.
- **Risks:** Concurrency correctness depends on lock ordering + atomics; subclass vfuncs must honor invariants (e.g., reset/release expectations); incorrect metadata/memory-tag handling can force buffer discard and churn.
- **Study notes:** Follow state machine transitions: configure → activate/start → acquire/release → flushing/deactivate/stop.

### [gstbufferpool.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstbufferpool.h)
- **Purpose:** Public/virtual interface for buffer pool behavior and configuration.
- **Important symbols/config:** `GstBufferPoolAcquireFlags`, `GstBufferPoolAcquireParams`, class vfunc table (`set_config/start/stop/acquire/alloc/reset/release/free/flush_*`), config utility APIs.
- **Dependencies:** `GstPad`, `GstBuffer`, `GstMiniObject`/`GstObject`.
- **Integration role:** Contract that custom pools implement to support specialized memory types and allocation rules.
- **Risks:** Misimplemented vfuncs break lifecycle guarantees; `GST_BUFFER_POOL_IS_FLUSHING` must be respected in acquire paths.
- **Study notes:** Treat header comments as normative behavior requirements for subclasses.

### [gstbus.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstbus.c)
- **Purpose:** Thread-marshalled message delivery from streaming threads to app/main-loop context.
- **Important symbols/config:** Sync handler wrapper (`SyncHandler` refcounted), post path (`DROP/PASS/ASYNC` handling), async queue with `GstPoll`, timed pop/filter, single-watch `GSource` management, signal watch counters, flushing behavior.
- **Dependencies:** `GstPoll`, `GstVecDeque`, GLib main loop, mutexes/conditions, GObject signals.
- **Integration role:** Primary control/event channel (errors, state changes, EOS, tags) between pipeline internals and application logic.
- **Risks:** Unhandled messages can grow queue unbounded; sync handlers run in posting thread (thread-safety burden on user); `gst_bus_poll()` introduces re-entrancy via nested main loop.
- **Study notes:** Distinguish three delivery styles: sync handler, async watch/signal, blocking pop/poll.

### [gstbus.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstbus.h)
- **Purpose:** Public bus API and callback contracts.
- **Important symbols/config:** `GstBusFlags` (`GST_BUS_FLUSHING`), `GstBusSyncReply`, `GstBusSyncHandler`, `GstBusFunc`, APIs for post/pop/watch/poll/signal-watch/sync-message emission.
- **Dependencies:** `GstMessage`, `GstClock`, `GstObject`.
- **Integration role:** Defines how apps consume pipeline messages safely across thread boundaries.
- **Risks:** Ownership rules are strict (`DROP` handler must unref); mixing watch types incorrectly can fail.
- **Study notes:** Pair ownership/threading docs here with concrete behavior in `gstbus.c`.

### [gstbytearrayinterface.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstbytearrayinterface.h)
- **Purpose:** Small ABI-level interface for growable byte arrays across language/runtime implementations.
- **Important symbols/config:** `GstByteArrayInterface` fields (`data`, `len`, `resize` vfunc), inline helpers (`init`, `set_size`, `append`, `append_data`).
- **Dependencies:** GLib types, `gstconfig.h`.
- **Integration role:** Lets components use external/native byte containers (C/GLib/C++/Rust) behind a common contract.
- **Risks:** No built-in overflow guard for `len + size`; `resize` may be NULL/fail; caller must treat returned pointers as potentially invalid after later resizes.
- **Study notes:** Good candidate for binding-layer adapters where ownership/allocation policy differs from core C code.

### [gstcaps.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstcaps.c)
- **Purpose:** Main implementation of `GstCaps` (media format sets) used for negotiation and compatibility checks.
- **Important symbols/config:** `GstCapsImpl` (`GArray` of `{GstStructure, GstCapsFeatures}`), global singleton-like `ANY/NONE`, creation APIs (`new_*`), set operations (append/merge/intersect/subtract), normalization/simplification/fixation, serialization/deserialization, map/filter traversal APIs, COW/writability via `GstMiniObject`.
- **Dependencies:** `GstStructure`, `GstCapsFeatures`, `GValue` utilities, GLib arrays/locking, miniobject atomics.
- **Integration role:** Negotiation backbone across pad templates, runtime caps queries/events, and registry/plugin capability declaration.
- **Risks:** ANY/EMPTY semantics are special and easy to mishandle; optional-field subtraction is explicitly unreliable; mutation without writability is invalid; feature defaults (`SYSTEM_MEMORY`) are lazily materialized and thread-sensitive.
- **Study notes:** Focus on three algorithm families: subset/equality logic, intersection ordering modes (`ZIG_ZAG` vs `FIRST`), and simplification/normalization effects on representation.

