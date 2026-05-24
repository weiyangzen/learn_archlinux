# Research: sources/desktop/glib/gobject/gobjectnotifyqueue.c

Source group: `group-009901-7af702a745b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [gobjectnotifyqueue.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/gobject/gobjectnotifyqueue.c)
- **Purpose:** Internal/installed notify-queue helper for coalescing `GObject` property notifications while notifications are frozen, then dispatching batched `GParamSpec*` on thaw.
- **Important symbols/config:** `GObjectNotifyContext` (`quark_notify_queue`, dispatcher), `GObjectNotifyQueue` (`pspecs`, `n_pspecs`, `freeze_count`), global `notify_lock`, hard limits at `65535`.
- **Dependencies:** `glib-object.h`, datalist qdata APIs (`g_datalist_id_get/set_data*`), `GSList`, slice allocator, atomic refcount check, `g_param_spec_get_redirect_target()`.
- **Integration role:** Stores queue in each object’s `qdata` under a context quark; `freeze` creates/increments queue, `add` dedupes readable pspecs, `thaw` decrements and dispatches once freeze depth reaches zero.
- **Risks:** `g_object_notify_queue_from_object()` is explicitly non-thread-safe; freeze-depth overflow logs critical; list dedupe is O(n) per add; correct freeze/thaw pairing is required to avoid stuck notifications.
- **Study notes:** Queue ownership is tied to qdata destroy callback (`g_object_notify_queue_free`); thaw copies pspec pointers to stack/heap buffer before dispatch to avoid holding lock during callbacks.

## [gparam.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/gobject/gparam.c)
- **Purpose:** Core `GParamSpec` runtime: type registration, lifecycle/refcounting, name normalization, qdata APIs, value default/validation/conversion/comparison, and `GParamSpecPool`.
- **Important symbols/config:** `_g_param_type_init()`, `PARAM_FLOATING_FLAG`, `GParamSpecPrivate` (`default_value`, `name_quark`), `g_param_spec_internal()`, `g_param_spec_is_valid_name()`, `g_param_spec_pool_*`, `g_param_spec_get_default_value()` one-time init.
- **Dependencies:** GType system (`g_type_register_fundamental/static`, class init/finalize), `GValue` transform/collect machinery, atomics, `GHashTable`, `GMutex`, `GQuark`, datalist/qdata.
- **Integration role:** Defines base behavior used by all concrete param-spec types and by GObject property install/lookup/notify paths; pool supports owner+name lookup and inheritance-aware listing.
- **Risks:** Name canonicalization (`_`→`-`) can hide inconsistent naming; deprecated type-prefix lookup path still exists; pool operations depend on correct owner assignment and locking; floating-ref semantics can leak or over-unref if misused.
- **Study notes:** `g_param_spec_get_name_quark()` is an optimization for notify dispatch; `g_param_value_is_valid()` prefers non-mutating `value_is_valid` vfunc, falls back to copy+`value_validate`.

## [gparam.h](/home/sansha/Github/learn_archlinux/sources/desktop/glib/gobject/gparam.h)
- **Purpose:** Public base API/ABI contract for `GParamSpec`, `GParamSpecClass`, param flags, value helpers, and param-spec pool APIs.
- **Important symbols/config:** Type/check/cast macros, `GParamFlags` (`READABLE/WRITABLE`, `EXPLICIT_NOTIFY`, `STATIC_*`, `DEPRECATED`), `G_PARAM_STATIC_STRINGS`, `G_PARAM_MASK`, `G_PARAM_USER_SHIFT`, `GParamSpecTypeInfo`.
- **Dependencies:** `gobject/gvalue.h` and GType/GObject macro infrastructure; versioned availability/deprecation annotations (`GOBJECT_AVAILABLE_IN_*`).
- **Integration role:** Header consumed by property-system users and implementers of custom param-spec types; exposes both consumer APIs (value/default/compare) and protected registration/pool functions.
- **Risks:** Misusing user flag bits beyond allowed shift range; deprecated `GParameter`/take-ownership legacy APIs still visible; ABI-sensitive struct layout means extensions must use provided registration hooks.
- **Study notes:** Contract comments clarify expected semantics of `value_validate` and `values_cmp`; `value_is_valid` is newer and optional.

## [gparamspecs.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/gobject/gparamspecs.c)
- **Purpose:** Implements all built-in concrete `GParamSpec` subclasses and their constructors (`g_param_spec_int`, `..._string`, `..._variant`, etc.), plus builtin type registration table.
- **Important symbols/config:** `_g_param_spec_types_init()` initializes `g_param_spec_types[23]`; per-type `init`, `set_default`, `validate`, `is_valid`, `values_cmp`; `set_is_valid_vfunc` macro; float/double epsilon defaults.
- **Dependencies:** `gparam.c` base machinery (`g_param_spec_internal`, validation/comparison APIs), GType class refs for enum/flags, `GVariant`, deprecated `GValueArray`, object refs.
- **Integration role:** Supplies the default property metadata types used by virtually all GObject properties; hooks type-specific validation/comparison into base `GParamSpecClass`.
- **Risks:** Some compare funcs use pointer ordering fallback (only stable-ish, not semantic ordering); deprecated `G_TYPE_VALUE_ARRAY` path remains; validators may mutate/copied storage (notably string with `G_VALUE_NOCOPY_CONTENTS`).
- **Study notes:** Override paramspec redirects all value operations to target pspec; enum/flags/object/value-array specs manage referenced class/spec lifetimes in finalize paths.

## [gparamspecs.h](/home/sansha/Github/learn_archlinux/sources/desktop/glib/gobject/gparamspecs.h)
- **Purpose:** Public declarations/macros for all built-in param-spec derived types and constructor APIs.
- **Important symbols/config:** `G_TYPE_PARAM_*` macros mapped to `g_param_spec_types[]` indices, cast/check macros, struct definitions for each spec subtype (ranges/defaults/type constraints), constructor prototypes.
- **Dependencies:** Includes `gvalue`, `genums`, `gboxed`, `gobject`; relies on runtime initialization of `g_param_spec_types` from `_g_param_spec_types_init()`.
- **Integration role:** Primary surface for creating typed property specs and introspecting subtype-specific metadata fields in C.
- **Risks:** Macro-index mapping is order-sensitive with `_g_param_spec_types_init()`; consumers must not access `g_param_spec_types` before type system init; deprecated value-array macros still exported.
- **Study notes:** Struct fields document per-type validation model (ranges, masks, allowed subtype, variant type); useful for auditing property constraints and default behavior quickly.

