# Research: sources/desktop/glib/gobject/gsourceclosure.c

Source group: `group-009902-714b7308eb9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/gobject/gsignal.c`

**Purpose**
- Core implementation of the GObject signal system: signal registration, lookup, connection/disconnection, blocking, emission, class-closure override/chaining, and emission hooks.
- Maintains global signal metadata and per-instance handler state, with MT-safe access via `g_signal_mutex`.

**Important symbols / configuration**
- Core structs: `SignalNode`, `Handler`, `HandlerList`, `Emission`, `ClassClosure`, `SignalAccumulator`.
- Global registries: `g_signal_nodes`, `g_signal_key_bsa`, `g_handler_list_bsa_ht`, `g_handlers`, `g_emissions`.
- Name normalization: `canonicalize_key()`, `is_canonical()`, `g_signal_is_valid_name()`.
- Public APIs implemented here include:
  - registration/query: `g_signal_new*()`, `g_signal_lookup()`, `g_signal_query()`, `g_signal_list_ids()`
  - connect/manage handlers: `g_signal_connect_*()`, `g_signal_handler_*()`, `g_signal_handlers_*_matched()`
  - emit/stop: `g_signal_emit*()`, `g_signal_stop_emission*()`
  - override/chaining: `g_signal_override_class_*()`, `g_signal_chain_from_overridden*()`
- Fast paths:
  - `single_va_closure` optimization to avoid GValue boxing in simple cases.
  - specialized built-in marshaller selection in `g_signal_newv()`.

**Dependencies**
- Internal GObject machinery: `gtype-private.h`, closure/va marshal helpers (`_g_closure_*`, `_g_object_has_signal_handler`).
- Data structures and runtime: `GHashTable`, `GBSearchArray`, `GHookList`, `GValue`, `GClosure`, `GType`.
- Trace hooks: `gobject_trace.h`.

**Integration role**
- This is the central runtime engine behind the public signal API declared in `gsignal.h`.
- `gobject.c` object lifecycle relies on this (`g_signal_handlers_destroy()` in dispose path).
- Higher abstractions (e.g., `GSignalGroup`) layer on these primitives.

**Risks / edge cases**
- Complex lock/unlock choreography around user callbacks; mistakes here would cause races or deadlocks.
- Reentrancy and restart behavior (`G_SIGNAL_NO_RECURSE`, `EMISSION_RESTART`) is subtle.
- Handler lifetime management is fragile if refs/notifiers are mishandled (`invalid_closure_notify`, `handler_unref_R`).
- Matching APIs depend on exact mask semantics; caller misuse can silently do nothing.
- Fast-path correctness depends on many constraints (single closure, no hooks, supported va marshalling).

**Study notes**
- Follow emission flow from `g_signal_emit_valist()` → `signal_emit_valist_unlocked()` → `signal_emit_unlocked_R()`.
- Track handler ordering via `tail_before` / `tail_after` and `after` flag.
- Note canonical signal name behavior (`_` accepted but slower; canonical `-` preferred).

---

## FILE: `sources/desktop/glib/gobject/gsignal.h`

**Purpose**
- Public API contract for GObject signals: types, flags, query structs, emit/connect/disconnect functions, override/chaining APIs, and convenience macros.

**Important symbols / configuration**
- Types: `GSignalFlags`, `GConnectFlags`, `GSignalMatchType`, `GSignalInvocationHint`, `GSignalQuery`.
- Function-pointer contracts: `GSignalEmissionHook`, `GSignalAccumulator`, `GSignalCMarshaller`, `GSignalCVaMarshaller`.
- Key macros:
  - `G_SIGNAL_TYPE_STATIC_SCOPE` for non-copied value arguments.
  - convenience connect/disconnect/block macros (`g_signal_connect`, `g_signal_handlers_disconnect_by_func`, etc.).
  - `g_clear_signal_handler` macro (atomic-ish clear-then-disconnect pattern).

**Dependencies**
- Public headers: `gclosure.h`, `gvalue.h`, `gparam.h`, `gmarshal.h`.
- Versioning/export annotations: `GOBJECT_AVAILABLE_IN_*`.

**Integration role**
- Stable ABI/API boundary between user code and `gsignal.c` internals.
- Encodes behavior guarantees used by language bindings and frameworks (GTK, etc.).

**Risks / edge cases**
- Macro convenience APIs can hide semantics (especially swapped/after flags and disconnect criteria).
- `G_SIGNAL_TYPE_STATIC_SCOPE` misuse can create lifetime bugs.
- `g_clear_signal_handler` requires correct `instance`/ID pairing to avoid critical warnings.

**Study notes**
- Read enum docs carefully; stage semantics (`RUN_FIRST/LAST/CLEANUP`) and accumulator behavior drive emission order.
- Distinguish `g_signal_emitv()` behavior from varargs emit APIs regarding return value defaults.

---

## FILE: `sources/desktop/glib/gobject/gsignalgroup.c`

**Purpose**
- Implements `GSignalGroup`: a helper object that batches multiple signal connections and rebinds them when target object changes.

**Important symbols / configuration**
- `struct _GSignalGroup`: `GWeakRef target_ref`, `GRecMutex mutex`, `GPtrArray handlers`, `target_type`, `block_count`, `has_bound_at_least_once`.
- Internal `SignalHandler` stores parsed signal identity (`signal_id`, `signal_detail`), closure, connection mode (`connect_after`), and live `handler_id`.
- Class signals/properties:
  - properties: `target`, `target-type`
  - signals: `bind`, `unbind`
- Key flows:
  - bind/unbind: `g_signal_group_bind()`, `g_signal_group_unbind()`
  - add handlers before first bind: `g_signal_group_connect_closure_()`
  - blocked-state transfer across rebinding: `g_signal_group_block()/unblock()`.

