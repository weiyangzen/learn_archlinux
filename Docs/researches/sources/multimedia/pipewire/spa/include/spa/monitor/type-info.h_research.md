# Research: sources/multimedia/pipewire/spa/include/spa/monitor/type-info.h

Source group: `group-025554-da8877019cde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/include/spa/monitor/device.h`

- **Purpose**: Defines the core SPA monitor `Device` interface: metadata structures, async event callbacks, method vtable, and helper wrappers for calling methods via `spa_interface`.
- **Important symbols/configuration**:
  - Interface/versioning: `SPA_TYPE_INTERFACE_Device`, `SPA_VERSION_DEVICE`, `SPA_VERSION_DEVICE_METHODS`, `SPA_VERSION_DEVICE_EVENTS`.
  - Device metadata: `struct spa_device_info` with `change_mask`, `flags`, `props`, `params`, `n_params`; change bits like `SPA_DEVICE_CHANGE_MASK_PROPS`.
  - Managed object metadata: `struct spa_device_object_info` and object change mask bits.
  - Event IDs: `SPA_DEVICE_EVENT_INFO`, `..._RESULT`, `..._EVENT`, `..._OBJECT_INFO`.
  - Method IDs/vtable: `add_listener`, `sync`, `enum_params`, `set_param`.
  - Inline wrappers: `spa_device_add_listener/sync/enum_params/set_param` default to `-ENOTSUP` if method missing.
  - Property key constants (`SPA_KEY_DEVICE_*`) standardize dictionary fields (identity, bus/sysfs, vendor/product, form factor, profile, etc.).
- **Dependencies**:
  - Core SPA utility types: `spa_interface`, `spa_hook`, `spa_dict`, `spa_pod/event` and param info types.
  - Relies on `spa_api_method_r(...)` dispatch macro behavior from SPA core.
- **Integration role**:
  - Contract between device providers (udev/alsa/v4l2 backends, etc.) and consumers (session managers, graph/object creators).
  - Enables discovery + configuration lifecycle through listener-driven async results.
- **Risks / sharp edges**:
  - Threading expectation is explicit: callbacks and several methods must run on main thread; misuse can cause races.
  - Versioned structs require correct `.version`; mismatches risk ABI bugs.
  - `props`/`params` pointer ownership/lifetime is implicit; consumers must not assume deep ownership.
  - `enum_params` semantics (return value vs async result callback) can be misinterpreted.
- **Study notes**:
  - Read this as SPA’s equivalent of a COM-style interface: small object header + methods table + event hooks.
  - `sync(seq)` is the barrier primitive for ordering earlier async operations.

---

### `sources/multimedia/pipewire/spa/include/spa/monitor/event.h`

- **Purpose**: Declares device-specific event IDs/properties for `SPA_TYPE_EVENT_Device` payloads.
- **Important symbols/configuration**:
  - Event enum: `SPA_DEVICE_EVENT_ObjectConfig`.
  - Macros: `SPA_DEVICE_EVENT_ID(ev)`, `SPA_DEVICE_EVENT_INIT(id)`.
  - Property keys for device events: `SPA_EVENT_DEVICE_Object` (Int object id), `SPA_EVENT_DEVICE_Props` (`SPA_TYPE_OBJECT_Props`).
- **Dependencies**:
  - `spa/pod/event.h` for generic event object/id machinery.
- **Integration role**:
  - Provides typed schema for events sent through the generic `device_events.event` callback from `device.h`.
- **Risks / sharp edges**:
  - Naming overlap with `SPA_DEVICE_EVENT_*` in `device.h` (callback event kinds) vs this file’s event payload IDs can confuse readers.
- **Study notes**:
  - Distinguish two layers:
    - `device.h` event callbacks (`info/result/event/object_info`)
    - this file’s content-type of the `event` callback payload.

---

### `sources/multimedia/pipewire/spa/include/spa/monitor/type-info.h`

- **Purpose**: Registers reflection/type-info tables for device event IDs and properties.
- **Important symbols/configuration**:
  - Type namespace strings: `SPA_TYPE_INFO_DeviceEvent`, `..._BASE`.
  - Tables:
    - `spa_type_device_event_id[]` maps `SPA_DEVICE_EVENT_ObjectConfig`.
    - `spa_type_device_event[]` maps event properties (`Object`, `Props`) and links enum table.
- **Dependencies**:
  - `spa/utils/type-info.h` reflection infra.
  - `spa/monitor/event.h` constants.
- **Integration role**:
  - Enables runtime introspection/debug tooling to render IDs and property names/types.
- **Risks / sharp edges**:
  - Arrays are `static const` in header: each TU gets a copy (normal for this style, but relevant for size/symbol expectations).
  - Any enum/property additions require synchronized updates here or introspection becomes stale/incomplete.
- **Study notes**:
  - This is metadata only; behavior is elsewhere. Keep in sync with `event.h` as a maintenance rule.

---

### `sources/multimedia/pipewire/spa/include/spa/monitor/utils.h`

- **Purpose**: Utility helpers around device param enumeration and event emission.
- **Important symbols/configuration**:
  - `struct spa_result_device_params_data`: state bundle for synchronous-style param fetch.
  - `spa_result_func_device_params(...)`: copies returned pod into caller’s `spa_pod_builder` and records `next`.
  - `spa_device_enum_params_sync(...)`: convenience wrapper that:
    - adds temporary listener,
    - requests one param via `spa_device_enum_params(..., max=1, ...)`,
    - removes listener,
    - returns `1` with `*param/*index` updated, else `0`/error.
  - Emit macros: `spa_device_emit_*` wrappers over `spa_hook_list_call_simple`.
- **Dependencies**:
  - `spa/pod/builder.h` and `spa/monitor/device.h`.
  - Hook/listener dispatch API from SPA utils.
- **Integration role**:
  - Bridges async result callback model into iterative sync-like enumeration loops.
  - Standardizes event emission for implementers of device backends.
- **Risks / sharp edges**:
  - “Sync” helper still depends on callback delivery during call; behavior relies on backend honoring call-thread/event-thread expectations.
  - Builder buffer management is caller responsibility; insufficient space yields no param copy.
  - Listener lifecycle is short-lived; deferred async results after removal won’t be captured.
- **Study notes**:
  - This helper is best for “pull one param at a time” patterns with controlled execution context.
  - Check return tri-state carefully: `<0` error, `0` no item, `1` item produced.

