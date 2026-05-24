# Research: sources/desktop/plasma-workspace/components/shellprivate/kcategorizeditemsviewmodels.cpp

Source group: `group-012502-3adb56c1bf1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/components/shellprivate/CMakeLists.txt`
- **Purpose:** Builds and installs the `org.kde.plasma.private.shell` QML module (`plasmashellprivateplugin`) used by Plasma shell private UI/backend glue.
- **Important symbols/configuration:** `ecm_add_qml_module(... URI ... VERSION 2.0 ...)`, source list (`kcategorizeditemsviewmodels.cpp`, `plasmaappletitemmodel.cpp`, `widgetexplorer.cpp/.h`), `ecm_finalize_qml_module`, install of `plasmoids.knsrc` and `wallpaperplugin.knsrc` to `${KDE_INSTALL_KNSRCDIR}`.
- **Dependencies:** Qt Core/Quick/Qml/Gui/Widgets; Plasma libs (`Plasma`, `PlasmaQuick`, `Activities`); KF6 libs (`I18n`, `WidgetsAddons`, `NewStuffWidgets`, `WindowSystem`, `TextWidgets`, `Package`).
- **Integration role:** Defines the loadable plugin boundary for QML consumers and ensures KNewStuff provider metadata is deployed.
- **Risks:** `Qt::Quick` and `Qt::Qml` are listed twice (harmless but noisy/maintenance smell).
- **Study notes:** This file is the assembly point; role names/QML exposure behavior is implemented in the linked C++ sources.

### FILE: `sources/desktop/plasma-workspace/components/shellprivate/kcategorizeditemsviewmodels.cpp`
- **Purpose:** Implements generic categorized item/filter model infrastructure used by widget explorer data models.
- **Important symbols/configuration:** `AbstractItem`, `DefaultFilterModel`, `DefaultItemFilterProxyModel`, `Filter` usage, `COLUMN_COUNT=4`, custom roles (`filterType`, `filterData`, `separator`), `get(int)` QML-friendly row export.
- **Dependencies:** Qt model stack (`QStandardItemModel`, `QSortFilterProxyModel`), `KLocalizedString`, `PlasmaAppletItemModel::RecentRole` for sort priority.
- **Integration role:** Provides reusable filtering/search/sort behavior over `AbstractItem`-derived rows (e.g., `PlasmaAppletItem`).
- **Risks:** C-style casts assume concrete model/item types; bad caller types only trigger warning in `setSourceModel`. Sorting depends on `RecentRole` existence in source model.
- **Study notes:** Filtering is conjunctive: `(filter match OR empty) AND (search match OR empty)`; search checks name/description and keyword prefix.

### FILE: `sources/desktop/plasma-workspace/components/shellprivate/kcategorizeditemsviewmodels_p.h`
- **Purpose:** Declares the abstract item contract plus default filter model/proxy model API exposed to QML.
- **Important symbols/configuration:** `Filter = QPair<QString,QVariant>`, pure virtuals `setRunning()` and `passesFiltering()`, proxy Q_PROPERTIES (`searchTerm`, `filterType`, `filterQuery`, `count`), invokable `get()`.
- **Dependencies:** Qt item model/types (`QStandardItem`, `QSortFilterProxyModel`, `QIcon`, `QVariant`).
- **Integration role:** Defines extension points for concrete item models and uniform filter semantics across shellprivate components.
- **Risks:** `count` reflects `rowCount`; consumers must respect proxy/source model lifecycle to avoid stale assumptions.
- **Study notes:** Role names are intentionally QML-centric; this header is foundational for both applet data and UI filter lists.

### FILE: `sources/desktop/plasma-workspace/components/shellprivate/plasmaappletitemmodel.cpp`
- **Purpose:** Implements applet item representation and the model that discovers, filters, exposes, and drag-exports Plasma widgets.
- **Important symbols/configuration:**  
  `PlasmaAppletItem` metadata role population, support checks (`X-Plasma-API-Minimum-Version` vs `PROJECT_VERSION_*`), recency heuristic (`birthTime`, 1h window + 3min offset), filter keys (`running`, `local`, `recent`, `category`), `ScreenshotRole` lazy lookup, MIME type `text/x-plasmoidservicename`.  
  `PlasmaAppletItemModel::populateModel()` with compatibility paths for Plasma 5 packages.
- **Dependencies:** Plasma plugin loader, KPackage loader/jobs, `KPluginMetaData`, `KRuntimePlatform`, `KJsonUtils`, Qt file/date/model classes.
- **Integration role:** Core data backend for Widget Explorer: what widgets exist, what metadata is shown, and which widgets are running/local/recent/supported.
- **Risks:**  
  English fallback search appears to read `"Name"` for both `name` and `keywords` (likely bug; keywords source seems wrong).  
  `birthTime()` availability/semantics may vary by filesystem/platform, affecting “recent” filter consistency.  
  Compatibility code paths broaden package acceptance, increasing edge-case surface.
