# Research: sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gsttypefindhelper.c

Source group: `group-025257-2d6a1a02486b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [gstdataqueue.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstdataqueue.c)
- Purpose: thread-safe queue primitive for elements needing buffered data flow with fullness/emptiness behavior and level accounting (visible items, bytes, time).
- Important symbols/config: `GstDataQueuePrivate`, `checkfull` callback, `fullcallback`/`emptycallback`, `item_add`/`item_del` condvars, `flushing` flag, `current-level-*` readable properties, `empty`/`full` signals.
- Dependencies: GLib threading (`GMutex`, `GCond`), `GstVecDeque` container, `GstDataQueueItem` contract from header.
- Integration role: building block for queue-like elements; supports blocking `push/pop/peek`, forced push, drop-by-type, flush, and runtime limit change signaling.
- Risks: `gst_data_queue_get_level()` reads `cur_level` without locking (caller-visible race risk); callback/signal emission happens unlocked (reentrancy expectations required); type-drop path relies on `gst_vec_deque_find()` sentinel semantics (`-1` in unsigned context).

### FILE: [gstdataqueue.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstdataqueue.h)
- Purpose: public API/type contract for `GstDataQueue`.
- Important symbols/config: `GstDataQueueItem` (object/size/duration/visible/destroy), `GstDataQueueSize`, fullness predicate type `GstDataQueueCheckFullFunction`, full/empty callbacks, queue ops (`push`, `push_force`, `pop`, `peek`, `flush`, `set_flushing`, `limits_changed`).
- Dependencies: `GstMiniObject`, `GObject`, base visibility macros (`GST_BASE_API`).
- Integration role: lets elements define custom “full” policy while reusing common synchronization.
- Risks/study notes: ownership is explicit and asymmetric (item ownership transfers only on successful push); `duration` must not be `GST_CLOCK_TIME_NONE` per doc.

### FILE: [gstflowcombiner.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstflowcombiner.c)
- Purpose: combine multiple source-pad `GstFlowReturn` values into one return using standard policy.
- Important symbols/config: boxed type `GstFlowCombiner`, `pads` queue, `last_ret` cache, `gst_flow_combiner_get_flow()` rule engine, `gst_flow_combiner_update_flow()` short-circuit logic.
- Dependencies: `GQueue`, `GstPad` (`GST_PAD_LAST_FLOW_RETURN`), atomic refcounting.
- Integration role: simplifies demuxer/multi-pad elements so flow-return propagation is consistent.
- Risks: explicitly not thread-safe; callers must serialize access and keep pad membership updates coherent with streaming paths.

### FILE: [gstflowcombiner.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstflowcombiner.h)
- Purpose: API surface for flow-combiner lifecycle and pad/flow updates.
- Important symbols/config: `gst_flow_combiner_new/ref/unref/free`, `add_pad/remove_pad`, `update_flow/update_pad_flow`, `clear/reset`.
- Dependencies: `GstPad`, `GstFlowReturn`, boxed `GType`.
- Integration role: lightweight helper dependency for multi-output base/custom elements.
- Study notes: `free()` is wrapper around `unref()`, and `G_DEFINE_AUTOPTR_CLEANUP_FUNC` is provided.

### FILE: [gstindex.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstindex.c)
- Purpose: legacy index base implementation for mapping writer IDs and storing/querying index entries.
- Important symbols/config: `GstIndex` type setup, resolver enum/property (`resolver`), writer cache (`writers` hash), `gst_index_get_writer_id()`, entry constructors (`gst_index_add_id`, `gst_index_add_associationv`), lookup dispatch (`gst_index_get_assoc_entry[_full]`), boxed `GstIndexEntry`.
- Dependencies: `GstObject`, `GHashTable`, subclass virtuals `add_entry/get_assoc_entry/get_writer_id`.
- Integration role: abstract base used by concrete indexers (e.g., memory index) and emits `entry-added` signal.
- Risks: many APIs are compiled out (`#if 0`) indicating partial/legacy surface; writer-key cache uses raw writer pointer identity; lock-order note in docs for resolver path is important to avoid deadlock (`writer` object lock must not be held).

### FILE: [gstindex.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstindex.h)
- Purpose: declarations for legacy `GstIndex` system, entry/group types, flags, resolver/filter contracts, and class virtual methods.
- Important symbols/config: `GstIndexEntryType`, `GstIndexLookupMethod`, association flags/macros, `GstIndexResolverMethod`, readability/writability flags, `GstIndexClass` vfuncs.
- Dependencies: `gstobject`, `gstformat`, GLib collections/functions.
- Integration role: subclassing and caller-facing contract for ID registration and association lookups.
- Risks/study notes: many function prototypes are marked `static` in the header and many APIs are disabled with `#if 0`, reinforcing that this is legacy/limited and not a modern extension point.

