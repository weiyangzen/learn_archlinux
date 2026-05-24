## `sources/multimedia/gstreamer/girs/GstBase-1.0.gir` (chunk `14e7c7ca54a5-00002-of-00004`)

**Purpose**
- This chunk is GIR introspection metadata for core GStreamer base classes, mainly `GstBaseSink`, `GstBaseSrc`, `GstBaseTransform`, plus utility `GstBitReader`.
- It defines subclass contracts (virtual methods/callbacks), properties, ABI-visible fields, and ownership/signature metadata used by bindings and plugin implementers.

**Important symbols and configuration**
- `BaseSink`: render/sync lifecycle hooks (`prepare`, `preroll`, `render`, `render_list`, `wait`, `wait_clock`, `wait_preroll`, `unlock`, `unlock_stop`), caps/allocation/query hooks, and latency/sync/QoS controls.
- `BaseSink` properties: `async`, `sync`, `qos`, `max-lateness`, `render-delay`, `processing-deadline`, `throttle-time`, `ts-offset`, `max-bitrate`, `enable-last-sample`, `stats`.
- `BaseSrc`: source-mode model (push always; pull conditional), seek/live behavior, caps negotiation (`negotiate`, `set_caps`), allocator/pool orchestration (`prepare_allocator`, `set_allocator`), async start flow (`start_complete`, `start_wait`), and segment APIs (`new_segment`, `push_segment`).
- `BaseSrc` properties: `automatic-eos`, `blocksize`, `do-timestamp`, `num-buffers`, `typefind`; plus `BaseSrcFlags` (`STARTING`, `STARTED`).
- `BaseTransform`: filter framework for passthrough/in-place/normal modes, with negotiation/allocation (`transform_caps`, `fixate_caps`, `decide_allocation`, `propose_allocation`, `prepare_allocator`), processing (`transform`, `transform_ip`, `generate_output`), and QoS/reconfigure helpers.
- `BitReader`: bit-level parser API (`get_bits_*`, `peek_bits_*`, position/size/remaining setters/getters, init/free).
- Version-gated API appears throughout (`1.2`, `1.4`, `1.6`, `1.12`, `1.14`, `1.16`, `1.18`, `1.24`, `1.30`), plus deprecation marker (`new_seamless_segment` deprecated since `1.18`).

**Dependencies**
- Heavy use of `Gst` core types: `GstElement`, `GstPad`, `GstBuffer`, `GstBufferList`, `GstCaps`, `GstQuery`, `GstEvent`, `GstSegment`, `GstStructure`, `GstAllocator`, `GstBufferPool`, `GstClock*`, `GstFlowReturn`.
- GLib/GObject types and sync primitives: `gboolean`, `guint*`, `gint*`, `GType`, `GMutex`, `GCond`.
- Points to upstream headers/sources (`gstbasesink.h/.c`, `gstbasesrc.h/.c`, `gstbasetransform.h/.c`, `gstbitreader.h/.c`).

**Integration role**
- Acts as the machine-readable API contract for language bindings and plugin subclassing.
- Encodes lifecycle/state/locking expectations that implementation code must follow, especially for async transitions, negotiation order, and stream synchronization.

**Risks**
- Ownership and out-parameter semantics are easy to misuse in bindings (`transfer-ownership`, nullable/optional out pointers).
- Threading/lock preconditions are strict (`PREROLL_LOCK`, stream-lock comments); violating them can deadlock or break state transitions.
- Negotiation timing constraints are explicit (e.g., don’t negotiate in `fill`/`transform` paths where disallowed).
- Live-source and EOS behavior is subtle (`NO_PREROLL`, automatic EOS, segment/time format coupling).
- Deprecated APIs remain present and can be accidentally used if version guards are ignored.

**Study notes**
- For each class, map “virtual-method” entries to the matching `*Class` callback fields; this chunk includes both perspectives.
- Track property ↔ getter/setter links to understand runtime-tunable behavior quickly.
- Prioritize reading versioned methods/properties before using newer allocator/negotiation helpers.
- Chunk ends mid-`BitReader` section, so full parser API surface is incomplete here.
