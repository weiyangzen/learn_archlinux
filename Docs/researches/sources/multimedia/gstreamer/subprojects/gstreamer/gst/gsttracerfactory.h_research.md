# Research: sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttracerfactory.h

Source group: `group-025244-dfd0fa1e2ace`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttaglist.c`
- **Purpose:** Implements `GstTagList` as a `GstMiniObject` wrapper over `GstStructure`, plus the runtime tag registry (`GstTagInfo`) and merge/read/write behavior.
- **Important symbols/config:** `GstTagListImpl` (`structure` + `scope`), global `__tags` hash table guarded by `__tag_mutex`, `_priv_gst_tag_initialize()` (registers core tags), merge helpers `gst_tag_merge_use_first()` / `gst_tag_merge_strings_with_comma()`, core merge engine `gst_tag_list_add_value_internal()`.
- **Dependencies:** `GstStructure`, `GValue`/`gstvalue` list helpers, `GstMiniObject`, `GMutex`, i18n `_()`, `G_VALUE_COLLECT_INIT` varargs collector.
- **Integration role:** Central metadata container used by events/messages/elements; also consumed by TOC and tag-setter APIs in this batch.
- **Risks:** Varargs APIs are type-fragile at runtime; unknown tags only warn+return; implicit merge semantics can surprise callers (especially string merging vs fixed tags); equality uses custom double tolerance (`fabs < 1e-7`), which may hide tiny differences.
- **Study notes:** Understand merge modes (`REPLACE*`, `APPEND`, `PREPEND`, `KEEP*`) first; many getters are macro-generated and differ by “merged value” vs “index value” behavior.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttaglist.h`
- **Purpose:** Public contract for tag registration, `GstTagList` lifecycle, merge modes, typed getters, and built-in core tag name constants.
- **Important symbols/config:** `GstTagMergeMode`, `GstTagFlag`, `GstTagScope`, `GST_TAG_MODE_IS_VALID`, `GST_TAG_*` string constants, inline/non-inline miniobject helpers controlled by `GST_DISABLE_MINIOBJECT_INLINE_FUNCTIONS`.
- **Dependencies:** Core GStreamer object system (`GstMiniObject`), `GstDateTime`, `GstSample`, `GValue`.
- **Integration role:** Shared ABI surface for plugins/apps; this header defines the canonical tag keys used across muxers/demuxers/codecs/UI metadata.
- **Risks:** API ergonomics may mislead users into merged-single-value reads when tags are multi-valued; constants are string-based so typos bypass compile-time checks.
- **Study notes:** Treat `GST_TAG_*` constants as schema keys; map each key to expected `GType` via `gst_tag_get_type()` when building dynamic tooling.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttagsetter.c`
- **Purpose:** Implements `GstTagSetter` interface data storage and mutation APIs for elements that accept application-supplied tags.
- **Important symbols/config:** Per-instance qdata (`gst_tag_key`) storing `GstTagData { mode, list, lock }`; lazy creation in `gst_tag_setter_get_data()`; default mode `GST_TAG_MERGE_KEEP`.
- **Dependencies:** `GObject` qdata APIs, `GMutex`, `GstTagList` merge/add APIs.
- **Integration role:** Bridge between app-set metadata and element-internal/event tags; used by encoders/muxers that expose tag setting.
- **Risks:** `gst_tag_setter_get_tag_list()` is explicitly not thread-safe (returns internal pointer without lock/ref); callers must avoid concurrent mutation assumptions.
- **Study notes:** `merge_tags()` differs from `add_*()` families: one merges a whole list, others collect varargs into internal list.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttagsetter.h`
- **Purpose:** Declares the `GstTagSetter` interface and setter/getter APIs.
- **Important symbols/config:** Type macros (`GST_TYPE_TAG_SETTER`, casts/checks), `gst_tag_setter_set_tag_merge_mode()` and mutation helpers (`add_tags`, `add_tag_values`, `add_tag_value`).
- **Dependencies:** Includes `<gst/gst.h>`; relies on `GstTagList` and `GstTagMergeMode` from taglist API.
- **Integration role:** Interface marker for discoverable “settable metadata” behavior in elements.
- **Risks:** Empty interface (no vfunc contract) means behavior is entirely helper-driven; implementations must still call reset/set APIs correctly in state changes.
- **Study notes:** Use interface detection (`GST_IS_TAG_SETTER`) before calling setter APIs.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttask.c`
- **Purpose:** Implements `GstTask`, GStreamer’s streaming-thread abstraction and state machine.
- **Important symbols/config:** Atomic state macros (`GET_TASK_STATE`/`SET_TASK_STATE`), worker loop `gst_task_func()`, lifecycle APIs (`start/pause/stop/resume/join`), per-task callbacks (`enter_func`/`leave_func`), default global `GstTaskPool`.
- **Dependencies:** `GstObject` lock/cond, `GRecMutex` task lock, `GstTaskPool`, GLib threads/atomics/condvars, platform thread naming (`prctl`, `pthread_setname_np`, Win32 APIs).
- **Integration role:** Underpins pad/element streaming loops; central for scheduling dataflow in pipelines.
- **Risks:** Must set lock before start/pause; `join` from task thread is guarded as deadlock; stop is asynchronous until `join`; lock-order assumptions (`TASK_LOCK` then stream lock) matter for deadlock avoidance.
- **Study notes:** Read `gst_task_set_state_unlocked()` + `gst_task_join()` together to understand correctness around `running`, `joining`, and pool-handle lifecycle.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttask.h`
- **Purpose:** Public `GstTask` type/API and synchronization macros.
- **Important symbols/config:** `GstTaskState`, macros `GST_TASK_WAIT/SIGNAL/BROADCAST`, `GST_TASK_GET_LOCK`, APIs for pool/callback/state control.
- **Dependencies:** `GstObject`, `GstTaskPool`, GLib threading primitives (`GCond`, `GRecMutex`).
- **Integration role:** Exposes task orchestration to core/components and advanced plugin authors.
- **Risks:** Public struct fields are visible; misuse outside locking contract can corrupt state.
- **Study notes:** `gst_task_resume()` only works when not stopped; `gst_task_join()` is the true completion barrier.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttaskpool.c`
- **Purpose:** Implements `GstTaskPool` base class plus `GstSharedTaskPool` subclass.
- **Important symbols/config:** Default virtuals (`prepare/cleanup/push/join/dispose_handle`) backed by `GThreadPool`; shared-pool handle `SharedTaskData` with refcount + done cond; context helpers `gst_context_set/get_task_pool()`.
- **Dependencies:** `GThreadPool`, `GstContext`/`GstStructure`, `GError`, `GMutex`/`GCond`.
- **Integration role:** Thread provisioning backend for `GstTask`; optional pool sharing via context (`GST_TASK_POOL_CONTEXT_TYPE`).
- **Risks:** Default `push()` returns `NULL` handle (no join semantics); calling `push` before `prepare` errors; shared pool with low max threads can deadlock interdependent tasks (explicitly documented).
- **Study notes:** Distinguish “join task completion” (`join`) vs “release handle” (`dispose_handle`) for non-default pools.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttaskpool.h`
- **Purpose:** Public API/types for task pool abstraction and shared-pool variant.
- **Important symbols/config:** `GstTaskPoolClass` virtuals, `GST_TASK_POOL_CONTEXT_TYPE`, `GstSharedTaskPool` APIs for max threads and construction.
- **Dependencies:** `GstObject`, `GstContext`, GLib thread pool types.
- **Integration role:** Extension point for custom scheduling/threading strategies in elements/framework integrations.
- **Risks:** Macro casts for shared pool include a suspicious cast target in `GST_SHARED_TASK_POOL(pool)` (casts with `GST_TYPE_TASK_POOL`); consumers should prefer `GST_IS_SHARED_TASK_POOL` checks and API helpers.
- **Study notes:** Context-based pool sharing is optional; elements fall back to defaults if unavailable.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttoc.c`
- **Purpose:** Implements `GstToc` and `GstTocEntry` miniobjects (hierarchical TOC with tags, timing, loop metadata).
- **Important symbols/config:** Internal structs with `entries/subentries`, `uid`, `type`, `start/stop`, `loop_type/repeat_count`; creation/copy/free; recursive `gst_toc_find_entry()`; debug dump helpers.
- **Dependencies:** `GstMiniObject`, `GList`, `GstTagList`, `GstClockTime`, TOC enums.
- **Integration role:** Metadata model for chapters/editions/tracks; consumed via TOC events/messages/queries in pipeline workflows.
- **Risks:** Structural constraints (e.g., top-level type consistency, non-negative ranges) are mostly documented, not strongly enforced here; parent/toc backlink consistency in deep-copy paths is subtle and worth verifying when relying on `get_parent/get_toc`.
- **Study notes:** TOC mutators require writable miniobjects; treat TOCs as copy-on-write data payloads.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttoc.h`
- **Purpose:** Public TOC API and enums for scope, entry kinds, loop semantics.
- **Important symbols/config:** `GstTocScope`, signed `GstTocEntryType` with macro classifiers (`IS_ALTERNATIVE` / `IS_SEQUENCE`), `GST_TOC_REPEAT_COUNT_INFINITE`, miniobject ref/copy/make_writable macros.
- **Dependencies:** `GstMiniObject`, `GstStructure`, `GstTagList`, `GstFormat`.
- **Integration role:** Standard schema for TOC transport and manipulation across plugins/apps.
- **Risks:** Signed enum semantics (negative vs positive meaning) are easy to misuse if not validated.
- **Study notes:** `gst_toc_entry_type_get_nick()` is debug-oriented, not stable UI text.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttocsetter.c`
- **Purpose:** Implements `GstTocSetter` interface storage/reset/get/set behavior using per-instance qdata.
- **Important symbols/config:** `GstTocData { toc, lock }`, qdata key `gst_toc_key`, lazy init with static create mutex.
- **Dependencies:** `GObject` qdata APIs, `GMutex`, `GstToc` refcounting.
- **Integration role:** Enables elements to receive/set TOC from application side.
- **Risks:** Returned TOC from `get_toc()` is a ref’d snapshot, but external callers still need writable copy before modification.
- **Study notes:** `reset` is implemented via `set_toc(NULL)`; state-change handlers should call it.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttocsetter.h`
- **Purpose:** Declares `GstTocSetter` interface and API.
- **Important symbols/config:** Type/cast macros, `gst_toc_setter_get_toc()` (transfer full), `gst_toc_setter_set_toc()`.
- **Dependencies:** `<gst/gst.h>` and TOC types transitively.
- **Integration role:** Interface marker for elements exposing TOC injection.
- **Risks:** Empty interface pattern again means behavior relies on helper implementation rather than vfunc policy.
- **Study notes:** Always `gst_toc_unref()` result from `get_toc()`.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttracer.c`
- **Purpose:** Defines abstract `GstTracer` base class and tracer registration API.
- **Important symbols/config:** Construct property `"params"`; class-private flag `use_structure_params`; `gst_tracer_register()` creates/updates `GstTracerFactory`.
- **Dependencies:** `GObject` properties/private data, registry/plugin feature APIs, tracer factory type.
- **Integration role:** Base for runtime tracing modules plugged into core hooks.
- **Risks:** Feature name collisions update existing factory type in place; compatibility depends on tracer type/parameter expectations.
- **Study notes:** `gst_tracer_class_set_use_structure_params()` toggles parser mode used by `gsttracerutils.c` during instantiation.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttracer.h`
- **Purpose:** Public tracer base-class API.
- **Important symbols/config:** `gst_tracing_register_hook()`, `gst_tracer_register()`, `gst_tracing_get_active_tracers()`, structure-param class flag APIs.
- **Dependencies:** `GstObject`, GObject type macros.
- **Integration role:** Primary include for implementing/inspecting tracers.
- **Risks:** Hook callbacks receive contextual data that must not be modified (contract is external to type system).
- **Study notes:** Active tracers list is owned by framework; returned list contains ref’d tracer objects.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttracerfactory.c`
- **Purpose:** Implements `GstTracerFactory` plugin-feature type and query helpers.
- **Important symbols/config:** `gst_tracer_factory_get_list()`, `gst_tracer_factory_get_tracer_type()`.
- **Dependencies:** Registry/plugin feature infrastructure, tracer debug category setup.
- **Integration role:** Discovery/metadata layer for tracer plugins.
- **Risks:** `get_tracer_type()` only meaningful when feature is loaded.
- **Study notes:** Factory list is registry-sourced and name-sorted by registry behavior.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttracerfactory.h`
- **Purpose:** Public declarations for tracer factory type and helper APIs.
- **Important symbols/config:** type macros and `gst_tracer_factory_get_list/get_tracer_type`.
- **Dependencies:** `GstPluginFeature` headers.
- **Integration role:** Allows tooling/apps to enumerate tracer capabilities.
- **Risks:** None beyond normal plugin feature lifetime/loading constraints.
- **Study notes:** Use `gst_plugin_feature_list_free()` for list cleanup.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttracerrecord.c`
- **Purpose:** Implements `GstTracerRecord`, a schema + formatter object for trace log entries.
- **Important symbols/config:** `spec` (`GstStructure`) and prebuilt format string; `gst_tracer_record_new()` expects name ending `.class`; optional-field handling adds `have-<field>` boolean template; `gst_tracer_record_log()` writes at TRACE level.
- **Dependencies:** `GstStructure`, `GValue` vararg collection, debug logging subsystem.
- **Integration role:** Structured logging contract between tracer code and log parsers.
- **Risks:** Varargs schema mismatch fails at runtime; strict field-type expectations (`GST_TYPE_STRUCTURE` descriptors) can produce hard-to-debug creation failures.
- **Study notes:** Record spec fields describe value type/flags, not direct payload values.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttracerrecord.h`
- **Purpose:** Public tracer-record API and value metadata enums.
- **Important symbols/config:** `GstTracerValueScope`, `GstTracerValueFlags` (`OPTIONAL`, `AGGREGATED`), constructor/log APIs.
- **Dependencies:** `GstObject`.
- **Integration role:** Shared type contract for tracer implementers producing structured trace output.
- **Risks:** `gst_tracer_record_log` compiles to no-op when debug is disabled (`GST_DISABLE_GST_DEBUG`), affecting observability assumptions.
- **Study notes:** Optional flag requires an extra boolean in each logged record before the optional value.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gsttracerutils.c`
- **Purpose:** Tracing runtime core: hook quark table, tracer activation from `GST_TRACERS`, hook registration, active-tracer enumeration, init/deinit.
- **Important symbols/config:** `_quark_strings` ↔ `GstTracerQuarkId` contract, `_priv_tracers` hash table (`quark -> list of GstTracerHook`), `_priv_tracer_enabled`, parser for `GST_TRACERS` entries with optional `(...)` params.
- **Dependencies:** Registry/factory loading, `GstStructure` parsing/deserialization, property introspection, `gst_value_deserialize_with_pspec()`, GLib hash/list/quark APIs.
- **Integration role:** Connects tracer plugins to internal hook dispatch paths; manages tracer lifetime for entire process.
- **Risks:** Runtime tracer creation is documented as not thread-safe and should happen before pipeline moves to `PAUSED`; env parser is lightweight (complex malformed params emit warnings); global hook table has no explicit locking, so ordering/phase assumptions are important.
- **Study notes:** If a tracer registers no hooks, code auto-registers to `"none"` to keep object alive for process-lifetime/final reporting behavior.

