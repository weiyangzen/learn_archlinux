# Research: sources/gaming/wine/dlls/cfgmgr32/cfgmgr32_private.h

Source group: `group-018510-36a79f95d692`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/cfgmgr32/Makefile.in`
- **Purpose**: Build definition for Wine’s `cfgmgr32.dll` (Windows Configuration Manager API surface).
- **Important configuration/symbols**:
  - `MODULE = cfgmgr32.dll`
  - `IMPORTLIB = cfgmgr32`
  - `IMPORTS = advapi32 rpcrt4 sechost`
  - `SOURCES = cfgmgr32.c devobject.c notification.c`
- **Dependencies**:
  - `advapi32` for registry/config manager related Win32 APIs.
  - `rpcrt4` / `sechost` likely for broader runtime/export dependency closure.
- **Integration role**: Declares compilation unit boundaries; confirms this DLL is split into core CM APIs, DevQuery APIs, and notification APIs.
- **Risks**: Import list must stay aligned with implementation growth; missing import can fail link/runtime.
- **Study notes**: Use this file as entry point for module composition and external DLL dependency mapping.

## `sources/gaming/wine/dlls/cfgmgr32/cfgmgr32.c`
- **Purpose**: Main implementation of many `CM_*` APIs (class enumeration, device/devnode/device-interface property retrieval, key opening, ID list APIs, devnode lookup/cache).
- **Important symbols/configuration**:
  - Registry roots/prefixes: `Control\\Class`, `Control\\DeviceClasses`, `Enum`.
  - Key helpers: `cache_root_key`, `open_key`, `open_*_key`.
  - Property pipeline: `struct property`, `init_property`, `query_property`, `query_named_property`, `return_property*`.
  - Property maps: `class_properties[]`, `device_interface_properties[]`, `device_properties[]`.
  - Enumeration helpers: `enum_device_interfaces`, `enum_devices`, `enum_*_instances`.
  - Devnode cache/state: `devnodes`, `devnode_cs`, `devnodes_lookup/append`.
  - Error mapping: `map_error`, `map_error_node`, `CM_MapCrToWin32Err`.
- **Dependencies**:
  - Internal header `cfgmgr32_private.h`.
  - `devpkey.h` key constants.
  - Win32 registry APIs (`Reg*`), Unicode/ANSI conversions, critical sections/interlocked ops.
- **Integration role**:
  - Core bridge from Windows CM API contracts to Wine registry-backed device model.
  - Exposes APIs listed as non-stub in `.spec`.
  - Supports `devobject.c` by providing device-interface enumeration/property helpers.
- **Risks**:
  - Many APIs are stubbed/partial (`FIXME` paths, machine-remote not implemented).
  - Some semantics are simplified (flag handling often logs FIXME but continues).
  - Potential buffer/format edge sensitivity due to heavy string/path assembly.
  - Caching of opened root keys uses global state; correctness relies on lifecycle assumptions.
- **Study notes**:
  - Best read flow: helpers -> property maps -> class/device/interface query paths -> public `CM_*` wrappers.
  - Compare behavior against Windows for unsupported flags and subtle return-code mapping.

## `sources/gaming/wine/dlls/cfgmgr32/cfgmgr32.spec`
- **Purpose**: Export table declaration for `cfgmgr32.dll` (stdcall signatures + stub markers).
- **Important symbols/configuration**:
  - Large API surface declared; only subset implemented in C files.
  - `@ stub` marks not-yet-implemented exports.
  - `@ stdcall ...` marks callable entrypoints and argument ABI.
- **Dependencies**:
  - Must match C symbol names/signatures in `cfgmgr32.c`, `devobject.c`, `notification.c`.
- **Integration role**:
  - ABI contract for Windows app compatibility.
  - Governs what callers can resolve even when behavior is stubbed.
- **Risks**:
  - Signature mismatch here vs C implementation can cause hard runtime issues.
  - Stubs returning success/failure inconsistently may confuse applications.
- **Study notes**:
  - Use as implementation coverage checklist: implemented `stdcall` vs `stub`.
  - Good source for prioritizing missing APIs by compatibility impact.

## `sources/gaming/wine/dlls/cfgmgr32/cfgmgr32_private.h`
- **Purpose**: Internal shared header for cfgmgr32 module components.
- **Important symbols/configuration**:
  - Debug helpers: `debugstr_DEVPROPKEY`, `debugstr_DEVPROPCOMPKEY`, `debugstr_device_interface`.
  - Core structs: `struct property`, `struct device_interface`.
  - Flags: `PROP_FLAG_ANSI`, `PROP_FLAG_BINARY`.
  - Cross-file function contracts: property init/query helpers, interface key/property functions, enumeration callback type.
- **Dependencies**:
  - Pulls Win32/Wine headers (`cfgmgr32.h`, `setupapi.h`, `devquery.h`, `wine/rbtree.h`, `wine/plugplay.h` etc.).
- **Integration role**:
  - Defines shared data model and function interfaces between `cfgmgr32.c`, `devobject.c`, `notification.c`.
- **Risks**:
  - Tight coupling: struct layout or contract changes ripple across all translation units.
- **Study notes**:
  - Reference this first before analyzing inter-file calls; it defines the internal API boundary.

## `sources/gaming/wine/dlls/cfgmgr32/devobject.c`
- **Purpose**: Implements DevQuery-style object/property APIs (`DevGetObjects*`, `DevCreateObjectQuery*`, `DevGetObjectProperties*`, property filtering and async update flow).
- **Important symbols/configuration**:
  - Property/filter logic: `devproperty_compare`, `devprop_filter_eval_compare`, `devprop_filters_validate`, recursive logical grouping.
  - Enumeration bridge: `enum_dev_objects*` using `enum_device_interfaces(...)` from `cfgmgr32.c`.
  - Selection/all-properties mechanics: `copy_device_interface_property_keys`, `select_properties`.
  - Query runtime: `device_query_context` (refcount, CS, known iface RB tree, state machine, notification handle).
  - Async callbacks: threadpool-based state/add/update notifications.
- **Dependencies**:
  - Internal helpers from `cfgmgr32.c` via `cfgmgr32_private.h`.
  - Wine RB tree (`wine/rbtree.h`), threadpool callbacks, CM notification APIs.
- **Integration role**:
  - Higher-level object-query API layer on top of low-level registry-backed device/interface APIs.
  - Connects enumeration and live-update notifications into DevQuery callback model.
- **Risks**:
  - Filter support is partial (unsupported operators/logical/list modes produce FIXMEs/limited behavior).
  - Async lifecycle complexity (state transitions, refcounts, cancellation paths) is concurrency-sensitive.
  - Some object types unsupported; currently focused on device-interface objects.
- **Study notes**:
  - Track lifecycle: create context -> async enumerate -> optional register CM notification -> close/unregister.
  - Review memory ownership carefully (`DevFreeObjectProperties`, transfer of `props` pointers in callbacks).

## `sources/gaming/wine/dlls/cfgmgr32/notification.c`
- **Purpose**: Implements `CM_Register_Notification` and `CM_Unregister_Notification` and translates lower-level device broadcasts into `CM_NOTIFY_*` callbacks.
- **Important symbols/configuration**:
  - `struct cm_notify_context` with magic guard (`CM_NOTIFY_CONTEXT_MAGIC`), callback, user data.
  - `devnotify_callback`: maps DBT events (`DBT_DEVICEARRIVAL`, `DBT_DEVICEREMOVECOMPLETE`, `DBT_CUSTOMEVENT`) to CM actions and marshals `CM_NOTIFY_EVENT_DATA`.
  - `create_notify_context`: builds appropriate `DEV_BROADCAST_*` filters and registers through `I_ScRegisterDeviceNotification`.
- **Dependencies**:
  - `wine/exception.h` for guarded unregister path.
  - Plug-and-play notification backend (`I_ScRegisterDeviceNotification`, `I_ScUnregisterDeviceNotification`).
- **Integration role**:
  - Notification substrate used directly by CM APIs and by `devobject.c` for DevQuery live updates.
- **Risks**:
  - Only subset of filter/action types supported (device-instance notifications explicitly not implemented).
  - Incorrect event payload sizing/marshalling would break callbacks; path currently manual and size-sensitive.
- **Study notes**:
  - Check event/action mappings against native behavior, especially removal/custom-event nuances.
  - Magic-value and SEH guard in unregister are defensive but indicate unsafe external handle input expectations.

