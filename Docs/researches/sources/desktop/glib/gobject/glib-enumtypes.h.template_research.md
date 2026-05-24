# Research: sources/desktop/glib/gobject/glib-enumtypes.h.template

Source group: `group-009898-3d2323907a4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gobject/gatomicarray.c`
- **Purpose:** Implements an internal grow-only atomic array helper with lock-free read transaction support and externally synchronized copy-update writes.
- **Key symbols/config:** `freelist_alloc()`, `freelist_free()`, `_g_atomic_array_init()`, `_g_atomic_array_copy()`, `_g_atomic_array_update()`, global `freelist`, `G_LOCK_DEFINE_STATIC(array)`.
- **Dependencies:** `g_atomic_pointer_*`, `g_slice_alloc`, `memcpy`, `G_ATOMIC_ARRAY_DATA_SIZE` metadata macro from header; optional Valgrind hooks.
- **Integration role:** Shared low-level utility for GObject internals needing read-mostly arrays where readers retry if pointer changed.
- **Risks:** Writer correctness depends on **external lock discipline**; stale-read transaction model forbids unsafe dereferences during read transaction; no shrinking to avoid pointer-reuse false-success in transaction checks.
- **Study notes:** Pointer identity is part of transaction validation; freelist reuses equal-sized blocks except when copy size unchanged (explicitly avoided to prevent same-pointer reuse).

### `sources/desktop/glib/gobject/gatomicarray.h`
- **Purpose:** Declares atomic array type, metadata layout, and transaction/read macros.
- **Key symbols/config:** `GAtomicArrayMetadata`, `G_ATOMIC_ARRAY_DATA_SIZE(mem)`, `GAtomicArray{ gpointer data; }`, `_g_atomic_array_*` API, `G_ATOMIC_ARRAY_DO_TRANSACTION`.
- **Dependencies:** GLib atomics/macros (`g_atomic_pointer_get`, `G_STMT_START`, type checks).
- **Integration role:** Header contract for lockless-read/copy-update array behavior used by internal subsystems.
- **Risks:** `G_ATOMIC_ARRAY_DO_TRANSACTION` retries on pointer mismatch only; user code inside transaction must avoid side effects that cannot be retried safely.
- **Study notes:** Alignment is handled by metadata union padding; comments note eventual C11 `max_align_t` path.

### `sources/desktop/glib/gobject/gbinding.c`
- **Purpose:** Full implementation of `GBinding` (property-to-property synchronization between objects, optional bidirectional and transforms).
- **Key symbols/config:** `GBinding` struct, `BindingContext` (weak refs + removal state), `TransformFunc` (RC-boxed transform storage), `weak_unbind()`, `on_source_notify()`, `on_target_notify()`, `g_object_bind_property_full()`, `g_binding_unbind()`.
- **Dependencies:** `GObject` properties/signals/weak refs, `GValue` transform APIs, `GClosure`, `GMutex`, atomic RC boxes (`g_atomic_rc_box_*`).
- **Integration role:** Core runtime binding engine behind public `g_object_bind_property*()` APIs; manages lifecycle safety across object finalization and explicit unbind.
- **Risks:** Cycles are not resolved automatically; recursive update suppression uses `is_frozen` guard only within a binding; multi-thread lifetime safety depends on using `dup_*` APIs vs deprecated non-thread-safe getters.
- **Study notes:** Careful unbind path avoids double-disconnect during dispose/finalize races; transform function storage is refcounted to remain valid during concurrent unbind.

### `sources/desktop/glib/gobject/gbinding.h`
- **Purpose:** Public API/types for property bindings.
- **Key symbols/config:** `GBinding`, `GBindingFlags` (`BIDIRECTIONAL`, `SYNC_CREATE`, `INVERT_BOOLEAN`), `GBindingTransformFunc`, bind/unbind/getter APIs.
- **Dependencies:** `glib.h`, `gobject.h`, version/deprecation macros.
- **Integration role:** Stable API surface used by applications/language bindings to wire property synchronization.
- **Risks:** Deprecated getters (`g_binding_get_source/target`) are unsafe across threads; transform callbacks must respect expected value types.
- **Study notes:** API availability annotations show evolution (`unbind` since 2.38, `dup_*` since 2.68).

