# Research: sources/desktop/plasma-workspace/containmentactions/switchdesktop/plasma-containmentactions-switchdesktop.json

Source group: `group-012514-ba596a47e36b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchdesktop/CMakeLists.txt`
- **Purpose:** Builds and installs the `SwitchDesktop` containment action plugin.
- **Important config/symbols:**  
  - `kcoreaddons_add_plugin(...)` defines plugin target `plasma_containmentactions_switchdesktop` from `desktop.cpp`/`desktop.h`.  
  - `INSTALL_NAMESPACE "plasma/containmentactions"` places it in Plasma containment-actions plugin lookup path.  
  - `OUTPUT_NAME org.kde.switchdesktop` sets runtime plugin/binary name.
  - Links `Qt::Widgets`, `Plasma::Plasma`, `PW::LibTaskManager`.
- **Dependencies:** Qt Widgets for `QAction`, Plasma containment-actions API, Plasma Workspace task manager virtual-desktop API.
- **Integration role:** Makes this action discoverable/loadable by Plasma containment action framework.
- **Risks:** Build/runtime failure if `PW::LibTaskManager` ABI or target name changes.
- **Study notes:** Confirm plugin JSON filename and output name match loader expectations across Plasma versions.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchdesktop/Messages.sh`
- **Purpose:** i18n extraction script for translatable strings in this plugin’s `.cpp` files.
- **Important config/symbols:** `$XGETTEXT *.cpp -o $podir/plasma_containmentactions_switchdesktop.pot`.
- **Dependencies:** KDE translation tooling environment variables (`XGETTEXT`, `podir`).
- **Integration role:** Generates POT template consumed by localization pipeline.
- **Risks:** Only scans `*.cpp`; no strings in JSON or other files are extracted by this script.
- **Study notes:** Verify whether plugin metadata localization is handled by a separate KDE metadata translation flow.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchdesktop/desktop.cpp`
- **Purpose:** Runtime behavior for switching virtual desktops via context menu and next/previous actions.
- **Important symbols/configuration:**  
  - `SwitchDesktop : Plasma::ContainmentActions`.  
  - `TaskManager::VirtualDesktopInfo` (`m_virtualDesktopInfo`) is the core state/control interface.  
  - `contextualActions()` dynamically sizes/reuses `QAction` objects in `m_actions`, sets label/data/enabled state.  
  - `switchTo()` activates desktop from triggering action `data()`.  
  - `performNextAction()`/`performPreviousAction()` compute adjacent desktop with optional wrap (`navigationWrappingAround()`).
  - `K_PLUGIN_CLASS_WITH_JSON(..., "plasma-containmentactions-switchdesktop.json")` registers plugin class + metadata.
- **Dependencies:** Qt object/signal system, QAction; TaskManager virtual-desktop model/control; Plasma plugin framework.
- **Integration role:** Bridges Plasma containment action triggers to TaskManager desktop activation requests.
- **Risks:**  
  - If `currentDesktop` is not found, `indexOf()` returns `-1`; “next” falls back to index `0` (implicit behavior), “previous” may return early or wrap to last.  
  - Action labels use zero-based numeric prefix (`0: ...`), which may be user-confusing if one-based numbering is expected.
  - Dual inclusion of `desktop.moc` and `moc_desktop.cpp` is unusual; verify no duplicate moc compilation path.
- **Study notes:** Check how `VirtualDesktopInfo` emits updates and whether this action list is refreshed on desktop topology/name changes without stale UI windows.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchdesktop/desktop.h`
- **Purpose:** Declares `SwitchDesktop` containment-action class interface.
- **Important symbols/configuration:**  
  - Overrides: `contextualActions()`, `performNextAction()`, `performPreviousAction()`.  
  - Slot: `switchTo()`.  
  - State: `QHash<int, QAction *> m_actions`; `TaskManager::VirtualDesktopInfo *const m_virtualDesktopInfo`.
- **Dependencies:** `plasma/containmentactions.h`, Qt container/object macros, forward-declared `QAction` and `VirtualDesktopInfo`.
- **Integration role:** Defines plugin contract with Plasma action framework and encapsulates action caching + desktop control.
- **Risks:** Manual raw-pointer lifetime for cached actions depends on QObject parenting + explicit deletion consistency.
- **Study notes:** `QHash<int, QAction*>` keyed by contiguous indices works, but `QVector`/`QList` could be simpler for strictly index-based storage.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchdesktop/plasma-containmentactions-switchdesktop.json`
- **Purpose:** Plugin metadata, primarily user-visible plugin name with extensive locale translations.
- **Important symbols/configuration:** `KPlugin.Name` and many `Name[locale]` entries.
- **Dependencies:** KDE plugin metadata loader and localization handling for JSON metadata.
- **Integration role:** Provides display name in plugin selection/configuration UIs across languages.
- **Risks:** Metadata is minimal (no description/icon shown here), which may reduce discoverability depending on host UI.
- **Study notes:** Validate whether additional keys (`Description`, `Icon`, categories) are defined elsewhere or intentionally omitted for this plugin.

