## CHUNK Notes: `sources/multimedia/gstreamer/girs/Gst-1.0.gir` (`chunk-ecfafc66fb74-00012-of-00015`)

### Purpose
This chunk documents a dense middle portion of GStreamer core GIR bindings covering:
- `GstStructure` mutation/query APIs (including newer `IdStr` variants and deprecations).
- `GstSystemClock` creation/default-clock control.
- Tag system surface area: tag constants, `GstTagList`, merge/scope enums, and `GstTagSetter`.
- Tasking/threading APIs: `GstTask`, `GstTaskPool`, task macros, and time/debug helper macros.

### Important symbols/configuration
- `GstStructure`:
  - Newer `*_id_str*` APIs (since 1.26) replace older `GQuark`-based forms.
  - `set_*`, `take_*`, `set_static_str*` families differ mainly by ownership and field-name lifetime.
  - `serialize` deprecated in favor of `serialize_full` (nullable with strict flags).
  - Mutability is explicit (`is_writable`, `set_parent_refcount`).
- `GstSystemClock`:
  - `gst_system_clock_new()` (1.30) for isolated/customized clock instances.
  - `gst_system_clock_obtain()` returns process-global default; changing it affects whole process.
  - `clock-type` property defaults to monotonic.
- Tag metadata:
  - Large constant catalog (`GST_TAG_*`) defines canonical keys and expected value types.
  - `GstTagList` is a `GstMiniObject` with ref/writable semantics and typed getters (`get_*`, `get_*_index`).
  - Merge behavior centralized in `GstTagMergeMode` (`REPLACE`, `APPEND`, `KEEP`, etc.).
  - Scope via `GstTagScope` (`STREAM` vs `GLOBAL`).
  - `GstTagSetter` is for writing tags on elements (not reading from pipeline).
- Tasking:
  - `GstTask` requires `gst_task_set_lock()` before start/pause.
  - Lifecycle/state controls: `start`, `pause`, `resume`, `stop`, `join`, `set_state`.
  - `GstTaskPool` abstracts thread provisioning; can be shared via `GST_TASK_POOL_CONTEXT_TYPE` (1.28).

### Dependencies
- Heavy GLib/GObject interop: `GValue`, `GQuark`, `GDate`, `GDestroyNotify`, `GRecMutex`, `GThread`, varargs/`va_list`.
- GStreamer core object model: `GstObject`, `GstMiniObject`, `GstClock`, `GstSample`, `GstCaps`, `GstStructure`.
- GIR annotations are critical for bindings: ownership (`full`/`none`), nullable, deprecated/versioned, introspectable vs non-introspectable.

### Integration role
- This chunk is a central API contract layer between C core and language bindings for:
  - Caps/structure/value manipulation.
  - Metadata propagation/merging across elements and events.
  - Clock/time behavior and task-thread scheduling in pipelines.
- It bridges low-level C memory/thread rules into binding-visible semantics.

### Risks and footguns
- Ownership mistakes (`take_*` vs `set_*`, many `transfer-ownership="full"` outs) can leak or double-free.
- `static_str` APIs require process-lifetime strings; passing transient buffers is unsafe.
- Non-introspectable varargs APIs are awkward/unsafe in bindings; prefer typed/value APIs.
- `gst_system_clock_obtain()` global object mutations can unintentionally affect all pipelines.
- `gst_task_join()` from within task function can deadlock (explicitly warned).
- `get_tag_list()` on `GstTagSetter` is not thread-safe.
- Serialization behavior differences (`serialize` vs `serialize_full` + strict flag) can cause nullability surprises.

### Study notes
- Track API migrations by version tags (notably 1.26+ `IdStr`, 1.28+ task/trace additions, 1.30 system clock constructor).
- For bindings-focused reading, prioritize annotation patterns over raw symbol count.
- Group `GstTagList` APIs by operation type: creation/ref/writable, merge, enumeration, typed reads, serialization.
- This chunk ends mid-`GstTaskPool` docs; remaining virtual methods/semantics continue in the next chunk.
