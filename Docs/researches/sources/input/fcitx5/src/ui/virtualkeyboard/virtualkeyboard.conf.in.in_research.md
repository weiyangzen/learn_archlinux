# Research: sources/input/fcitx5/src/ui/virtualkeyboard/virtualkeyboard.conf.in.in

Source group: `group-022636-df80310a6071`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/ui/virtualkeyboard/CMakeLists.txt`
- **Purpose**: Builds and installs the `virtualkeyboard` fcitx5 addon and generates its runtime addon metadata file.
- **Important symbols/config**:
  - `add_fcitx5_addon(virtualkeyboard virtualkeyboard.cpp)` defines addon target.
  - `target_link_libraries(...)` links `Fcitx5::Core`, DBus module, NotificationItem module.
  - `configure_file(... @ONLY)` + `fcitx5_translate_desktop_file(...)` generates `virtualkeyboard.conf` from template.
  - Installs binary to `FCITX_INSTALL_ADDONDIR` and config to `${FCITX_INSTALL_PKGDATADIR}/addon`.
- **Dependencies**: CMake fcitx5 addon macros/functions and the linked fcitx5 components.
- **Integration role**: Declares this module as a loadable UI addon and ensures addon metadata is present for fcitx discovery/loading.
- **Risks**:
  - Mismatch between template `Library=libvirtualkeyboard` and actual built artifact naming would break runtime loading.
  - Missing install destinations or wrong component packaging could hide addon/config at runtime.
- **Study notes**: This file is the packaging/registration entry point; runtime behavior is all in `virtualkeyboard.cpp/.h`.

### `sources/input/fcitx5/src/ui/virtualkeyboard/virtualkeyboard.conf.in.in`
- **Purpose**: Template for addon manifest consumed by fcitx addon manager.
- **Important symbols/config**:
  - `[Addon]`: `Name`, `Comment`, `Type`, `Library`, `Category=UI`, `UIType=OnScreenKeyboard`, `OnDemand=True`, `UIPriority=0`.
  - Version/type placeholders: `@PROJECT_VERSION@`, `@FCITX_ADDON_TYPE@`.
  - `[Addon/Dependencies]`: `dbus` and versioned `core`.
- **Dependencies**: Declares runtime dependency on DBus addon and core.
- **Integration role**: Controls how fcitx classifies and loads this addon (UI addon, on-demand, onscreen keyboard type).
- **Risks**:
  - Incorrect dependency names/versions can prevent activation.
  - `OnDemand=True` means behavior depends on explicit usage/events; debugging load timing may be non-obvious.
- **Study notes**: Compare dependency list here with CMake link libraries and dependency loader macros in header for consistency.

### `sources/input/fcitx5/src/ui/virtualkeyboard/virtualkeyboard.cpp`
- **Purpose**: Implements virtual keyboard UI backend bridge via DBus:
  - exposes control API (`show/hide/toggle`) for fcitx,
  - exposes backend API for keyboard clients to inject key/candidate actions,
  - syncs preedit/candidate/input-method state to an external virtual keyboard service.
- **Important symbols/config**:
  - DBus names/interfaces:
    - Backend service: `org.fcitx.Fcitx5.VirtualKeyboardBackend` / `...Backend1`
    - Remote keyboard service: `org.fcitx.Fcitx5.VirtualKeyboard` / `...VirtualKeyboard1`
  - `VirtualKeyboardService`: local DBus object exposing `ShowVirtualKeyboard`, `HideVirtualKeyboard`, `ToggleVirtualKeyboard`.
  - `VirtualKeyboardBackend`: DBus object handling:
    - `SetVirtualKeyboardFunctionMode` (validates mode),
    - `ProcessKeyEvent` (routes through `virtualKeyboardEvent` in limited mode or regular `keyEvent`, then `forwardKey` fallback),
    - candidate selection/paging.
  - `VirtualKeyboard` lifecycle:
    - ctor watches remote service owner changes; sets availability/visibility.
    - `resume()` registers backend DBus object/name and event watchers.
    - `suspend()` disables notification item, hides keyboard, unregisters runtime pieces.
  - UI sync methods: `updatePreeditArea`, `updatePreeditCaret`, `updateCandidateArea`, IM activation/deactivation/list-change notifications.
- **Dependencies**:
  - Fcitx core abstractions: `Instance`, `InputContext`, `CandidateList`, `UserInterfaceManager`, event system.
  - DBus module (`IDBusModule::bus`, object vtables, service watcher).
  - NotificationItem addon.
  - UTF-8 utility for preedit cursor conversion.
- **Integration role**:
  - Acts as adapter between fcitx internal input pipeline and an external DBus virtual keyboard frontend.
  - Maintains UI availability/visibility state so `UserInterfaceManager` can reflect virtual keyboard status.
  - Enforces keyboard mode transitions (`OnScreenKeyboard` vs `PhysicalKeyboard`) based on explicit virtual keyboard use and physical key events.
- **Risks**:
  - Several DBus `msg.send()` calls have no visible error handling; silent failures may desync UI/backend state.
  - `catch (...)` in candidate selection/bulk extraction hides root causes.
  - Uses `mostRecentInputContext()`; behavior may be wrong if multiple contexts race or focus changes quickly.
  - `processVisibilityEvent` is a no-op, so external visibility signals are ignored.
  - Candidate update for pageable lists passes `pageIndex=-1` always; may limit frontend pagination fidelity.
- **Study notes**:
  - Key path to trace end-to-end: remote client `ProcessKeyEvent` -> `VirtualKeyboardBackend::processKeyEvent` -> `InputContext` handlers -> `forwardKey` fallback.
  - Availability is strictly tied to DBus name ownership of `org.fcitx.Fcitx5.VirtualKeyboard`; useful for debugging service startup issues.
  - Physical key detection (`KeyState::Virtual` filter) is central to auto mode switching.

### `sources/input/fcitx5/src/ui/virtualkeyboard/virtualkeyboard.h`
- **Purpose**: Declares `VirtualKeyboard` addon class implementing `VirtualKeyboardUserInterface`.
- **Important symbols/config**:
  - Public UI contract overrides: `suspend`, `resume`, `available`, `update`, `showVirtualKeyboard`, `hideVirtualKeyboard`, `isVirtualKeyboardVisible`.
  - Internal control helpers: forced show/hide, toggle, input-panel and candidate/preedit update methods.
  - Dependency loaders:
    - `FCITX_ADDON_DEPENDENCY_LOADER(dbus, ...)`
    - `FCITX_ADDON_DEPENDENCY_LOADER(notificationitem, ...)`
  - State fields: `available_`, `visible_`, DBus bus/watcher/proxy/service, event handler registrations.
- **Dependencies**: fcitx addon system, instance/UI APIs, DBus service watcher.
- **Integration role**: Defines addon boundary and state needed to participate in fcitx UI manager and event loop.
- **Risks**:
  - Raw `Instance *` and `dbus::Bus *` assume external lifetime guarantees; misuse would be catastrophic.
  - Availability/visibility are decoupled booleans; bugs can occur if transitions are not kept consistent with DBus/service state.
- **Study notes**: Header clearly separates externally visible UI API from DBus/event plumbing, making it the quickest map before diving into `.cpp` logic.