### `sources/desktop/glib/gobject/gbindinggroup.c`
- **Purpose:** Implements `GBindingGroup`, which batches multiple bindings sharing one mutable source object.
- **Key symbols/config:** `GBindingGroup` struct (`mutex`, weak `source`, `lazy_bindings` array), `LazyBinding` record, `g_binding_group_set_source()`, `g_binding_group_bind_*()`, weak notify handlers.
- **Dependencies:** `GBinding` APIs, `GPtrArray`, `GMutex`, weak refs/notifies.
- **Integration role:** Higher-level convenience layer for rebinding many target properties when source changes; ensures `G_BINDING_SYNC_CREATE` for each binding.
- **Risks:** Requires valid source property on current source type; target finalization removes lazy entry asynchronously; user_data destruction and closure refs must remain balanced.
- **Study notes:** Disposal intentionally frees bindings outside mutex to avoid re-entrancy deadlocks from callback cleanup side effects.

### `sources/desktop/glib/gobject/gbindinggroup.h`
- **Purpose:** Public declaration of `GBindingGroup`.
- **Key symbols/config:** Constructors/accessors (`new`, `dup_source`, `set_source`) and bind variants (`bind`, `bind_full`, `bind_with_closures`).
- **Dependencies:** `gobject.h`, `gbinding.h`.
- **Integration role:** API entrypoint for batch-binding pattern.
- **Risks:** Caller must ensure target/source property names exist and remain semantically compatible.
- **Study notes:** Entire API marked available from 2.72.

### `sources/desktop/glib/gobject/gboxed.c`
- **Purpose:** Implements boxed type registration/copy/free and boxed `GValue` semantics; registers many built-in boxed GLib types.
- **Key symbols/config:** `_g_boxed_type_init()`, `g_boxed_type_register_static()`, `g_boxed_copy/free()`, `g_value_set_*boxed`, proxy value-table funcs (`boxed_proxy_*`), many `G_DEFINE_BOXED_TYPE(...)`.
- **Dependencies:** GType system internals (`_g_type_boxed_copy/free/init`), `GValue`, memory allocators.
- **Integration role:** Core bridge enabling non-GObject structs/resources to participate in typed property/signals/value APIs.
- **Risks:** Third-party boxed value tables may violate expected `GValue` layout conventions; direct assumptions are guarded but still warned.
- **Study notes:** Distinguishes copy/static/take ownership semantics via `G_VALUE_NOCOPY_CONTENTS`.

### `sources/desktop/glib/gobject/gboxed.h`
- **Purpose:** Public boxed-type API and macros.
- **Key symbols/config:** `GBoxedCopyFunc`, `GBoxedFreeFunc`, `g_boxed_copy/free`, boxed `GValue` setters/getters, `g_boxed_type_register_static`, `G_TYPE_CLOSURE`, `G_TYPE_VALUE`.
- **Dependencies:** `gtype.h`, generated glib types headers.
- **Integration role:** Consumer-facing contract for defining/using boxed types.
- **Risks:** Mis-specified copy/free functions can corrupt memory ownership across value passing.
- **Study notes:** Provides deprecated alias `g_value_set_boxed_take_ownership` -> `g_value_take_boxed`.

### `sources/desktop/glib/gobject/gclosure.c`
- **Purpose:** Implements closure runtime: lifecycle, invalidation/finalization notifiers, marshal invocation, generic libffi marshalling, C closure helpers.
- **Key symbols/config:** `GClosureFlags` atomic union, `g_closure_ref/unref/sink/invalidate/invoke`, notifier management, `g_cclosure_new(_swap)`, `g_signal_type_cclosure_new`, `g_cclosure_marshal_generic(_va)`.
- **Dependencies:** atomics, libffi (`ffi_call`, `ffi_prep_cif`), GValue/GType/GObject/boxed/variant/param APIs, optional Valgrind hooks.
- **Integration role:** Foundational callback/marshalling engine used heavily by signal system and language bindings.
- **Risks:** Complex notifier mutation rules during callbacks; ABI-locked bitfield layout requires strict sync with public struct; unsupported/unknown value fundamentals trigger runtime criticals.
- **Study notes:** Generic marshaller handles many fundamentals plus custom pointer-compatible instantiatable types via value-table probing.

### `sources/desktop/glib/gobject/gclosure.h`
- **Purpose:** Public closure API and data structure definitions.
- **Key symbols/config:** `GClosure`, `GCClosure`, notifier/marshal typedefs, helper macros (`G_CLOSURE_NEEDS_MARSHAL`, `G_CCLOSURE_SWAP_DATA`, etc.), invoke/ref/invalidate API.
- **Dependencies:** `gtype.h`.
- **Integration role:** ABI-visible closure contract for signal/callback infrastructure and bindings.
- **Risks:** Public struct fields are ABI-frozen; external misuse of internals can break invariants.
- **Study notes:** Documents notifier counts and lifecycle expectations that `gclosure.c` enforces.

