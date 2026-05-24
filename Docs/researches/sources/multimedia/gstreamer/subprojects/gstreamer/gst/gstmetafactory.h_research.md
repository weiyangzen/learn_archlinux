# Research: sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstmetafactory.h

Source group: `group-025237-17e50d84d0a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstiterator.h`

- **Purpose**: Public iterator abstraction for GStreamer collections, with resync support for concurrent mutation.
- **Important symbols/config**:
  - `GstIterator`, `GstIteratorResult`, `GstIteratorItem`.
  - Callback contracts: `GstIteratorNextFunction`, `ResyncFunction`, `FreeFunction`, `ItemFunction`, `CopyFunction`.
  - Concurrency cookie model: `cookie` vs `master_cookie` (`GST_ITERATOR_COOKIE`, `GST_ITERATOR_ORIG_COOKIE`).
  - Utility APIs: `gst_iterator_filter/fold/foreach/find_custom`.
- **Dependencies**: GLib/GObject (`GValue`, `GMutex`, `GType`, `GList`), GStreamer config/export macros.
- **Integration role**: Common iteration mechanism used across core/container APIs where data may change while iterating.
- **Risks**:
  - Iterator implementers must correctly manage lock + cookie or clients get stale/invalid traversal.
  - Callback runs under iterator lock; heavy callbacks can create lock contention/deadlock risk.
- **Study notes**:
  - Focus on `RESYNC` semantics and how callers are expected to retry.
  - Compare list/single/custom constructors for expected ownership/lifetime behavior.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstmacos.h`

- **Purpose**: macOS entry helpers that ensure `NSApplication` main-thread loop exists before running user main logic.
- **Important symbols/config**:
  - `GstMainFunc`, `GstMainFuncSimple`.
  - `gst_macos_main()`, `gst_macos_main_simple()` (Since 1.22).
- **Dependencies**: GStreamer headers + GLib types.
- **Integration role**: Platform shim for apps using GStreamer elements needing Cocoa main loop behavior (e.g. GL sinks).
- **Risks**:
  - API docs explicitly warn: do not call more than once concurrently.
- **Study notes**:
  - Treat as process-level bootstrap API, not a per-pipeline utility.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstmacos.m`

- **Purpose**: Objective-C implementation of macOS bootstrap wrapper.
- **Important symbols/config**:
  - `ThreadArgs` bundles function pointer, argv/user_data, sync primitives.
  - `GstCocoaApplicationDelegate` signals when `NSApp` launched.
  - `gst_thread_func()` waits on `nsapp_running`, runs user callback on worker thread, then stops app loop via posted event.
  - `run_main_with_nsapp()` sets activation policy, runs `[NSApp run]`, joins worker.
- **Dependencies**: Cocoa (`NSApplication`, `NSEvent`), GLib threading (`GThread`, `GMutex`, `GCond`).
- **Integration role**: Backend for `gst_macos_main*` public C APIs.
- **Risks**:
  - Pass-by-value `ThreadArgs` with thread using `&args`: safe only because join happens before return; fragile if refactored.
  - Main loop stop mechanics depend on event posting order.
- **Study notes**:
  - Key design is “Cocoa loop on main thread, user main on secondary thread”.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstmacros.h`

- **Purpose**: Compiler/inline utility macros used across GStreamer core.
- **Important symbols/config**:
  - `GST_GNUC_CONSTRUCTOR`, `GST_INLINE_FUNC`, `GST_CAN_INLINE`.
  - `GST_UNUSED_CHECKS` and `GST_UNUSED_ASSERT` gated by `G_DISABLE_CHECKS` / `G_DISABLE_ASSERT`.
- **Dependencies**: GLib + compiler predefined macros (`__GNUC__`, `_MSC_VER`).
- **Integration role**: Compatibility layer to normalize attributes/inlining across toolchains/build modes.
- **Risks**:
  - Different inline semantics per compiler can affect symbol visibility/perf.
- **Study notes**:
  - Useful when reading headers that conditionally inline API implementations.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstmemory.c`

- **Purpose**: Core implementation of `GstMemory` lifecycle, mapping, sharing/copying, writability and atomic pointer helpers.
- **Important symbols/config**:
  - Miniobject type bootstrap: `GST_DEFINE_MINI_OBJECT_TYPE (GstMemory, gst_memory)`.
  - Init/free paths: `gst_memory_init()`, `_gst_memory_free()`.
  - Data access: `gst_memory_map/unmap`, `gst_map_info_init/clear`, `gst_memory_make_mapped`.
  - Region logic: `gst_memory_resize`, `gst_memory_copy`, `gst_memory_share`, `gst_memory_is_span`.
  - Newer atomic helpers (Since 1.28): `gst_memory_replace/steal/take`, `gst_map_info_get_data`.
