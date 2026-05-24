# Research: sources/desktop/plasma-workspace/containmentactions/switchwindow/plasma-containmentactions-switchwindow.json

Source group: `group-012515-ebccbea16aee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchwindow/CMakeLists.txt`
- **Purpose:** Build and install the `Switch Window` Plasma containment action plugin.
- **Important symbols/config:**  
  - `TRANSLATION_DOMAIN="plasma_containmentactions_switchwindow"` for i18n context.  
  - `switchwindow_SRCS` includes `switch.cpp`, `switch.h`, plus `config.ui` via `ki18n_wrap_ui`.  
  - Plugin target: `plasma_containmentactions_switchwindow` in install namespace `plasma/containmentactions`.  
  - Runtime output name forced to `switchwindow`.
- **Dependencies:** `Qt::Widgets`, `Plasma::Plasma`, `KF6::I18n`, `PW::LibTaskManager`.
- **Integration role:** Registers a loadable Plasma plugin with UI + task manager linkage.
- **Risks:** Tight ABI/runtime dependency on `PW::LibTaskManager` and Plasma plugin metadata naming consistency.
- **Study notes:** Check that output name, JSON metadata filename, and plugin class macro stay aligned during refactors.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchwindow/Messages.sh`
- **Purpose:** Extract translatable strings for this plugin.
- **Important symbols/config:**  
  - `$EXTRACTRC *.ui >> rc.cpp` extracts UI XML strings.  
  - `$XGETTEXT *.cpp -o $podir/plasma_containmentactions_switchwindow.pot` extracts C++ strings into POT.
- **Dependencies:** KDE translation tooling environment (`EXTRACTRC`, `XGETTEXT`, `podir`).
- **Integration role:** Feeds localization pipeline for both config UI and runtime labels.
- **Risks:** Assumes shell vars/tools are present; wildcard-only scope may miss strings if files move.
- **Study notes:** Keep POT filename synchronized with translation domain/plugin component naming.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchwindow/config.ui`
- **Purpose:** Configuration UI for menu display mode.
- **Important symbols/config:** Three radio buttons:  
  - `flatButton`: all windows in one list  
  - `subButton`: submenu per desktop  
  - `curButton`: current desktop only
- **Dependencies:** Qt Designer `.ui` generation into `ui_config.h`.
- **Integration role:** Backing UI for `createConfigurationInterface()` and `configurationAccepted()` in `SwitchWindow`.
- **Risks:** Behavior depends on code mapping from checked radio to enum; text changes require i18n extraction.
- **Study notes:** No logic here; only widget IDs and labels matter to code contract.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchwindow/plasma-containmentactions-switchwindow.json`
- **Purpose:** KDE plugin metadata and localized display name catalog.
- **Important symbols/config:**  
  - `KPlugin.Name` with many locale variants.  
  - `"X-Plasma-HasConfigurationInterface": true` declares settings UI availability.
- **Dependencies:** KPlugin metadata loader and Plasma plugin discovery.
- **Integration role:** Bound by `K_PLUGIN_CLASS_WITH_JSON(...)` in `switch.cpp` for runtime registration.
- **Risks:** Metadata filename/key mismatch breaks plugin loading or config UI exposure.
- **Study notes:** Functional behavior is not here; this is discovery/UX metadata only.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchwindow/switch.cpp`
- **Purpose:** Main implementation of the containment action: builds window-switch menus and next/previous switching behavior.
- **Important symbols/config:**  
  - Static shared state: `s_activityInfo`, `s_tasksModel`, `s_instanceCount`.  
  - Menu mode handling: `AllFlat`, `DesktopSubmenus`, `CurrentDesktop`.  
  - Config I/O: `restore()` reads `mode`; `save()` writes it.  
  - UI wiring: `createConfigurationInterface()`, `configurationAccepted()`.  
  - Core behavior: `makeMenu()`, `contextualActions()`, `switchTo()`, `doSwitch(up)`.
- **Dependencies:**  
  - TaskManager models/info (`TasksModel`, `AbstractTasksModel`, `ActivityInfo`, `VirtualDesktopInfo`).  
  - Qt actions/menus/model index APIs.  
  - Plasma containment action interface and KPlugin factory macro.
- **Integration role:** Bridges Plasma context-action framework to TaskManager window model, including activity and virtual desktop filtering.
- **Risks:**  
  - Global static model lifetime is manual; misuse could cause stale pointers if lifecycle assumptions change.  
  - `doSwitch()` navigates raw model rows and does not filter non-window rows there; behavior depends on model ordering/content guarantees.  
  - Action identity uses `WinIdList` equality; edge cases possible if IDs are non-unique/transient.
- **Study notes:** Understand two UX paths separately: contextual menu generation vs direct next/previous cycling; they share model but differ in filtering logic.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchwindow/switch.h`
- **Purpose:** Declares `SwitchWindow` plugin class API/state.
- **Important symbols/config:**  
  - Inherits `Plasma::ContainmentActions`.  
  - Overrides: `restore`, `createConfigurationInterface`, `configurationAccepted`, `save`, `performNextAction`, `performPreviousAction`, `contextualActions`.  
  - Slot: `switchTo(QAction*)`.  
  - Enum `MenuMode` defines persisted/display behavior modes.
- **Dependencies:** Generated `ui_config.h`, Plasma containment action base class, forward-declared TaskManager types.
- **Integration role:** Contract surface consumed by Plasma plugin system and implemented in `switch.cpp`.
- **Risks:** Static shared pointers in class-level state increase coupling across plugin instances.
- **Study notes:** Header is thin but critical for lifecycle and override contract; enum order impacts config value compatibility.

