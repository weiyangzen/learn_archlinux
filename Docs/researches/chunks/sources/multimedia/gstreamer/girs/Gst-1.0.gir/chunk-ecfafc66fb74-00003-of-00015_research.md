## CHUNK Notes: `sources/multimedia/gstreamer/girs/Gst-1.0.gir` (bytes 524288–786432)

### Purpose
This chunk is a GIR introspection slice defining core GStreamer API surface for:
- Capability feature metadata (`GstCapsFeatures`) and caps traversal callbacks/enums.
- Child object/property proxying (`GstChildProxy`).
- Pipeline timing/synchronization (`GstClock`, `GstClockID`, related enums/flags).
- Shared runtime context propagation (`GstContext`).
- Time-based property control (`GstControlBinding`, `GstControlSource`).
- Core error domain (`GstCoreError`).
- Custom metadata (`GstCustomMeta`).
- Debug and plugin-registration macro surface.
- Start of `GstDateTime` constructors (chunk ends mid-signature).

### Important symbols and configuration
- `GstCapsFeatures`:
  - Many constructors/mutators with API transition from `GQuark`-based `*_id` to `GstIdStr`-based `*_id_str` (deprecated since 1.26 for old forms).
  - `*_static_str` variants require process-lifetime strings.
  - Parsing/serialization helpers: `from_string()`, `to_string()`.
- Caps operations:
  - `CapsFilterMapFunc`, `CapsMapFunc`, `CapsForeachFunc` define mutability contracts during iteration/filter.
  - `CapsIntersectMode`: `ZIG_ZAG` vs `FIRST` preserves different ordering semantics.
  - `CapsFlags`: includes `GST_CAPS_FLAG_ANY`.
- `GstChildProxy`:
  - Recursive property pathing via `child::prop` and deeper chains.
  - Child lifecycle signals: `child-added`, `child-removed`.
  - Lookup helpers include `get_child_by_name_recurse` (since 1.22).
- `GstClock`:
  - Key scheduling APIs: `new_single_shot_id`, `new_periodic_id`, `id_wait`, `id_wait_async`, `id_unschedule`.
  - Calibration/slaving: `set_master`, `set_calibration`, observation APIs with regression outputs.
  - Properties: `timeout` (default `100000000` ns), `window-size` (`32`), `window-threshold` (`4`).
  - Capability flags in `ClockFlags` gate behavior (set master/resolution, periodic/single async/sync, startup sync).
  - `synced` signal can emit from non-main threads.
- `GstContext`:
  - Context propagation model (downstream/upstream queries, NEED/HAVE_CONTEXT bus messages).
  - Persistence semantics and writable-copy pattern (`make_writable`).
  - Task pool API additions (`get_task_pool`/`set_task_pool`, since 1.28).
- `GstControlBinding` / `GstControlSource`:
  - Abstract control pipeline from time->value to property mapping.
  - Supports scalar and array sampling (`get_value`, `get_value_array`, `get_g_value_array`).
  - Binding can be disabled (`set_disabled`) to bypass sync application.
- `GstCoreError` enum:
  - Canonical core error taxonomy (`NEGOTIATION`, `CAPS`, `CLOCK`, etc.) plus error quark.
- `GstCustomMeta`:
  - Structure-backed custom meta (`since 1.20`), serializable constraints noted from 1.24.
- Debug/plugin macros:
  - Extensive `GST_DEBUG_*` and registration macros are present but marked non-introspectable.
  - Some behavior depends on build options (e.g., debug disabled with `-Dgst_debug=false`).

### Dependencies visible in this chunk
- Heavy reliance on `GLib`/`GObject` primitives: `GType`, `GValue`, `GParamSpec`, `GQuark`, `GDestroyNotify`, `va_list`.
- Core Gst types linked throughout: `GstStructure`, `GstBuffer`, `GstObject`, `GstTaskPool`, `GstMeta`.
- GIR metadata fields (`transfer-ownership`, `nullable`, `introspectable="0"`, `version`, deprecation tags) are central for binding generators.

### Integration role
- This is not runtime implementation code; it is binding contract metadata.
- It drives language binding generation, ownership/lifetime handling, and availability/deprecation mapping across Gst versions.
- It also captures threading and mutability contracts that consumers must enforce at higher levels.

### Risks and sharp edges
- API migration risk: using deprecated `*_id`/`GQuark` paths instead of `*_id_str`.
- Lifetime bugs: misuse of `*_static_str` with non-static strings.
- Threading hazards: clock async callbacks and `synced` signal may run on arbitrary threads.
- Ownership/refcount mistakes likely in `ClockID`, `Context`, `ChildProxy` returns (`transfer full` vs none).
- `id_unschedule()` invalidates ID for future waits; reuse attempts are erroneous.
- Varargs/`va_list` and `introspectable=0` members can be unavailable/inconvenient in non-C bindings.
- Context writability rules (`is_writable`/`make_writable`) are easy to violate in shared references.
- Chunk ends mid-`GstDateTime` declaration, so date-time API coverage here is partial.

### Study notes
- Track feature availability by version tags (notably 1.22/1.26/1.28 additions).
- For bindings, prioritize non-varargs APIs and explicit ownership-safe wrappers.
- When reviewing pipeline timing issues, focus first on `GstClock` flags, calibration state, and unschedule paths.
- For caps negotiation debugging, pair `CapsIntersectMode` semantics with `GstCapsFeatures` feature-set transitions.