### FILE: [gstmemindex.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstmemindex.c)
- Purpose: in-memory `GstIndex` subclass storing association entries and searchable per-id/per-format trees.
- Important symbols/config: `GstMemIndexId`, `GstMemIndexFormatIndex`, `id_index` hash, `associations` list, tree comparator/search (`mem_index_compare`, `mem_index_search`), override vfuncs `add_entry` and `get_assoc_entry`.
- Dependencies: `GTree`, `GHashTable`, parent `GstIndex` entry model.
- Integration role: concrete backend for association lookups (`EXACT/BEFORE/AFTER`) with optional flag filtering.
- Risks: no synchronization (assumed single-threaded/external locking); `OBJECT`/`FORMAT` entry handlers are placeholders (no indexing behavior); integer-difference comparisons on `gint64` values should be treated carefully around extremes.

### FILE: [gstpushsrc.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstpushsrc.c)
- Purpose: `GstBaseSrc` specialization for push-oriented sources.
- Important symbols/config: class installs overrides for `create/alloc/fill/query`; scheduling query advertises sequential push mode by default.
- Dependencies: parent `GstBaseSrc`, subclass vfuncs in `GstPushSrcClass`.
- Integration role: adapter layer that maps base class signatures (with offset/length) to pushsrc subclass methods (buffer-centric), while preserving fallback to parent behavior.
- Risks/study notes: subclasses needing pull/getrange compatibility must explicitly extend scheduling behavior; otherwise only push is advertised.

### FILE: [gstpushsrc.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstpushsrc.h)
- Purpose: public type/class definition for push-source subclasses.
- Important symbols/config: `GstPushSrcClass` methods `create`, `alloc`, `fill`; minimum expected override is typically `fill`.
- Dependencies: `GstBaseSrc`, `GstBuffer`, `GstFlowReturn`.
- Integration role: canonical base for non-random-access source elements.
- Study notes: method docs clarify chaining behavior (`create` default path allocates then fills).

### FILE: [gstqueuearray.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstqueuearray.c)
- Purpose: compatibility wrapper from historical `GstQueueArray` API to `GstVecDeque`.
- Important symbols/config: nearly all queue ops forward directly (`new/free`, push/pop/peek head/tail/nth, drop/find, sorted insert/sort, struct variants, clear funcs).
- Dependencies: `GstVecDeque` implementation.
- Integration role: source-level compatibility for older callers while backend has moved to vector deque.
- Risks/study notes: multiple APIs marked deprecated (notably since 1.26); callers should migrate to `gst_vec_deque_*` to avoid long-term removal risk.

### FILE: [gstqueuearray.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstqueuearray.h)
- Purpose: deprecated API declarations and deprecation annotations mapping `GstQueueArray` to `GstVecDeque`.
- Important symbols/config: `GST_BASE_DEPRECATED_FOR(...)` markers on all major functions; typedef aliases queue type to replacement.
- Dependencies: base prelude macros for deprecation/export handling.
- Integration role: migration bridge for ABI/API compatibility.
- Study notes: this header is primarily a transition surface, not a feature-growth surface.

### FILE: [gsttypefindhelper.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gsttypefindhelper.c)
- Purpose: utility layer for media type detection from pull-range callbacks, raw data, and buffers.
- Important symbols/config: pull helper state (`GstTypeFindHelper`), cached mapped buffers and `peek/suggest/get_length` callbacks, extension-prioritized factory ordering, `_get_range_full` flow-return variant, data/buffer/caps-oriented helper entry points, `GstTypeFindData` reusable state object.
- Dependencies: typefind factory registry/calls, `GstCaps`, `GstBuffer` map/unmap, plugin feature lists.
- Integration role: common typefinding engine used by source/demux/adapter elements before pad/caps negotiation.
- Risks: pull-mode cache can grow with aggressive/random peeks until typefinding completes; short/truncated reads are dropped if they can’t satisfy requested span; EOS is normalized to `GST_FLOW_ERROR` in `_get_range_full` because downstream is not connected yet.

### FILE: [gsttypefindhelper.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gsttypefindhelper.h)
- Purpose: API declarations for all helper variants and `GstTypeFindData`.
- Important symbols/config: `GstTypeFindHelperGetRangeFunction` contract (pad-getrange-like), `*_with_extension`, `*_with_caps`, `get_range_full` returning `GstFlowReturn`.
- Dependencies: `GstObject`, `GstBuffer`, `GstCaps`, `GstTypeFind`.
- Integration role: stable call surface for both one-shot and iterative/custom typefind workflows.
- Study notes: only some `GstTypeFindData` helpers are exported without `GST_BASE_API` macro in this header block; keep usage aligned with intended library visibility in your build context.

### FILE: [meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/meson.build)
- Purpose: build/packaging definition for `gstbase-<api_version>` library and its introspection/pkg-config artifacts.
- Important symbols/config: `gst_base_sources`/`gst_base_headers`, compile flags (`-DBUILDING_GST_BASE`, `G_LOG_DOMAIN`), shared library versioning fields, GIR generation block, `declare_dependency`, installed headers list.
- Dependencies: core `gst_dep` and include dirs (`configinc`, `libsinc`, `privinc` for GIR).
- Integration role: controls what is compiled/exported in `gstreamer-base-1.0`.
- Risks/study notes: `gstindex.c/.h` and `gstmemindex.c` are absent from `gst_base_sources`/installed headers here, indicating they are legacy or out-of-band for this target in current build wiring.

