# Research: sources/desktop/plasma-workspace/applets/appmenu/appmenuapplet.cpp

Source group: `group-012427-49d385faac18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/plasma-workspace/applets/appmenu/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/appmenu/CMakeLists.txt)
- **Purpose:** Build definition for Plasma applet `org.kde.plasma.appmenu` (Global Menu widget).
- **Important symbols/config:** `TRANSLATION_DOMAIN` set to `plasma_applet_org.kde.plasma.appmenu`; `plasma_add_applet(...)` wires QML (`configGeneral.qml`, `config.qml`, `main.qml`, `MenuDelegate.qml`), C++ (`appmenuapplet.cpp`, `appmenumodel.cpp`), and `main.xml` config resource.
- **Dependencies:** Qt Core/Widgets/Quick/DBus, Plasma framework, KF6 WindowSystem + I18n, `PW::LibTaskManager`, `dbusmenuqt`.
- **Integration role:** Connects UI/QML layer to DBus-driven menu model + applet controller; links task manager for active-window menu discovery.
- **Risks:** Build/runtime coupling is strong; missing `dbusmenuqt` or taskmanager libs will break functionality.

## [sources/desktop/plasma-workspace/applets/appmenu/Messages.sh](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/appmenu/Messages.sh)
- **Purpose:** Translation extraction script.
- **Important symbols/config:** Uses `$XGETTEXT` over `*.js`, `*.qml`, `*.cpp`, outputs POT to `$podir/plasma_applet_org.kde.plasma.appmenu.pot`.
- **Dependencies:** gettext tooling + KDE localization env vars.
- **Integration role:** Feeds i18n pipeline for applet strings across QML/JS/C++.
- **Risks:** Backtick + `find` expression is simple but can be brittle with unusual filenames/spaces.

## [sources/desktop/plasma-workspace/applets/appmenu/appmenuapplet.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/appmenu/appmenuapplet.cpp)
- **Purpose:** Runtime controller for menu popup behavior and applet-level DBus service presence.
- **Important symbols/config:**  
  `s_refs` (static instance/ref counter), `viewService()` (`org.kde.kappmenuview`), `trigger(...)`, `createMenu(...)`, `eventFilter(...)`, `onMenuAboutToHide()`, `edgeFromLocation(...)`.
- **Dependencies:** QMenu/QAction, QQuickItem/QQuickWindow, DBus session bus, Plasma location API, model role `AppMenuModel::ActionRole`.
- **Integration role:** Bridges QML interaction (button/grid/index) with actionable `QMenu` popup behavior; registers/unregisters view DBus service depending on applet destroyed state; emits `requestActivateIndex` for keyboard/mouse hover navigation.
- **Risks:**  
  `trigger()` assumes `m_model` is usable (limited null guarding); TODO/FIXME markers show known gaps (submenu handling, repeated connects, RTL handling, panel margin/Fitt’s law issue). Manual action migration between source menu and temporary menu is complex and prone to subtle ownership/state bugs.
- **Study notes:** Focus on full-vs-compact mode differences and why FullView clones action containers into `m_currentMenu`.

## [sources/desktop/plasma-workspace/applets/appmenu/appmenuapplet.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/appmenu/appmenuapplet.h)
- **Purpose:** Applet public interface exposed to QML and Plasma runtime.
- **Important symbols/config:** Q_PROPERTIES for `model`, `view`, `currentIndex`, `buttonGrid`; enum `ViewType { FullView, CompactView }`; slot `trigger(QQuickItem*, int)`; signal `requestActivateIndex(int)`.
- **Dependencies:** `Plasma::Applet`, `QAbstractItemModel`, `QPointer`, `QMenu`, `QQuickItem`.
- **Integration role:** Defines state contract between QML and C++ popup/navigation logic.
- **Risks:** State is distributed across multiple pointers (`m_currentMenu`, `m_sourceMenu`, `m_model`, `m_buttonGrid`), so lifecycle/order issues are possible if QML/model switches quickly.

## [sources/desktop/plasma-workspace/applets/appmenu/appmenumodel.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/appmenu/appmenumodel.cpp)
- **Purpose:** Active-window application-menu model backed by DBusMenu importer and task manager.
- **Important symbols/config:**  
  `AppMenuModel` (`QAbstractListModel`), roles `MenuRole`/`ActionRole`, `updateApplicationMenu(...)`, `onActiveWindowChanged()`, `flatActionList()`, `modelNeedsUpdate` queued-reset pattern, `KDBusMenuImporter::iconForName`.
- **Dependencies:** `TaskManager::TasksModel`, `DBusMenuImporter` (`dbusmenuqt`), `QDBusServiceWatcher`, `KWindowSystem`, Qt widget actions for search UI.
- **Integration role:** Watches active task/window menu DBus identifiers, imports menu tree, exposes top-level actions to QML/appmenu applet, and routes activation requests back to UI.
- **Risks:**  
  Model refresh is coarse (`beginResetModel/endResetModel`) and may cause UI churn; multiple lambda connections per imported action can grow with frequent menu changes; TODO notes indicate incomplete submenu activation support. Wayland-only search path creates behavior divergence from X11 by design.
- **Study notes:** Key behavior hinge is containment status guard (`AcceptingInputStatus`) to avoid panel focus stealing menu source.

## [sources/desktop/plasma-workspace/applets/appmenu/appmenumodel.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/appmenu/appmenumodel.h)
- **Purpose:** Declares QML-exposed list model for global app menu state/actions.
- **Important symbols/config:** QML element registration (`QML_ELEMENT`), properties `menuAvailable`, `visible`, `allScreens`, `containmentStatus`, `screenGeometry`; signals `requestActivateIndex`, `modelNeedsUpdate`.
- **Dependencies:** `KWindowSystem`, `tasksmodel.h`, Plasma containment types, Qt model/view core.
- **Integration role:** API boundary for QML/UI to consume menu entries and control filtering by screen/containment state.
- **Risks:** `setallScreens` naming is non-standard style; visibility/menu availability state can desync conceptually if future changes skip current update pathways.

## [sources/desktop/plasma-workspace/applets/appmenu/main.xml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/appmenu/main.xml)
- **Purpose:** KConfigXT schema for applet settings.
- **Important symbols/config:** `Appearance.compactView` (default `false`), `Appearance.allScreens` (default `true`).
- **Dependencies:** KDE kcfg tooling/runtime config binding.
- **Integration role:** Supplies persistent config consumed by QML/C++ applet/model behavior.
- **Risks:** Only two toggles; UX and behavior complexity in C++ may not be fully configurable.

## [sources/desktop/plasma-workspace/applets/appmenu/metadata.json](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/appmenu/metadata.json)
- **Purpose:** Plasma plugin metadata/manifest.
- **Important symbols/config:** Plugin identity (`Name: Global Menu`, `Icon: show-menu`), category (`Windows and Tasks`), bug URL, website, form factor (`desktop`), API minimum (`X-Plasma-API-Minimum-Version: 6.0`), GPL license metadata, extensive i18n fields.
- **Dependencies:** Plasma plugin loader/metadata parser.
- **Integration role:** Declares discovery/presentation attributes for widget chooser and runtime compatibility.
- **Risks:** Compatibility constrained by Plasma API minimum; metadata localization breadth increases maintenance overhead for consistency.

## Cross-file study notes
- DBus service ownership is applet-instance-count driven in `AppMenuApplet`, while menu content sourcing is active-window DBus-driven in `AppMenuModel`; this split is central.
- `ActionRole` is the core bridge: model emits `QAction*`, applet turns that into popup menus or direct triggers.
- Known technical debt is explicit via TODO/FIXME comments (submenu behavior, repeated connections, RTL navigation, input edge cases).