- **Dependencies**: `GstAllocator` vfuncs (`mem_map[_full]`, `mem_unmap[_full]`, `mem_copy`, `mem_share`, `mem_is_span`), miniobject locking/refcount.
- **Integration role**: Fundamental data plane primitive under `GstBuffer`; allocator-specific behavior is delegated via vfuncs.
- **Risks**:
  - Mapping/unmapping mismatch causes lock leaks or stale pointers.
  - `gst_memory_share()` uses double exclusive lock workaround (compatibility hack), indicating subtle lock-state edge cases.
  - Parent-memory lock/unlock behavior in init/free is critical for shared regions.
- **Study notes**:
  - Track transfer annotations carefully (`transfer full/none`) to avoid ownership bugs.
  - `GST_MAP_REF_MEMORY` adds ref safety for mapped lifetime.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstmemory.h`

- **Purpose**: Public `GstMemory` API and ABI definitions.
- **Important symbols/config**:
  - `GstMemory` struct layout (`allocator`, `parent`, `maxsize/align/offset/size`).
  - `GstMemoryFlags`, `GstMapFlags`, `GstMapInfo` + `GST_MAP_INFO_INIT`.
  - Allocator callback typedefs for map/copy/share/span.
  - Inline/non-inline dual path controlled by `GST_DISABLE_MINIOBJECT_INLINE_FUNCTIONS`.
  - Auto-cleanup macros for `GstMemory`, `GstAllocator`, `GstMapInfo`.
- **Dependencies**: miniobject/object infrastructure, GLib/GObject types.
- **Integration role**: Contract between core memory users and custom allocator implementations.
- **Risks**:
  - Flag semantics (`READONLY`, `NO_SHARE`, `NOT_MAPPABLE`) directly affect safe access patterns.
  - `GstMapInfo` must be unmapped via matching API path.
- **Study notes**:
  - Deprecated `GstMemoryMapInfo` alias remains for compatibility; prefer `GstMapInfo`.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstmessage.c`

- **Purpose**: Implementation of `GstMessage` creation/parsing/copying/freeing for bus-level pipeline/application signaling.
- **Important symbols/config**:
  - Internal `GstMessageImpl` adds optional `GstStructure*`.
  - `message_quarks[]` maps message enum values to names/quarks (must match header enum).
  - Miniobject hooks: `_gst_message_copy`, `_gst_message_dispose`, `_gst_message_free`.
  - Generic custom-message backbone: `gst_message_new_custom`, `gst_message_get/writable_structure`, details helpers.
  - Extensive typed constructors/parsers (`error`, `warning`, `buffering`, `state`, `qos`, `streams`, `redirect`, device/context, etc.).
  - Newer APIs include details and monitor-started/steal/take patterns.
- **Dependencies**: `GstStructure`, `GValue`, tag/context/stream/device/toc types, miniobject COW/writability, seqnum generator.
- **Integration role**: Canonical translation layer between internal events/state and external bus-facing messages.
- **Risks**:
  - Ownership is type-specific (many parse APIs return copies vs borrowed pointers); misuse can leak or UAF.
  - Writable-only mutators (`set_*`, writable details/structure) must respect COW semantics.
  - Type/name/quark sync errors would break parsing/filtering.
- **Study notes**:
  - Read constructors+parsers in pairs to understand schema fields per message type.
  - Redirect and streams-selected messages are list/array-heavy and easiest to misuse.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstmessage.h`

- **Purpose**: Public API/ABI for `GstMessage`, message enums, helpers, and constructors/parsers.
- **Important symbols/config**:
  - `GstMessageType` bitmask-style enum with `GST_MESSAGE_EXTENDED` namespace and post-extended IDs.
  - `GstMessage` struct fields: `type/timestamp/src/seqnum` plus internal lock/cond.
  - Macros for locking/signaling async message delivery paths.
  - Full surface of constructor/parse APIs for all message families.
- **Dependencies**: many GStreamer core types (`GstObject`, `GstElement`, `GstTagList`, `GstContext`, `GstDevice`, streams, etc.).
- **Integration role**: API contract applications use with `GstBus` and element notifications.
- **Risks**:
  - Enum is flags-like with historical constraints; filtering APIs have caveats for extended message IDs.
  - Misinterpreting transfer annotations in parse functions leads to refcount bugs.
- **Study notes**:
  - Header comments encode application behavior expectations (e.g. buffering, clock-lost handling).

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstmeta.c`

