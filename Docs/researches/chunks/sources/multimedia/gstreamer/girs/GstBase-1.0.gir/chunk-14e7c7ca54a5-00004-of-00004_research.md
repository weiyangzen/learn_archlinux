## Chunk Notes: `sources/multimedia/gstreamer/girs/GstBase-1.0.gir` (chunk-14e7c7ca54a5-00004-of-00004)

### Purpose
This chunk documents the tail of the `GstBase` GIR namespace, mainly covering queueing utilities, source base class behavior, flow-return aggregation, typefinding helpers, and low-level bit/byte reader-writer constructors. It is API metadata for language bindings and tooling (not implementation code).

### Important symbols and configuration
- `GstDataQueue`:
  - Core ops: `push`, `push_force`, `pop`, `set_flushing`.
  - Blocking semantics and flushing behavior are explicitly documented.
  - Queue state properties: `current-level-bytes`, `current-level-time`, `current-level-visible`.
  - Signals: `empty`, `full`.
  - Related structs/callbacks: `DataQueueItem`, `DataQueueSize`, full/empty callbacks, `DataQueueCheckFullFunction`.
- `GstFlowCombiner` (opaque utility):
  - Methods: `new/free`, `add_pad/remove_pad`, `reset/clear`, `update_flow`, `update_pad_flow`, `ref/unref`.
  - Encodes canonical multi-pad `GstFlowReturn` combination rules.
- `GstPushSrc` / `GstPushSrcClass`:
  - Virtuals: `create`, `alloc`, `fill`; intended for push-mode source subclasses.
  - Inherits from `BaseSrc`; scheduling/query behavior notes included.
- `GstQueueArray`:
  - Many queue operations, but marked deprecated (`deprecated-version="1.26"`) in favor of `GstVecDeque`.
  - Includes sorted insertion/sort APIs and struct-oriented variants.
- `GstTypeFindData` and typefind helpers:
  - New opaque helper object (`since 1.22`) with getters for caps/probability/typefind state.
  - Typefind APIs for pad/buffer/raw-data/range callbacks, plus caps/extension-targeted variants.
  - `type_find_helper_get_range_full` returns `GstFlowReturn` + out-caps.
- Low-level reader/writer factory functions:
  - `bit_reader_new`, `bit_writer_new*`, `byte_reader_new`, `byte_writer_new*`.
  - `moved-to="Type.method"` metadata indicates newer introspection mapping.
- Many `GST_IS_*` and cast macros are present but `introspectable="0"`.

### Dependencies
- Heavy use of `GObject`/`GLib` fundamentals (`GObject`, `GList`, `gpointer`, callbacks, destroy notifiers).
- Core GStreamer types: `GstPad`, `GstBuffer`, `GstCaps`, `GstMiniObject`, `GstFlowReturn`, `GstTypeFind*`, `GstObject`.
- Version/deprecation annotations drive compatibility behavior for bindings and downstream consumers.

### Integration role
- Serves as binding-facing contract for `gst-base` APIs.
- Connects plugin/subclass authors to base infrastructure:
  - queue backpressure (`DataQueue`),
  - multi-src-pad flow decision logic (`FlowCombiner`),
  - source element subclassing (`PushSrc`),
  - stream/media detection (`type_find_helper*`).
- Preserves legacy entry points while steering consumers to newer APIs (`moved-to`, deprecations).

### Risks / sharp edges
- Ownership is nontrivial in `DataQueue` (`push` only takes ownership on success; `pop` out-param ownership transfer).
- `DataQueue` operations can block; flushing flips behavior globally and immediately unblocks waiters.
- `FlowCombiner` explicitly not thread-safe.
- `QueueArray` APIs are deprecated; migration to `GstVecDeque` is expected.
- `_struct` queue array peek/pop docs warn returned pointers become invalid after queue mutation.
- Typefind helpers may return `NULL` caps; callers must handle probability/out params and unref caps/lists correctly.
- `introspectable="0"` macros and some records reduce direct usability from dynamic language bindings.

### Study notes
- Treat this chunk as an API-evolution map:
  - Newer additions around `1.22` (`TypeFindData`, caps-filtered factory listing),
  - deprecation wave at `1.26` (`QueueArray`).
- For safe usage review, prioritize:
  1. transfer-ownership annotations,
  2. thread-safety notes,
  3. deprecation/moved-to metadata,
  4. `GstFlowReturn` handling paths.
