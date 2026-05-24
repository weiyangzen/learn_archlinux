# Research: sources/input/fcitx5/src/modules/notifications/notifications.conf.in.in

Source group: `group-022620-3a4a18cd85ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/src/modules/notifications/CMakeLists.txt`
- **Purpose**: Builds and exports the `notifications` Fcitx5 addon, with DBus-gated compilation and addon metadata generation.
- **Important symbols/config**:
  - `if (ENABLE_DBUS)`: only builds/installs the shared addon target when DBus support is enabled.
  - `add_fcitx5_addon(notifications notifications.cpp)` and `target_link_libraries(... Fcitx5::Core Fcitx5::Module::DBus)`.
  - `configure_file(...)` + `fcitx5_translate_desktop_file(...)` generate final addon config from template.
  - `fcitx5_export_module(Notifications TARGET notifications ...)` exports module API/header.
- **Dependencies**: Fcitx5 core CMake macros, DBus module, install dir vars (`FCITX_INSTALL_ADDONDIR`, `FCITX_INSTALL_PKGDATADIR`).
- **Integration role**: Connects code (`notifications.cpp/.h`) with runtime addon discovery via generated `notifications.conf`.
- **Risks**:
  - `fcitx5_export_module(... TARGET notifications ...)` is outside `if (ENABLE_DBUS)`; if target is absent when DBus is off, behavior depends on macro robustness.
- **Study notes**: Verify how `fcitx5_export_module` handles missing targets in non-DBus builds.

## `sources/input/fcitx5/src/modules/notifications/notifications.conf.in.in`
- **Purpose**: Template for addon metadata consumed by Fcitx5 addon loader.
- **Important symbols/config**:
  - `[Addon]`: `Name=Notification`, `Library=libnotifications`, `Category=Module`, `OnDemand=True`, `Configurable=True`.
  - `Type=@FCITX_ADDON_TYPE@`, `Version=@PROJECT_VERSION@` replaced at configure time.
  - `[Addon/Dependencies]`: requires `core:@PROJECT_VERSION@` and `dbus`.
- **Dependencies**: Build-time substitution from CMake; runtime dependency on core + DBus addon availability.
- **Integration role**: Declares load policy and dependency graph for runtime addon manager.
- **Risks**: Strict dependency on `dbus` means module is unusable if DBus addon missing/misconfigured.
- **Study notes**: Compare with other module `.conf.in.in` files to confirm consistent dependency naming/versioning.

## `sources/input/fcitx5/src/modules/notifications/notifications.cpp`
- **Purpose**: Implements notification transport over `org.freedesktop.Notifications`, including send/replace/close flows and “don’t show again” tip behavior.
- **Important symbols/config**:
  - DBus constants: `NOTIFICATIONS_SERVICE_NAME`, interface/path.
  - Constructor wiring:
    - gets DBus bus from addon manager,
    - installs signal matches for `ActionInvoked` and `NotificationClosed`,
    - watches notification service ownership changes and refreshes capabilities via `GetCapabilities`.
  - State/mapping:
    - `items_` (internal notification records),
    - `globalToInternalId_` mapping DBus IDs to internal IDs,
    - `epoch_` and `internalId_` reset on service restart.
  - Core API:
    - `sendNotification()` wrapper -> `sendNotificationInternal(...)`,
    - `closeNotification(internalId)`,
    - `showTip(tipId, ...)` with hidden-tip persistence and transient hint.
- **Dependencies**: Fcitx addon framework, DBus module APIs (`dbus_public.h`), icon theme normalization, config INI parsing/saving, i18n macro `_()`.
- **Integration role**: Runtime bridge used by other Fcitx components through exported addon functions from `notifications_public.h`.
- **Risks**:
  - `int internalId = internalId_;` narrows from `uint64_t`; potential overflow/aliasing under very long runtimes.
  - Async/state race surfaces are handled defensively (`find(...)` checks), but callback ordering is still event-loop dependent.
  - `hiddenNotifications_` persisted from unordered set, so config write order may be non-deterministic.
- **Study notes**:
  - Confirm DBus hint emission: transient path uses array container + dict entry; worth validating serialized shape against spec expectations.
  - Test service restart behavior: pending notifications are dropped intentionally when daemon owner changes.

## `sources/input/fcitx5/src/modules/notifications/notifications.h`
- **Purpose**: Declares module config, notification item state, and `Notifications` addon class public/private API.
- **Important symbols/config**:
  - `FCITX_CONFIGURATION(NotificationsConfig, hiddenNotifications)` defines persisted “do not show” IDs.
  - `NotificationItem` stores `globalId_`, internal ID, action/closed callbacks, pending async `slot_`.
  - Exported addon functions via `FCITX_ADDON_EXPORT_FUNCTION` for send/showTip/close.
  - Internal helpers: `find`, `findByGlobalId`, `removeItem`.
- **Dependencies**: Fcitx configuration system, DBus bus/watcher/slot types, addon base classes, capability enum/callback types from `notifications_public.h`.
- **Integration role**: Contract between implementation and addon framework; determines callable surface for other modules.
- **Risks**:
  - Raw pointers (`instance_`, `dbus_`, `bus_`) assume external lifetime guarantees from framework.
  - ID type mix (`lastTipId_` as `int`, DBus/global IDs as `uint32_t`, internal IDs as `uint64_t`) increases conversion-risk surface.
- **Study notes**: Track ownership/lifetime guarantees from `AddonManager` and DBus module to confirm pointer safety assumptions.

## `sources/input/fcitx5/src/modules/notifications/notifications_public.h`
- **Purpose**: Public cross-module API for invoking notification features from other addons/components.
- **Important symbols/config**:
  - `enum class NotificationsCapability`: `Actions`, `Markup`, `Link`, `Body`.
  - Callback typedefs:
    - `NotificationActionCallback(std::string actionKey)`,
    - `NotificationClosedCallback(uint32_t reason)`.
  - `FCITX_ADDON_DECLARE_FUNCTION` declarations:
    - `sendNotification(...) -> uint32_t` (returns internal ID),
    - `showTip(...)`,
    - `closeNotification(uint64_t)`.
- **Dependencies**: Fcitx addon macro system and base addon headers; STL functional/string/vector.
- **Integration role**: Stable ABI/API-facing header used by callers without needing implementation internals.
- **Risks**:
  - Capability enum currently mirrors only subset of freedesktop capabilities; callers must not assume completeness.
  - Public callback semantics depend on DBus signal delivery; missed signals (daemon restart) may leave callers without closure callbacks.
- **Study notes**: Review call sites to ensure they treat returned ID as module-internal handle, not DBus notification ID.