- **Study notes:** `populateModel()` deliberately includes legacy/unstructured packages to support uninstall/migration scenarios.

### FILE: `sources/desktop/plasma-workspace/components/shellprivate/plasmaappletitemmodel_p.h`
- **Purpose:** Declares `PlasmaAppletItem` and `PlasmaAppletItemModel` interfaces, roles, and signals.
- **Important symbols/configuration:** Rich role enum (`NameRole`…`RecentRole`), model mutation methods (`setProvides`, `setApplication`, `setRunningApplets`), `modelPopulated` signal, private slot `populateModel`.
- **Dependencies:** `kcategorizeditemsviewmodels_p.h`, `KPluginMetaData`, `QStandardItemModel`.
- **Integration role:** Public-private contract consumed by `WidgetExplorer` and QML via role names/property exposure.
- **Risks:** `QString &Application()` exposes mutable internal string by reference; can bypass invariants/repopulation logic if misused.
- **Study notes:** Header shows intended filtering dimensions (`provides`, startup gate) even where implementation is minimal.

### FILE: `sources/desktop/plasma-workspace/components/shellprivate/plasmoids.knsrc`
- **Purpose:** KNewStuff provider config for downloading Plasma widget packages.
- **Important symbols/configuration:** `Name` translations, `Categories=Plasma 6 Extensions`, `ContentWarning=Executables`, `Uncompress=kpackage`, `KPackageStructure=Plasma/Applet`.
- **Dependencies:** KNewStuff infrastructure and package install pipeline.
- **Integration role:** Referenced by Widget Explorer’s “Download New Plasma Widgets” dialog.
- **Risks:** Executable content channel by design; trust/safety depends on KNewStuff source governance.
- **Study notes:** This is metadata/config only; no runtime logic beyond GHNS lookup/install behavior.

### FILE: `sources/desktop/plasma-workspace/components/shellprivate/wallpaperplugin.knsrc`
- **Purpose:** KNewStuff provider config for downloadable wallpaper plugins.
- **Important symbols/configuration:** `Categories=Plasma Wallpaper Plugin6`, `ContentWarning=Executables`, `Uncompress=kpackage`, `KPackageStructure=Plasma/Wallpaper`.
- **Dependencies:** KNewStuff + KPackage wallpaper structure handling.
- **Integration role:** Installed alongside shellprivate module for wallpaper plugin discovery workflows.
- **Risks:** Same executable-content trust surface as widget GHNS feeds.
- **Study notes:** Parallel structure to `plasmoids.knsrc` but different package type/category taxonomy.

### FILE: `sources/desktop/plasma-workspace/components/shellprivate/widgetexplorer.cpp`
- **Purpose:** Implements Widget Explorer behavior: model wiring, filtering, running-instance tracking, install/download/uninstall flows, and containment/corona integration.
- **Important symbols/configuration:**  
  `WidgetExplorerPrivate` state (`itemModel`, `filterModel`, `filterItemModel`, `runningApplets`, `appletNames`, static `newStuffDialog`), `initFilters()`, `initRunningApplets()`, screen/app activities hooks, `downloadWidgets()`, `openWidgetFile()`, `uninstall()`, `removeAllInstances()`.
- **Dependencies:** Plasma (`Applet`, `Containment`, `Corona`, `PluginLoader`), Activities `Consumer`, KNS dialog, KPackage jobs, QFileDialog/KMessageBox, categorized model classes.
- **Integration role:** Main orchestration layer between Plasma runtime state and QML-facing widget selection/management UI.
- **Risks:**  
  Repeated calls to `initRunningApplets()` reconnect corona signals without explicit deduplication, potentially causing duplicate handlers/count churn.  
  `uninstall()` may recursively delete directories for invalid packages (intentional fallback but inherently risky).  
  Category translation list is hardcoded and may lag new categories (logs debug fallback).
- **Study notes:** `showSpecialFilters` toggles operational filters (`Running`, `User-installed`, `Recently installed`) vs pure category filtering.

### FILE: `sources/desktop/plasma-workspace/components/shellprivate/widgetexplorer.h`
- **Purpose:** Declares QML-exposed `WidgetExplorer` API and helper `WidgetAction`.
- **Important symbols/configuration:** `QML_ELEMENT`, QQml parser lifecycle (`classBegin/componentComplete`), properties (`widgetsModel`, `filterModel`, `widgetsMenuActions`, `application`, `provides`, `containment`, `showSpecialFilters`), invokables (`uninstall`, `removeAllInstances`), action slots.
- **Dependencies:** Qt QObject/QAction/QML registration, Plasma forward declarations, `plasmaappletitemmodel_p.h`.
- **Integration role:** Defines the shellprivate QML contract for widget browsing and management operations.
- **Risks:** API comments mention historical menu items (e.g., google gadgets) not reflected in implementation; doc drift risk.
- **Study notes:** Uses `Q_PRIVATE_SLOT` hooks into private implementation for applet lifecycle updates and containment teardown.