**Dependencies**
- Uses core signal APIs from `gsignal.c` (`g_signal_parse_name`, `g_signal_connect_closure_by_id`, handler block/unblock/disconnect).
- GObject lifecycle hooks (`constructed`, `dispose`, `finalize`) and weak refs.

**Integration role**
- Higher-level ergonomic layer for UIs/components where target object identity changes over time (e.g., buffer swapping).
- Encapsulates repetitive connect/disconnect bookkeeping and block propagation.

**Risks / edge cases**
- Disallows adding handlers after first target bind (`has_bound_at_least_once`): API misuse triggers critical.
- Weak-ref race during target destruction is handled, but ordering remains subtle (`target == NULL` path in unbind).
- Handler array lazily garbage-collects invalid closures; stale entries can accumulate until next cleanup point.

**Study notes**
- Understand lifetime model: weak target tracking + strong temporary refs during bind/unbind.
- `GRecMutex` allows internal calls (`set_target()` calling unbind/bind) without deadlock.

---

## FILE: `sources/desktop/glib/gobject/gsignalgroup.h`

**Purpose**
- Public declaration of `GSignalGroup` type and APIs for creating, targeting, blocking, and connecting grouped handlers.

**Important symbols / configuration**
- Type macros: `G_TYPE_SIGNAL_GROUP`, `G_SIGNAL_GROUP()`, `G_IS_SIGNAL_GROUP()`.
- API surface includes `g_signal_group_new()`, `set_target()/dup_target()`, block/unblock, and multiple connect variants (`_data`, `_object`, `_swapped`, `_closure`).

**Dependencies**
- Depends on `gobject.h` and `gsignal.h` public signal definitions.

**Integration role**
- ABI/API façade for applications/libraries; implementation lives in `gsignalgroup.c`.

**Risks / edge cases**
- Call ordering matters: handlers should be added before setting target.
- `target_type` constraints are runtime-enforced; invalid target type causes critical and no bind.

**Study notes**
- Prefer this API when a component repeatedly retargets a set of signal connections.

---

## FILE: `sources/desktop/glib/gobject/gsourceclosure.c`

**Purpose**
- Bridges `GClosure` with `GSource` callbacks, including default marshalling for standard GLib source types (idle/timeout/io/child-watch/unix-fd).

**Important symbols / configuration**
- Public helpers: `g_source_set_closure()`, `g_source_set_dummy_callback()`.
- Callback adapters:
  - `source_closure_callback` (`BOOLEAN__VOID`)
  - `io_watch_closure_callback`
  - `g_child_watch_closure_callback`
  - `g_unix_fd_source_closure_callback` (Unix only)
- `closure_callback_funcs` integrates closure ref/unref and callback extraction for `g_source_set_callback_indirect()`.
- Invalidation hook: `closure_invalidated()` destroys source when closure invalidates.

**Dependencies**
- GLib main loop internals (`GSource`, `GSourceFuncs`), `GClosure`, `GValue`.
- Platform-specific Unix helpers under `#ifdef G_OS_UNIX`.

**Integration role**
- Enables GObject-style closure callbacks in event-loop sources; used by APIs that accept closures instead of raw function pointers.

**Risks / edge cases**
- Non-standard `GSource` requires `closure_callback`/`closure_marshal`; otherwise critical.
- Marshalling/typed parameter setup differs by source kind and platform (`GPid` mapping differs Unix/Windows).

**Study notes**
- Key behavior: closure invalidation auto-destroys source, preventing dangling callback invocation.

---

## FILE: `sources/desktop/glib/gobject/gsourceclosure.h`

**Purpose**
- Public declarations for closure-based source callback helpers.

**Important symbols / configuration**
- Declares `g_source_set_closure()` and `g_source_set_dummy_callback()`.

**Dependencies**
- Includes `gclosure.h` and `glib-types.h`.

**Integration role**
- Public header used by code that wants to bind `GClosure` to `GSource`.

**Risks / edge cases**
- Header is minimal; semantic constraints are enforced in `gsourceclosure.c`.

**Study notes**
- Pair this with `GSourceFuncs` docs when implementing custom sources.

---

## FILE: `sources/desktop/glib/gobject/gtype-private.h`

**Purpose**
- Internal/private GObject type-system header exposing non-public helpers, initialization entry points, private closure/object helpers, and debug utilities.

**Important symbols / configuration**
- Private debug macro: `GOBJECT_IF_DEBUG(...)` using `_g_type_debug_flags`.
- Private closure layout: `GRealClosure` + `G_REAL_CLOSURE()` accessor.
- Internal init functions (`_g_value_c_init`, `_g_object_type_init`, `_g_signal_init`, etc.).
- Private signal/closure helpers consumed by `gsignal.c`:
  - `_g_closure_is_void`, `_g_closure_supports_invoke_va`, `_g_closure_set_va_marshal`, `_g_closure_invoke_va`
  - `_g_object_has_signal_handler`, `_g_object_set_has_signal_handler`.

**Dependencies**
- Internal headers: `gboxed.h`, `gclosure.h`, `gobject.h`.
- Deprecation-ignore wrapper around `_g_type_debug_flags`.

**Integration role**
- Shared private contract across GObject C units; not for external consumers.
- Critical coupling point for signal fast paths and closure internals.

**Risks / edge cases**
- Any ABI/layout assumptions here (`GRealClosure`) are highly sensitive to internal consistency.
- Private API misuse outside intended modules would be brittle across GLib versions.

**Study notes**
- Use as a map of cross-file internal dependencies; it explains many “underscore” helpers seen in `gsignal.c`.

