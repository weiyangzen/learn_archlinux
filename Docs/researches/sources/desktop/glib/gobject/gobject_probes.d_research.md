# Research: sources/desktop/glib/gobject/gobject_probes.d

Source group: `group-009900-3a438c3e7dc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gobject/gobject.c`
- **Purpose**: Core implementation of `GObject` lifecycle, properties, signals, references, weak/toggle refs, qdata, and `GValue` object semantics.
- **Important symbols/configuration**:
  - Lifecycle/type init: `_g_object_type_init()`, `g_object_init()`, `g_object_constructor()`, `g_object_constructed()`, `g_object_real_dispose()`, `g_object_finalize()`.
  - Refcount/floating: `g_object_ref()`, `g_object_unref()`, `g_object_ref_sink()`, `g_object_take_ref()`, `g_object_force_floating()`, `object_floating_flag_handler()`.
  - Property system: `g_object_class_install_property(ies)`, `find_pspec()`, `object_set_property()`, `object_get_property()`, notify queue freeze/thaw (`GObjectNotifyQueue`).
  - Weak refs:
    - Legacy callbacks: `g_object_weak_ref/unref()`.
    - Thread-safe weak refs: `GWeakRef` ops (`g_weak_ref_init/set/get/clear`) backed by `WeakRefData`.
  - Toggle refs: `g_object_add_toggle_ref()`, `g_object_remove_toggle_ref()`, transition checks near refcount 1↔2.
  - Compile-time layout: `HAVE_OPTIONAL_FLAGS_IN_GOBJECT`, `HAVE_PRIVATE`, optional flags stored either inline or in private area.
  - Trace hooks: `TRACE(...)` around ref/unref/dispose/finalize.
- **Dependencies**: GLib atomics, datalist/quark infra, type system (`gtype`), paramspec pool, signals/closures, value collector/transform, probe macros from `gobject_trace.h`.
- **Integration role**: Runtime backbone for all GObject-based libraries; enforces class/property contracts and thread-safe reference behavior expected by higher layers (GTK, Pango, bindings).
- **Risks**:
  - High concurrency complexity (lock ordering between weak-ref locks and datalist locks; races around resurrection/dispose).
  - Subtle ABI/layout constraints from conditional optional-flag storage.
  - Legacy weak-pointer APIs are explicitly not thread-safe; misuse can cause dangling-pointer bugs.
  - Constructor/finalize override mistakes in subclasses can break invariants.
- **Study notes**:
  - Read in passes: (1) type/class init + property install, (2) object construction paths, (3) ref/unref state machine, (4) weak/toggle refs, (5) notify queue behavior.
  - Pay attention to comments documenting race handling; they encode key invariants.

### `sources/desktop/glib/gobject/gobject.h`
- **Purpose**: Public API/ABI contract for `GObject`, `GInitiallyUnowned`, property/signal/object-data APIs, weak/toggle refs, and object-related `GValue` helpers.
- **Important symbols/configuration**:
  - Type/cast/check macros: `G_OBJECT`, `G_IS_OBJECT`, `G_OBJECT_GET_CLASS`, `G_TYPE_IS_OBJECT`, etc.
  - Core structs: `_GObject`, `_GObjectClass`, `_GObjectConstructParam`, `GWeakRef`.
  - Virtuals in `GObjectClass`: `constructor`, `set/get_property`, `dispose`, `finalize`, `dispatch_properties_changed`, `notify`, `constructed`.
  - Convenience inline macros/functions: `g_clear_object`, `g_set_object`, `g_set_weak_pointer`, `g_assert_finalize_object`.
  - Version/deprecation gating via `GOBJECT_AVAILABLE_IN_*` and deprecated aliases.
- **Dependencies**: `gtype.h`, `gvalue.h`, `gparam.h`, `gclosure.h`, `gsignal.h`, `gboxed.h`.
- **Integration role**: Stable interface consumed by C code and language bindings; defines override points that `gobject.c` implements.
- **Risks**:
  - Macro-heavy API can hide side effects and typing pitfalls if used carelessly.
  - Mis-implementing class virtual chains (`dispose/finalize/constructed`) leads to leaks or lifecycle bugs.
