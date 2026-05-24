# Research: sources/desktop/plasma-desktop/applets/pager/windowmodel.cpp

Source group: `group-011755-d757770289f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/applets/pager/CMakeLists.txt`
- **Purpose:** Build and register the `org.kde.plasma.pager` Plasma applet (QML + C++).
- **Important symbols/config:** `TRANSLATION_DOMAIN`, `plasma_add_applet(...)`, `GENERATE_APPLET_CLASS`, `QML_ARGS NO_LINT` (explicit workaround for Qt lint bug).
- **Dependencies:** KDE Frameworks (`KF6::WindowSystem`), Plasma libs (`Plasma::Plasma`, `Plasma::Activities`), Task Manager (`PW::LibTaskManager`), Qt Core/DBus/Qml/Quick.
- **Integration role:** Defines the applet’s build graph and runtime linkage; ties source files and `main.xml` config into final plugin artifact.
- **Risks:** Build/link fragility if TaskManager/Plasma ABI changes; `NO_LINT` can hide QML issues.
- **Study notes:** Entry point for understanding compile-time composition and what runtime subsystems pager depends on.

## FILE: `sources/desktop/plasma-desktop/applets/pager/Messages.sh`
- **Purpose:** Extract translatable strings into POT file.
- **Important symbols/config:** Uses `$XGETTEXT` over `*.js`, `*.qml`, `*.cpp`; outputs `plasma_applet_org.kde.plasma.pager.pot`.
- **Dependencies:** gettext tooling in KDE i18n pipeline.
- **Integration role:** Localization extraction hook for translators/release flow.
- **Risks:** `find` scope is broad; missed file types or generated files could affect string coverage.
- **Study notes:** Confirms translation domain/file naming alignment with CMake translation domain.

## FILE: `sources/desktop/plasma-desktop/applets/pager/main.xml`
- **Purpose:** KConfigXT schema for pager settings.
- **Important symbols/config:** `General` group entries like `displayedText`, `showWindowOutlines`, `showWindowIcons`, `showOnlyCurrentScreen`, `wrapPage`, `currentDesktopSelected`, `pagerLayout`.
- **Dependencies:** KDE KConfigXT consumers (likely generated config API used by QML/C++).
- **Integration role:** Defines persisted user preferences and defaults.
- **Risks:** Enum defaults are positional numeric values; changing choice order can silently change behavior.
- **Study notes:** Core behavioral knobs are declarative here; useful for mapping UI config controls to runtime behavior.

## FILE: `sources/desktop/plasma-desktop/applets/pager/metadata.json`
- **Purpose:** Plugin metadata/manifest for KDE Plasma.
- **Important symbols/config:** `KPlugin` fields (`Name`, `Description`, `Category`, `Icon`, `License`, `BugReportUrl`, `Website`), `EnabledByDefault`, `X-Plasma-API-Minimum-Version: 6.0`, `X-Plasma-Provides: org.kde.plasma.virtualdesktops`.
- **Dependencies:** Plasma plugin loader and KPlugin metadata system.
- **Integration role:** Controls discoverability, identity, compatibility, and localized presentation in Plasma UI.
- **Risks:** Metadata drift (API version, provided capability) can break loading/discovery.
- **Study notes:** Large translation surface indicates mature localization commitments.

## FILE: `sources/desktop/plasma-desktop/applets/pager/pagermodel.cpp`
- **Purpose:** Main list model backing pager pages (virtual desktops or activities) and per-page window models.
- **Important symbols/config:** `PagerModel::Private`, static shared `ActivityInfo`/`VirtualDesktopInfo`, `PagerType` switching, `refresh()`, `moveWindow()`, `changePage()`, `drop()`, `computePagerItemSize()`, X11-specific move/resize path.
- **Dependencies:** `TaskManager` models (`WindowTasksModel`, `XWindowTasksModel`, `WaylandTasksModel`), Qt model/QML stack, DBus, `KWindowSystem`, `PlasmaActivities::Controller`, X11 compile flag `HAVE_X11`.
- **Integration role:** Bridges desktop/activity state + task data into QML-consumable model rows and actions (switch page, move windows, drag/drop).
- **Risks:** Frequent `beginResetModel()/endResetModel()` may be expensive on high churn; drag-drop window lookup is O(tasks × dropped ids); platform branches (X11 vs Wayland) can diverge behavior.
- **Risks (signal correctness):** In this snippet, `setScreenGeometry` and `setScreenName` emit `showOnlyCurrentScreenChanged` but not their own notify signals (`screenGeometryChanged`, `screenNameChanged`), which may cause stale QML bindings if not handled elsewhere.
- **Study notes:** This is the primary behavior file; trace `refreshDataSource()` first to understand dynamic signal wiring and pager mode transitions.

## FILE: `sources/desktop/plasma-desktop/applets/pager/pagermodel.h`
- **Purpose:** Public model interface for QML and applet logic.
- **Important symbols/config:** `QML_ELEMENT`, `QQmlParserStatus`, properties (`count`, `pagerType`, `enabled`, `currentPage`, `layoutRows`, `pagerItemSize`, etc.), invokables (`refresh`, `moveWindow`, `changePage`, `drop`, `addDesktop`, `removeDesktop`), custom role `TasksModel`.
- **Dependencies:** Qt model/QML property system.
- **Integration role:** Contract consumed by QML UI (`main.qml` and config pages) and C++ collaborators (`WindowModel`).
- **Risks:** Property-notify contract must match implementation exactly; otherwise reactive UI updates can fail silently.
- **Study notes:** Good map of all externally visible pager capabilities before diving into implementation.

## FILE: `sources/desktop/plasma-desktop/applets/pager/windowmodel.cpp`
- **Purpose:** Per-page proxy model adapting task/window data for pager rendering.
- **Important symbols/config:** Overrides `data()` for geometry clamping/mapping and `StackingOrder` role; handles X11 viewport mapping via `KX11Extras::mapViewport`; listens to `pagerItemSizeChanged`.
- **Dependencies:** `TaskFilterProxyModel`, `AbstractTasksModel`, `PagerModel`, `KWindowSystem`, `KX11Extras`.
- **Integration role:** Normalizes window rectangles into pager coordinate space and exposes z-order info for accurate mini-window painting.
- **Risks:** Geometry math differs by platform/viewport mode; subtle off-by-one/negative-space issues possible in multi-screen or virtual viewport setups.
- **Study notes:** Key place for visual correctness of window thumbnails in pager cells.

## FILE: `sources/desktop/plasma-desktop/applets/pager/windowmodel.h`
- **Purpose:** Declaration of pager-specific task proxy model.
- **Important symbols/config:** `WindowModelRoles::StackingOrder`, overrides `roleNames()` and `data()`, slot `onPagerItemSizeChanged()`.
- **Dependencies:** Local `taskfilterproxymodel.h`, Qt object/model infrastructure.
- **Integration role:** Thin typed interface between `PagerModel` and QML window delegates.
- **Risks:** Minimal by itself; correctness depends on `windowmodel.cpp` role/data semantics.
- **Study notes:** Confirms only one custom role is added, so most behavior is inherited from TaskManager proxy model.