- **Purpose**: Metadata registry/lookup, custom meta support, tag APIs, and meta serialization/deserialization.
- **Important symbols/config**:
  - Global registry: `metainfo` hash table + `GRWLock`.
  - Registered quarks: transform copy tag, memory tags, tags qdata key, allocation params aggregator key.
  - Custom meta plumbing: `gst_meta_register_custom[_simple]`, `GstCustomMeta` init/free/transform/serialize/deserialize.
  - Core registration path: `gst_meta_info_new`, `gst_meta_info_register`, `gst_meta_get_info`.
  - Serialization format: `[total_size][name_len][name][\0][version][payload]`.
  - Dynamic fallback: `gst_meta_deserialize()` tries `gst_meta_factory_load()` when info missing.
- **Dependencies**: `GType` qdata, `GstBuffer`, `GstStructure`, `GstByteArrayInterface`, meta factory plugin feature.
- **Integration role**: Central metadata extensibility point across plugins/pipelines; enables custom and dynamic meta interoperability.
- **Risks**:
  - Registry lifetime/thread safety depends on init/cleanup discipline.
  - Deserialize safety relies on strict header parsing and registered `deserialize_func`.
  - Custom transform default only handles copy; other transform types drop metadata unless custom handler provided.
- **Study notes**:
  - The allocation params aggregator API is key for multi-branch allocation negotiation (e.g. `tee`).

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstmeta.h`

- **Purpose**: Public metadata type system and registration/serialization API.
- **Important symbols/config**:
  - `GstMeta`, `GstMetaInfo`, `GstCustomMeta`.
  - Meta flags (`READONLY`, `POOLED`, `LOCKED`) and memory-tag constants.
  - Transform and serialize callback typedefs.
  - Registration APIs (`gst_meta_api_type_register`, `gst_meta_register`, custom/simple register).
  - Serialization APIs (`gst_meta_serialize[_simple]`, `gst_meta_deserialize`).
- **Dependencies**: `GstBuffer`, `GstStructure`, byte-array interface.
- **Integration role**: Defines extension contract plugins/elements use to attach semantically rich metadata to buffers.
- **Risks**:
  - Incorrect init/free/transform callbacks can corrupt pooled buffers or lose metadata on transforms.
  - Tag misuse affects optimizer/filter logic deciding if meta survives copies/layout changes.
- **Study notes**:
  - `GstMetaInfo` is extensible internally (not subclassable by users); register via provided constructors only.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstmetafactory.c`

- **Purpose**: Plugin-feature based dynamic loader/registry for `GstMetaInfo` (newer mechanism, Since 1.28).
- **Important symbols/config**:
  - `GstMetaFactory` subclasses `GstPluginFeature`, holds `const GstMetaInfo *meta_info`.
  - Load path: `gst_meta_factory_load()` -> find feature -> `gst_plugin_feature_load()` -> return `meta_info`.
  - Register path: `gst_meta_factory_register()` stores feature keyed by `g_type_name(meta_info->type)`; updates existing entry if present.
- **Dependencies**: registry/plugin feature system (`GstRegistry`, `GstPluginFeature`, `GstPlugin`).
- **Integration role**: Bridges static meta registration with lazy dynamic availability during deserialize/load.
- **Risks**:
  - Name collisions are keyed by type-name string; duplicate/conflicting meta type names would conflict.
  - `meta_info` pointer lifetime must outlive registry usage.
- **Study notes**:
  - Complements `gst_meta_deserialize()` fallback path for unknown-but-registered metas.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstmetafactory.h`

- **Purpose**: Public header for meta-factory type and register/load APIs.
- **Important symbols/config**:
  - Opaque types `GstMetaFactory`, `GstMetaFactoryClass`.
  - Type macros `GST_TYPE_META_FACTORY`, `GST_IS_META_FACTORY`, `GST_META_FACTORY`.
  - APIs: `gst_meta_factory_get_type`, `gst_meta_factory_load`, `gst_meta_factory_register`.
- **Dependencies**: `gstplugin.h`, `gstmeta.h`.
- **Integration role**: Exposes dynamic meta loading hooks to plugin authors and core.
- **Risks**:
  - API is thin; misuse mainly around registering invalid/null `meta_info`.
- **Study notes**:
  - Pair with `gstmeta.c` to understand end-to-end dynamic meta deserialize workflow.