- **Study notes**:
  - Map each public function here to implementation in `gobject.c`.
  - Treat docs on weak refs and construction-only properties as behavioral requirements, not just guidance.

### `sources/desktop/glib/gobject/gobject.stp.in`
- **Purpose**: SystemTap script template exposing high-level probe aliases for GObject runtime events.
- **Important symbols/configuration**:
  - Global maps cache type/signal names per `pid`.
  - Probes: `gobject.type_new`, `object_new/ref/unref/dispose/finalize`, `signal_new/emit/emit_end`.
  - Uses libtool placeholders (`@LT_CURRENT@`, `@LT_REVISION@`, `@ABS_GLIB_RUNTIME_LIBDIR@`) filled at build/install time.
- **Dependencies**: DTrace/SystemTap USDT marks emitted by libgobject; quark map `gquarks` for signal detail rendering.
- **Integration role**: Turns low-level probe args into readable tracing events (type/signal names), useful for production diagnostics and performance analysis.
- **Risks**:
  - Versioned SONAME path matching can break if packaging/layout differs.
  - Name maps are per-process and event-order dependent; missing early events reduces readability.
- **Study notes**:
  - Compare with `gobject_probes.d` (provider schema) and `TRACE()` call sites in `gobject.c`.

### `sources/desktop/glib/gobject/gobject_gdb.py`
- **Purpose**: GDB helpers for GLib/GObject debugging: pretty-printers and frame filter for signal emission stacks.
- **Important symbols/configuration**:
  - Type resolution helpers: `g_type_to_typenode()`, `g_type_to_name()`, `g_type_name_from_instance()`.
  - Pretty-printers: `GTypePrettyPrinter`, `GTypeHandlePrettyPrinter`.
  - Signal stack condensation: `SignalFrame`, `GFrameDecorator`, `GFrameFilter`.
  - Registration entrypoint: `register(obj)`.
- **Dependencies**: `gdb` Python API and companion `glib_gdb` module; internal symbols like `static_fundamental_type_nodes`, `g_signal_nodes`.
- **Integration role**: Developer ergonomics during native debugging; reduces noise by collapsing marshaller-heavy signal frames and showing readable type/signal names.
- **Risks**:
  - Depends on debug symbol names/internal layouts; can degrade across GLib/GDB version changes.
  - Fallback behavior around missing FrameDecorator support (`gdb < 7.7`) changes capabilities.
- **Study notes**:
  - Test with a real backtrace containing `g_signal_emit*` to see frame folding behavior.
  - Keep in mind this is tooling, not runtime logic.

### `sources/desktop/glib/gobject/gobject_probes.d`
- **Purpose**: DTrace provider definition for GObject runtime probes.
- **Important symbols/configuration**:
  - Provider `gobject` with probe signatures for type/object/signal lifecycle events.
- **Dependencies**: Consumed by build tooling to generate probe headers (`gobject_probes.h`) used from C (`TRACE(...)` sites).
- **Integration role**: ABI contract between runtime instrumentation points and tracing consumers (SystemTap/DTrace).
- **Risks**:
  - Signature drift vs call sites can break probe generation or tracing correctness.
- **Study notes**:
  - Treat as schema; verify one-to-one correspondence with `TRACE` usages and `.stp` script assumptions.

### `sources/desktop/glib/gobject/gobject_trace.h`
- **Purpose**: Thin abstraction for probe emission; enables/disables tracing at compile time.
- **Important symbols/configuration**:
  - Requires `config.h` (`SIZEOF_CHAR` guard).
  - If `HAVE_DTRACE` and not `__clang_analyzer__`: include generated `gobject_probes.h` and define `TRACE(probe)` as active.
  - Otherwise `TRACE(probe)` is a no-op.
- **Dependencies**: Build-time probe generation and config macros.
- **Integration role**: Keeps probe calls in `gobject.c` source always present but cheaply removable when tracing is unavailable.
- **Risks**:
  - Misconfigured build flags can silently disable observability.
  - Static analysis exclusion means probe-related behavior isn’t analyzer-visible.
- **Study notes**:
  - This header is the bridge between runtime code and probe definition/template files (`gobject_probes.d`, `gobject.stp.in`).