### `sources/desktop/glib/gobject/genums.c`
- **Purpose:** Implements enum/flags type fundamentals, registration helpers, lookup utilities, string formatting, and enum/flags `GValue` accessors.
- **Key symbols/config:** `_g_enum_types_init()`, `g_enum_register_static`, `g_flags_register_static`, `g_enum_get_value*`, `g_flags_get_*`, `g_enum_to_string`, `g_flags_to_string`, `g_value_set/get_enum/flags`.
- **Dependencies:** GType class/value-table machinery, string utilities.
- **Integration role:** Base support for strongly typed enum/flags metadata in properties, introspection, debug output, and marshalling.
- **Risks:** Lookup behavior uses case-insensitive + `-`/`_` normalization; ambiguous naming conventions could cause unexpected matches.
- **Study notes:** Fundamental value storage uses `v_long`/`v_ulong`; flags stringifier emits unresolved extra bits as hex.

### `sources/desktop/glib/gobject/genums.h`
- **Purpose:** Public enum/flags types, macros, lookup/value APIs, and convenience type-definition macros.
- **Key symbols/config:** `GEnumClass`, `GFlagsClass`, `GEnumValue`, `GFlagsValue`; `G_DEFINE_ENUM_TYPE`, `G_DEFINE_FLAGS_TYPE`, `G_DEFINE_ENUM_VALUE`.
- **Dependencies:** `gtype.h`, availability macros.
- **Integration role:** Canonical header for enum/flags integration in GObject type ecosystem.
- **Risks:** Macro-based type generators rely on static value arrays with terminal sentinel; misuse can produce incomplete type data.
- **Study notes:** Newer convenience macros (`since 2.74`) reduce need for external `glib-mkenums` in small projects.

### `sources/desktop/glib/gobject/glib-enumtypes.c.template`
- **Purpose:** Template for generated C implementations of enum/flags `*_get_type()` functions.
- **Key symbols/config:** Placeholder blocks (`value-header/production/tail`), one-time init with `g_once_init_enter_pointer`, `g_@type@_register_static`.
- **Dependencies:** Generated with GLib tooling, includes `<glib-object.h>`.
- **Integration role:** Build-time codegen artifact used to produce static enum type registration units.
- **Risks:** Template/token mismatch in generator pipeline would emit invalid C or wrong type names.
- **Study notes:** Uses deprecation-ignore wrappers around generated content.

### `sources/desktop/glib/gobject/glib-enumtypes.h.template`
- **Purpose:** Template for generated enumtypes header declarations/macros.
- **Key symbols/config:** `@enum_name@_get_type()` declaration and `@ENUMPREFIX@_TYPE_@ENUMSHORT@` macro.
- **Dependencies:** `<glib-object.h>`, codegen replacement tokens.
- **Integration role:** Pairs with `.c.template` for generated public/private enum type declarations.
- **Risks:** Incorrect token expansion can break API symbol naming consistency.
- **Study notes:** Generated declarations carry fixed availability marker (`GOBJECT_AVAILABLE_IN_2_60` in template).

### `sources/desktop/glib/gobject/glib-genmarshal.in`
- **Purpose:** Python tool generating C marshaller headers/bodies from signature specs.
- **Key symbols/config:** token maps `IN_ARGS`/`OUT_ARGS`, standard marshaller ABI set `GOBJECT_MARSHALLERS`, CLI flags (`--header`, `--body`, `--valist-marshallers`, `--internal`, `--stdinc`, etc.), codegen helpers (`generate_body`, `generate_prototype`).
- **Dependencies:** Python stdlib (`argparse`, `re`, `os`, `sys`); emits code targeting GLib/GObject marshalling APIs.
- **Integration role:** Core build/developer utility for producing efficient typed marshallers and aliases to stock marshallers when possible.
- **Risks:** Generated non-debug fast path relies on unsupported direct `GValue` field access (explicitly warned in output); malformed input lines degrade generation with warnings/errors.
- **Study notes:** Handles deprecated tokens (`NONE`, `BOOL`) via warnings and alias compatibility; supports optional va_list marshaller generation and source-location comments.

